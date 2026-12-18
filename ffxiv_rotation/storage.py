"""Local JSON storage for crafting rotations."""

import json
import os
from pathlib import Path
from typing import Dict

from .models import Rotation, RotationStep

DEFAULT_PATH = Path(os.environ.get("FFXIV_ROTATIONS_FILE", "rotations.json"))


class RotationStore:
    """Reads and writes rotations to a local JSON file."""

    def __init__(self, path: Path = DEFAULT_PATH) -> None:
        self.path = Path(path)

    def load(self) -> Dict[str, Rotation]:
        """Load all rotations from the JSON file. Missing file means empty."""
        if not self.path.exists():
            return {}
        try:
            with self.path.open("r", encoding="utf-8") as handle:
                raw = json.load(handle)
        except (json.JSONDecodeError, OSError):
            return {}
        rotations: Dict[str, Rotation] = {}
        if isinstance(raw, dict):
            for name, data in raw.items():
                if isinstance(data, dict):
                    rotations[name] = Rotation.from_dict(data)
        return rotations

    def save(self, rotations: Dict[str, Rotation]) -> None:
        """Persist all rotations to the JSON file."""
        payload = {name: rotation.to_dict() for name, rotation in rotations.items()}
        with self.path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, sort_keys=True)

    def add_rotation(self, rotation: Rotation) -> None:
        rotations = self.load()
        rotations[rotation.name] = rotation
        self.save(rotations)

    def get(self, name: str) -> Rotation | None:
        return self.load().get(name)

    def list_names(self) -> list[str]:
        return sorted(self.load().keys())

    def delete(self, name: str) -> bool:
        rotations = self.load()
        if name not in rotations:
            return False
        del rotations[name]
        self.save(rotations)
        return True

    def add_step(self, rotation_name: str, step: RotationStep) -> bool:
        rotations = self.load()
        rotation = rotations.get(rotation_name)
        if rotation is None:
            return False
        rotation.add_step(step)
        self.save(rotations)
        return True
