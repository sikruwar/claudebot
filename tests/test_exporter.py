"""exporter.py 테스트"""

from meeting_minutes.models import Meeting
from meeting_minutes.exporter import export_meeting, MarkdownExporter, TextExporter


def _create_sample_meeting() -> Meeting:
    meeting = Meeting(
        title="주간 팀 회의",
        date="2026-02-12 14:00",
        location="회의실 B",
    )
    meeting.add_attendee("김철수")
    meeting.add_attendee("이영희")
    meeting.add_attendee("박민수")
    meeting.add_agenda_item(
        "프로젝트 진행 상태",
        "백엔드 API 개발 80% 완료",
        "다음주까지 100% 완료 목표",
    )
    meeting.add_agenda_item(
        "신규 인력 채용",
        "프론트엔드 개발자 2명 필요",
        "다음주 면접 진행",
    )
    meeting.add_action_item("API 문서 작성", "김철수", "2026-02-15")
    meeting.add_action_item("면접 일정 조율", "이영희", "2026-02-14")
    meeting.notes = "다음 회의는 2월 19일 같은 시간"
    return meeting


class TestMarkdownExporter:
    def test_export_contains_title(self):
        meeting = _create_sample_meeting()
        result = MarkdownExporter().export(meeting)
        assert "# 주간 팀 회의" in result

    def test_export_contains_date(self):
        meeting = _create_sample_meeting()
        result = MarkdownExporter().export(meeting)
        assert "2026-02-12 14:00" in result

    def test_export_contains_attendees(self):
        meeting = _create_sample_meeting()
        result = MarkdownExporter().export(meeting)
        assert "김철수" in result
        assert "이영희" in result
        assert "박민수" in result

    def test_export_contains_agenda(self):
        meeting = _create_sample_meeting()
        result = MarkdownExporter().export(meeting)
        assert "프로젝트 진행 상태" in result
        assert "신규 인력 채용" in result

    def test_export_contains_action_items(self):
        meeting = _create_sample_meeting()
        result = MarkdownExporter().export(meeting)
        assert "API 문서 작성" in result
        assert "면접 일정 조율" in result

    def test_export_contains_notes(self):
        meeting = _create_sample_meeting()
        result = MarkdownExporter().export(meeting)
        assert "다음 회의는 2월 19일 같은 시간" in result

    def test_export_minimal_meeting(self):
        meeting = Meeting(title="간단 회의")
        result = MarkdownExporter().export(meeting)
        assert "# 간단 회의" in result


class TestTextExporter:
    def test_export_contains_title(self):
        meeting = _create_sample_meeting()
        result = TextExporter().export(meeting)
        assert "주간 팀 회의" in result

    def test_export_contains_agenda(self):
        meeting = _create_sample_meeting()
        result = TextExporter().export(meeting)
        assert "프로젝트 진행 상태" in result

    def test_export_contains_action_items(self):
        meeting = _create_sample_meeting()
        result = TextExporter().export(meeting)
        assert "API 문서 작성" in result
        assert "김철수" in result


class TestExportMeetingFunction:
    def test_markdown_format(self):
        meeting = _create_sample_meeting()
        result = export_meeting(meeting, "markdown")
        assert "# 주간 팀 회의" in result

    def test_text_format(self):
        meeting = _create_sample_meeting()
        result = export_meeting(meeting, "text")
        assert "===" in result
        assert "주간 팀 회의" in result

    def test_invalid_format(self):
        meeting = _create_sample_meeting()
        try:
            export_meeting(meeting, "invalid")
            assert False, "ValueError가 발생해야 합니다"
        except ValueError:
            pass
