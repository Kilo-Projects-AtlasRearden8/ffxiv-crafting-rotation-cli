"""Tests for local JSON storage."""

from pathlib import Path

from ffxiv_rotation.models import Rotation, RotationStep
from ffxiv_rotation.storage import RotationStore


def _sample_rotation(name: str) -> Rotation:
    rotation = Rotation(name=name, job="Blacksmith", level=90)
    rotation.add_step(RotationStep(action="Basic Synthesis", cp_cost=0, wait=3))
    rotation.add_step(RotationStep(action="Standard Touch", cp_cost=18, wait=3))
    return rotation


def test_save_and_load_roundtrip(tmp_path: Path):
    store = RotationStore(tmp_path / "rotations.json")
    rotation = _sample_rotation("Mythril Ingot")
    store.add_rotation(rotation)

    loaded = store.get("Mythril Ingot")
    assert loaded is not None
    assert loaded == rotation
    assert loaded.total_cp() == 18
    assert store.list_names() == ["Mythril Ingot"]


def test_missing_file_returns_empty(tmp_path: Path):
    store = RotationStore(tmp_path / "does-not-exist.json")
    assert store.load() == {}
    assert store.get("Anything") is None
    assert store.list_names() == []


def test_add_step(tmp_path: Path):
    store = RotationStore(tmp_path / "rotations.json")
    store.add_rotation(_sample_rotation("Mythril Ingot"))
    assert store.add_step("Mythril Ingot", RotationStep(action="Byregot's Blow", cp_cost=44))

    rotation = store.get("Mythril Ingot")
    assert rotation is not None
    assert len(rotation.steps) == 3
    assert rotation.steps[2].action == "Byregot's Blow"
    assert rotation.total_cp() == 62


def test_add_step_to_missing_rotation(tmp_path: Path):
    store = RotationStore(tmp_path / "rotations.json")
    assert not store.add_step("Missing", RotationStep(action="Observe"))


def test_delete(tmp_path: Path):
    store = RotationStore(tmp_path / "rotations.json")
    store.add_rotation(_sample_rotation("Mythril Ingot"))
    store.add_rotation(_sample_rotation("Steel Ingot"))
    assert store.delete("Mythril Ingot") is True
    assert store.get("Mythril Ingot") is None
    assert store.list_names() == ["Steel Ingot"]
    assert store.delete("Missing") is False
