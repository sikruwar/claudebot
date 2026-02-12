"""회의록 작성 프로그램 - CLI 인터페이스"""

import sys
from .models import Meeting
from .meeting_manager import MeetingManager
from .exporter import export_meeting


def input_prompt(prompt: str, required: bool = False) -> str:
    """사용자 입력을 받는 헬퍼 함수"""
    while True:
        value = input(prompt).strip()
        if value or not required:
            return value
        print("  필수 항목입니다. 다시 입력해주세요.")


def create_meeting(manager: MeetingManager) -> None:
    """새 회의록 작성"""
    print("\n=== 새 회의록 작성 ===\n")

    title = input_prompt("회의 제목: ", required=True)
    date = input_prompt("회의 일시 (예: 2026-02-12 14:00): ")
    location = input_prompt("회의 장소: ")

    meeting = Meeting(title=title, date=date, location=location)

    # 참석자 입력
    print("\n참석자를 입력하세요 (빈 줄 입력 시 종료):")
    while True:
        name = input_prompt("  참석자 이름: ")
        if not name:
            break
        meeting.add_attendee(name)

    # 안건 입력
    print("\n안건을 입력하세요 (빈 줄 입력 시 종료):")
    while True:
        agenda_title = input_prompt("  안건 제목: ")
        if not agenda_title:
            break
        discussion = input_prompt("  논의 내용: ")
        decision = input_prompt("  결정 사항: ")
        meeting.add_agenda_item(agenda_title, discussion, decision)

    # 액션 아이템 입력
    print("\n액션 아이템을 입력하세요 (빈 줄 입력 시 종료):")
    while True:
        desc = input_prompt("  할 일: ")
        if not desc:
            break
        assignee = input_prompt("  담당자: ", required=True)
        due_date = input_prompt("  기한 (예: 2026-02-20): ")
        meeting.add_action_item(desc, assignee, due_date)

    # 기타 메모
    notes = input_prompt("\n기타 메모: ")
    meeting.notes = notes

    # 저장
    meeting_id = manager.save(meeting)
    print(f"\n회의록이 저장되었습니다. (ID: {meeting_id})")

    # 미리보기
    print("\n--- 회의록 미리보기 ---\n")
    print(export_meeting(meeting, "text"))


def list_meetings(manager: MeetingManager) -> None:
    """저장된 회의록 목록 조회"""
    print("\n=== 저장된 회의록 목록 ===\n")
    meetings = manager.list_meetings()
    if not meetings:
        print("저장된 회의록이 없습니다.")
        return

    for i, m in enumerate(meetings, 1):
        date_str = f" ({m['date']})" if m["date"] else ""
        print(f"  {i}. {m['title']}{date_str} - 참석자 {m['attendees_count']}명")
        print(f"     ID: {m['id']}")
    print()


def view_meeting(manager: MeetingManager) -> None:
    """회의록 상세 보기"""
    meeting_id = input_prompt("\n회의록 ID를 입력하세요: ", required=True)
    try:
        meeting = manager.load(meeting_id)
    except FileNotFoundError:
        print(f"회의록을 찾을 수 없습니다: {meeting_id}")
        return

    fmt = input_prompt("출력 형식 (markdown/text) [text]: ") or "text"
    print()
    print(export_meeting(meeting, fmt))


def export_to_file(manager: MeetingManager) -> None:
    """회의록을 파일로 내보내기"""
    meeting_id = input_prompt("\n회의록 ID를 입력하세요: ", required=True)
    try:
        meeting = manager.load(meeting_id)
    except FileNotFoundError:
        print(f"회의록을 찾을 수 없습니다: {meeting_id}")
        return

    fmt = input_prompt("출력 형식 (markdown/text) [markdown]: ") or "markdown"
    ext = "md" if fmt == "markdown" else "txt"
    default_name = f"{meeting_id}.{ext}"
    filename = input_prompt(f"파일명 [{default_name}]: ") or default_name

    content = export_meeting(meeting, fmt)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"\n파일로 저장되었습니다: {filename}")


def delete_meeting(manager: MeetingManager) -> None:
    """회의록 삭제"""
    meeting_id = input_prompt("\n삭제할 회의록 ID를 입력하세요: ", required=True)
    confirm = input_prompt(f"'{meeting_id}' 회의록을 삭제하시겠습니까? (y/n): ")
    if confirm.lower() == "y":
        if manager.delete(meeting_id):
            print("회의록이 삭제되었습니다.")
        else:
            print("회의록을 찾을 수 없습니다.")
    else:
        print("삭제가 취소되었습니다.")


def main() -> None:
    """메인 실행 함수"""
    manager = MeetingManager()

    print("=" * 40)
    print("    회의록 작성 프로그램 v1.0")
    print("=" * 40)

    menu = {
        "1": ("새 회의록 작성", create_meeting),
        "2": ("회의록 목록 보기", list_meetings),
        "3": ("회의록 상세 보기", view_meeting),
        "4": ("회의록 파일로 내보내기", export_to_file),
        "5": ("회의록 삭제", delete_meeting),
        "0": ("종료", None),
    }

    while True:
        print("\n--- 메뉴 ---")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")

        choice = input_prompt("\n선택: ")
        if choice == "0":
            print("\n프로그램을 종료합니다.")
            break

        entry = menu.get(choice)
        if entry is None:
            print("잘못된 선택입니다. 다시 선택해주세요.")
            continue

        _, handler = entry
        if handler:
            handler(manager)


if __name__ == "__main__":
    main()
