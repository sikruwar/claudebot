"""회의록 관리 모듈 - 회의록 CRUD 및 저장/불러오기"""

import json
import os
from pathlib import Path

from .models import Meeting


class MeetingManager:
    """회의록 관리자 - 회의록 생성, 저장, 불러오기, 목록 조회"""

    def __init__(self, storage_dir: str = "meetings"):
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def _get_filepath(self, meeting_id: str) -> Path:
        return self.storage_dir / f"{meeting_id}.json"

    def _generate_id(self, meeting: Meeting) -> str:
        """회의 제목과 날짜 기반으로 ID 생성"""
        safe_title = "".join(
            c if c.isalnum() or c in ("-", "_") else "_"
            for c in meeting.title
        )
        date_part = meeting.date.replace("-", "").replace("/", "").replace(".", "")
        if date_part:
            return f"{date_part}_{safe_title}"
        return safe_title

    def save(self, meeting: Meeting) -> str:
        """회의록 저장. 저장된 파일의 meeting_id를 반환."""
        meeting_id = self._generate_id(meeting)
        filepath = self._get_filepath(meeting_id)
        data = meeting.to_dict()
        data["_id"] = meeting_id
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return meeting_id

    def load(self, meeting_id: str) -> Meeting:
        """회의록 불러오기"""
        filepath = self._get_filepath(meeting_id)
        if not filepath.exists():
            raise FileNotFoundError(f"회의록을 찾을 수 없습니다: {meeting_id}")
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return Meeting.from_dict(data)

    def delete(self, meeting_id: str) -> bool:
        """회의록 삭제"""
        filepath = self._get_filepath(meeting_id)
        if filepath.exists():
            filepath.unlink()
            return True
        return False

    def list_meetings(self) -> list[dict]:
        """저장된 모든 회의록 목록 반환"""
        meetings = []
        for filepath in sorted(self.storage_dir.glob("*.json")):
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            meetings.append({
                "id": data.get("_id", filepath.stem),
                "title": data["title"],
                "date": data.get("date", ""),
                "attendees_count": len(data.get("attendees", [])),
            })
        return meetings
