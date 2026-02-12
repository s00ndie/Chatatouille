from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List


class TaskStatus(Enum):
    NIEUW = "Nieuw"
    IN_BEHANDELING = "In behandeling"
    VOLTOOID = "Voltooid"


@dataclass
class Task:
    title: str
    description: str = ""
    status: TaskStatus = TaskStatus.NIEUW
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        title_clean = self.title.strip()
        if not title_clean:
            raise ValueError("Titel van taak mag niet leeg zijn of bestaan uit alleen spaties")
        self.title = title_clean


@dataclass
class Project:
    name: str
    description: str = ""
    tasks: List[Task] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    is_closed: bool = False

    def __post_init__(self):
        name_clean = self.name.strip()
        if not name_clean:
            raise ValueError("Naam van project mag niet leeg zijn of bestaan uit alleen spaties")
        self.name = name_clean