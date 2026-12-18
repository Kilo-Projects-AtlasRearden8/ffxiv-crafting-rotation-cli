"""Data models for FFXIV crafting rotations."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional


@dataclass
class RotationStep:
    """A single step inside a crafting rotation."""

    action: str
    cp_cost: int = 0
    wait: int = 3
    notes: str = ""

    def to_dict(self) -> dict:
        return {
            "action": self.action,
            "cp_cost": self.cp_cost,
            "wait": self.wait,
            "notes": self.notes,
        }

    @staticmethod
    def from_dict(data: dict) -> "RotationStep":
        return RotationStep(
            action=data["action"],
            cp_cost=int(data.get("cp_cost", 0)),
            wait=int(data.get("wait", 3)),
            notes=str(data.get("notes", "")),
        )


@dataclass
class Rotation:
    """A saved crafting rotation with ordered steps."""

    name: str
    job: str = ""
    level: Optional[int] = None
    steps: list[RotationStep] = field(default_factory=list)
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "job": self.job,
            "level": self.level,
            "steps": [step.to_dict() for step in self.steps],
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(data: dict) -> "Rotation":
        return Rotation(
            name=data["name"],
            job=str(data.get("job", "")),
            level=data.get("level"),
            steps=[RotationStep.from_dict(s) for s in data.get("steps", [])],
            created_at=str(data.get("created_at", "")),
        )

    def add_step(self, step: RotationStep) -> None:
        self.steps.append(step)

    def total_cp(self) -> int:
        return sum(step.cp_cost for step in self.steps)
