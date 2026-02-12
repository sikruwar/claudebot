"""회의록 내보내기 모듈 - Markdown, 텍스트 형식 지원"""

from .models import Meeting


class MarkdownExporter:
    """회의록을 Markdown 형식으로 내보내기"""

    def export(self, meeting: Meeting) -> str:
        lines = []
        lines.append(f"# {meeting.title}")
        lines.append("")

        # 기본 정보
        if meeting.date:
            lines.append(f"- **일시**: {meeting.date}")
        if meeting.location:
            lines.append(f"- **장소**: {meeting.location}")
        if meeting.attendees:
            lines.append(f"- **참석자**: {', '.join(meeting.attendees)}")
        lines.append("")

        # 안건
        if meeting.agenda_items:
            lines.append("## 안건")
            lines.append("")
            for i, item in enumerate(meeting.agenda_items, 1):
                lines.append(f"### {i}. {item.title}")
                lines.append("")
                if item.discussion:
                    lines.append(f"**논의 내용**: {item.discussion}")
                    lines.append("")
                if item.decision:
                    lines.append(f"**결정 사항**: {item.decision}")
                    lines.append("")

        # 액션 아이템
        if meeting.action_items:
            lines.append("## 액션 아이템")
            lines.append("")
            lines.append("| 내용 | 담당자 | 기한 | 상태 |")
            lines.append("|------|--------|------|------|")
            for item in meeting.action_items:
                due = item.due_date if item.due_date else "-"
                lines.append(
                    f"| {item.description} | {item.assignee} | {due} | {item.status.value} |"
                )
            lines.append("")

        # 기타 메모
        if meeting.notes:
            lines.append("## 기타 메모")
            lines.append("")
            lines.append(meeting.notes)
            lines.append("")

        return "\n".join(lines)


class TextExporter:
    """회의록을 일반 텍스트 형식으로 내보내기"""

    def export(self, meeting: Meeting) -> str:
        lines = []
        lines.append("=" * 50)
        lines.append(f"  {meeting.title}")
        lines.append("=" * 50)
        lines.append("")

        if meeting.date:
            lines.append(f"  일시: {meeting.date}")
        if meeting.location:
            lines.append(f"  장소: {meeting.location}")
        if meeting.attendees:
            lines.append(f"  참석자: {', '.join(meeting.attendees)}")
        lines.append("-" * 50)
        lines.append("")

        if meeting.agenda_items:
            lines.append("[안건]")
            lines.append("")
            for i, item in enumerate(meeting.agenda_items, 1):
                lines.append(f"  {i}. {item.title}")
                if item.discussion:
                    lines.append(f"     논의: {item.discussion}")
                if item.decision:
                    lines.append(f"     결정: {item.decision}")
                lines.append("")

        if meeting.action_items:
            lines.append("[액션 아이템]")
            lines.append("")
            for i, item in enumerate(meeting.action_items, 1):
                due = f" (기한: {item.due_date})" if item.due_date else ""
                lines.append(
                    f"  {i}. [{item.status.value}] {item.description} - 담당: {item.assignee}{due}"
                )
            lines.append("")

        if meeting.notes:
            lines.append("[기타 메모]")
            lines.append(meeting.notes)
            lines.append("")

        lines.append("=" * 50)
        return "\n".join(lines)


def export_meeting(meeting: Meeting, fmt: str = "markdown") -> str:
    """회의록을 지정된 형식으로 내보내기

    Args:
        meeting: 회의록 객체
        fmt: 출력 형식 ("markdown" 또는 "text")

    Returns:
        포맷팅된 회의록 문자열
    """
    exporters = {
        "markdown": MarkdownExporter,
        "text": TextExporter,
    }
    exporter_cls = exporters.get(fmt)
    if exporter_cls is None:
        raise ValueError(f"지원하지 않는 형식입니다: {fmt} (지원: {', '.join(exporters)})")
    return exporter_cls().export(meeting)
