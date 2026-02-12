"""meeting_manager.py 테스트"""

import tempfile
import os

from meeting_minutes.models import Meeting
from meeting_minutes.meeting_manager import MeetingManager


class TestMeetingManager:
    def setup_method(self):
        self.tmp_dir = tempfile.mkdtemp()
        self.manager = MeetingManager(storage_dir=self.tmp_dir)

    def _create_sample_meeting(self) -> Meeting:
        meeting = Meeting(
            title="주간 회의",
            date="2026-02-12",
            location="회의실 A",
        )
        meeting.add_attendee("김철수")
        meeting.add_agenda_item("프로젝트 상태", "진행 상황 공유")
        meeting.add_action_item("보고서 작성", "김철수")
        return meeting

    def test_save_and_load(self):
        meeting = self._create_sample_meeting()
        meeting_id = self.manager.save(meeting)

        loaded = self.manager.load(meeting_id)
        assert loaded.title == "주간 회의"
        assert loaded.date == "2026-02-12"
        assert loaded.attendees == ["김철수"]
        assert len(loaded.agenda_items) == 1
        assert len(loaded.action_items) == 1

    def test_load_nonexistent(self):
        try:
            self.manager.load("nonexistent_id")
            assert False, "FileNotFoundError가 발생해야 합니다"
        except FileNotFoundError:
            pass

    def test_list_meetings(self):
        meeting1 = Meeting(title="회의 A", date="2026-02-10")
        meeting2 = Meeting(title="회의 B", date="2026-02-11")
        self.manager.save(meeting1)
        self.manager.save(meeting2)

        meetings = self.manager.list_meetings()
        assert len(meetings) == 2
        titles = {m["title"] for m in meetings}
        assert "회의 A" in titles
        assert "회의 B" in titles

    def test_delete_meeting(self):
        meeting = self._create_sample_meeting()
        meeting_id = self.manager.save(meeting)

        assert self.manager.delete(meeting_id) is True
        assert self.manager.list_meetings() == []

    def test_delete_nonexistent(self):
        assert self.manager.delete("nonexistent") is False

    def test_generate_id_with_date(self):
        meeting = Meeting(title="주간 회의", date="2026-02-12")
        meeting_id = self.manager._generate_id(meeting)
        assert "20260212" in meeting_id

    def test_generate_id_without_date(self):
        meeting = Meeting(title="특별 회의")
        meeting_id = self.manager._generate_id(meeting)
        assert meeting_id == "특별_회의"

    def test_list_empty(self):
        meetings = self.manager.list_meetings()
        assert meetings == []
