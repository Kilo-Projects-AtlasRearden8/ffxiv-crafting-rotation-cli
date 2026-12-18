"""Tests for macro generation."""

from ffxiv_rotation.macro import rotation_to_macro
from ffxiv_rotation.models import Rotation, RotationStep


def test_macro_contains_actions_and_waits():
    rotation = Rotation(name="Test Rot")
    rotation.add_step(RotationStep(action="Basic Synthesis", cp_cost=0, wait=3))
    rotation.add_step(RotationStep(action="Standard Touch", cp_cost=18, wait=3))

    macro = rotation_to_macro(rotation)
    lines = macro.splitlines()
    assert '/ac "Basic Synthesis"' in lines
    assert "/wait 3" in lines
    assert '/ac "Standard Touch"' in lines
    assert '/echo "Rotation complete: Test Rot"' in lines


def test_macro_preserves_order():
    rotation = Rotation(name="Ordered")
    rotation.add_step(RotationStep(action="First", wait=2))
    rotation.add_step(RotationStep(action="Second", wait=5))
    macro = rotation_to_macro(rotation)
    first_index = macro.index('/ac "First"')
    second_index = macro.index('/ac "Second"')
    assert first_index < second_index
