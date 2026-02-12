"""models.py 테스트"""

from meeting_minutes.models import Meeting, AgendaItem, ActionItem, ActionStatus


class TestActionItem:
    def test_create_action_item(self):
        item = ActionItem(description="보고서 작성", assignee="김철수")
        assert item.description == "보고서 작성"
        assert item.assignee == "김철수"
        assert item.status == ActionStatus.PENDING
        assert item.due_date == ""

    def test_to_dict_and_from_dict(self):
        item = ActionItem(
            description="보고서 작성",
            assignee="김철수",
            due_date="2026-02-20",
            status=ActionStatus.IN_PROGRESS,
        )
        data = item.to_dict()
        restored = ActionItem.from_dict(data)
        assert restored.description == "보고서 작성"
        assert restored.assignee == "김철수"
        assert restored.due_date == "2026-02-20"
        assert restored.status == ActionStatus.IN_PROGRESS


class TestAgendaItem:
    def test_create_agenda_item(self):
        item = AgendaItem(title="신규 프로젝트 논의")
        assert item.title == "신규 프로젝트 논의"
        assert item.discussion == ""
        assert item.decision == ""

    def test_to_dict_and_from_dict(self):
        item = AgendaItem(
            title="예산 검토",
            discussion="2분기 예산을 검토함",
            decision="10% 증액 승인",
        )
        data = item.to_dict()
        restored = AgendaItem.from_dict(data)
        assert restored.title == "예산 검토"
        assert restored.discussion == "2분기 예산을 검토함"
        assert restored.decision == "10% 증액 승인"


class TestMeeting:
    def test_create_meeting(self):
        meeting = Meeting(title="주간 회의")
        assert meeting.title == "주간 회의"
        assert meeting.attendees == []
        assert meeting.agenda_items == []
        assert meeting.action_items == []

    def test_add_attendee(self):
        meeting = Meeting(title="회의")
        meeting.add_attendee("김철수")
        meeting.add_attendee("이영희")
        assert meeting.attendees == ["김철수", "이영희"]

    def test_add_duplicate_attendee(self):
        meeting = Meeting(title="회의")
        meeting.add_attendee("김철수")
        meeting.add_attendee("김철수")
        assert meeting.attendees == ["김철수"]

    def test_add_empty_attendee(self):
        meeting = Meeting(title="회의")
        meeting.add_attendee("")
        assert meeting.attendees == []

    def test_remove_attendee(self):
        meeting = Meeting(title="회의")
        meeting.add_attendee("김철수")
        assert meeting.remove_attendee("김철수") is True
        assert meeting.attendees == []

    def test_remove_nonexistent_attendee(self):
        meeting = Meeting(title="회의")
        assert meeting.remove_attendee("없는사람") is False

    def test_add_agenda_item(self):
        meeting = Meeting(title="회의")
        item = meeting.add_agenda_item("프로젝트 상태 공유", "진행 상황 논의", "계속 진행")
        assert len(meeting.agenda_items) == 1
        assert item.title == "프로젝트 상태 공유"

    def test_add_action_item(self):
        meeting = Meeting(title="회의")
        item = meeting.add_action_item("보고서 작성", "김철수", "2026-02-20")
        assert len(meeting.action_items) == 1
        assert item.description == "보고서 작성"
        assert item.assignee == "김철수"

    def test_to_dict_and_from_dict(self):
        meeting = Meeting(
            title="주간 회의",
            date="2026-02-12 14:00",
            location="회의실 A",
        )
        meeting.add_attendee("김철수")
        meeting.add_attendee("이영희")
        meeting.add_agenda_item("프로젝트 상태", "진행 상황 공유", "다음주까지 완료")
        meeting.add_action_item("보고서 작성", "김철수", "2026-02-20")
        meeting.notes = "다음 회의는 월요일"

        data = meeting.to_dict()
        restored = Meeting.from_dict(data)

        assert restored.title == "주간 회의"
        assert restored.date == "2026-02-12 14:00"
        assert restored.location == "회의실 A"
        assert restored.attendees == ["김철수", "이영희"]
        assert len(restored.agenda_items) == 1
        assert restored.agenda_items[0].title == "프로젝트 상태"
        assert len(restored.action_items) == 1
        assert restored.action_items[0].description == "보고서 작성"
        assert restored.notes == "다음 회의는 월요일"
