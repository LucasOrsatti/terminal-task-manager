from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    id: Optional[int]
    title: str
    description: Optional[str]
    status: str
    created_at: Optional[str]
    completed_at: Optional[str] = None

    def __str__(self):
        status_display = "✓" if self.status == "completed" else "○"
        desc = self.description if self.description else ""
        return f"[{status_display}] {self.id}. {self.title}" + (f" - {desc}" if desc else "")