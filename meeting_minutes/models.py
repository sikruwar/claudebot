"""회의록 데이터 모델 정의"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class ActionStatus(Enum):
    """액션 아이템 상태"""
    PENDING = "미완료"
    IN_PROGRESS = "진행중"
    COMPLETED = "완료"


@dataclass
class ActionItem:
    """액션 아이템 (할 일)"""
    description: str
    assignee: str
    due_date: str = ""
    status: ActionStatus = ActionStatus.PENDING

    def to_dict(self) -> dict:
        return {
            "description": self.description,
            "assignee": self.assignee,
            "due_date": self.due_date,
            "status": self.status.value,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "ActionItem":
        status_map = {s.value: s for s in ActionStatus}
        return cls(
            description=data["description"],
            assignee=data["assignee"],
            due_date=data.get("due_date", ""),
            status=status_map.get(data.get("status", "미완료"), ActionStatus.PENDING),
        )


@dataclass
class AgendaItem:
    """안건 항목"""
    title: str
    discussion: str = ""
    decision: str = ""

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "discussion": self.discussion,
            "decision": self.decision,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "AgendaItem":
        return cls(
            title=data["title"],
            discussion=data.get("discussion", ""),
            decision=data.get("decision", ""),
        )


@dataclass
class Meeting:
    """회의록 데이터 모델"""
    title: str
    date: str = ""
    location: str = ""
    attendees: list[str] = field(default_factory=list)
    agenda_items: list[AgendaItem] = field(default_factory=list)
    action_items: list[ActionItem] = field(default_factory=list)
    notes: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def add_attendee(self, name: str) -> None:
        if name and name not in self.attendees:
            self.attendees.append(name)

    def remove_attendee(self, name: str) -> bool:
        if name in self.attendees:
            self.attendees.remove(name)
            return True
        return False

    def add_agenda_item(self, title: str, discussion: str = "", decision: str = "") -> AgendaItem:
        item = AgendaItem(title=title, discussion=discussion, decision=decision)
        self.agenda_items.append(item)
        return item

    def add_action_item(self, description: str, assignee: str, due_date: str = "") -> ActionItem:
        item = ActionItem(description=description, assignee=assignee, due_date=due_date)
        self.action_items.append(item)
        return item

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "date": self.date,
            "location": self.location,
            "attendees": self.attendees,
            "agenda_items": [a.to_dict() for a in self.agenda_items],
            "action_items": [a.to_dict() for a in self.action_items],
            "notes": self.notes,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Meeting":
        meeting = cls(
            title=data["title"],
            date=data.get("date", ""),
            location=data.get("location", ""),
            attendees=data.get("attendees", []),
            notes=data.get("notes", ""),
            created_at=data.get("created_at", ""),
        )
        meeting.agenda_items = [
            AgendaItem.from_dict(a) for a in data.get("agenda_items", [])
        ]
        meeting.action_items = [
            ActionItem.from_dict(a) for a in data.get("action_items", [])
        ]
        return meeting
