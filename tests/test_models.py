"""Tests for data models."""

from ffxiv_rotation.models import Rotation, RotationStep


def test_step_roundtrip():
    step = RotationStep(action="Basic Synthesis", cp_cost=0, wait=3, notes="start")
    data = step.to_dict()
    assert data == {
        "action": "Basic Synthesis",
        "cp_cost": 0,
        "wait": 3,
        "notes": "start",
    }
    assert RotationStep.from_dict(data) == step


def test_step_defaults():
    step = RotationStep(action="Observe")
    assert step.cp_cost == 0
    assert step.wait == 3
    assert step.notes == ""


def test_rotation_roundtrip():
    rotation = Rotation(name="Test Rot", job="Blacksmith", level=90)
    rotation.add_step(RotationStep(action="Basic Synthesis", cp_cost=0))
    rotation.add_step(RotationStep(action="Standard Touch", cp_cost=18))
    data = rotation.to_dict()
    assert Rotation.from_dict(data) == rotation
    assert rotation.total_cp() == 18


def test_rotation_defaults():
    rotation = Rotation(name="Solo")
    assert rotation.job == ""
    assert rotation.level is None
    assert rotation.steps == []
    assert rotation.created_at != ""
    assert rotation.total_cp() == 0
