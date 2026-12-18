"""Tests for the drill mode."""

from ffxiv_rotation.drill import drill
from ffxiv_rotation.models import Rotation, RotationStep


def _rotation() -> Rotation:
    rotation = Rotation(name="Drill Rot", job="Blacksmith", level=90)
    rotation.add_step(RotationStep(action="Basic Synthesis", cp_cost=0, wait=3))
    rotation.add_step(RotationStep(action="Standard Touch", cp_cost=18, wait=3))
    return rotation


def test_drill_completes(monkeypatch):
    rotation = _rotation()
    inputs = iter(["", ""])
    prints: list[str] = []

    completed = drill(
        rotation,
        input_func=lambda _: next(inputs),
        print_func=prints.append,
    )

    assert completed is True
    assert any("Step 1/2: Basic Synthesis" in line for line in prints)
    assert any("Step 2/2: Standard Touch" in line for line in prints)
    assert any("Rotation 'Drill Rot' complete! Well done." in line for line in prints)


def test_drill_quits_early(monkeypatch):
    rotation = _rotation()
    prints: list[str] = []

    completed = drill(
        rotation,
        input_func=lambda _: "q",
        print_func=prints.append,
    )

    assert completed is False
    assert any("Drill stopped early." in line for line in prints)


def test_drill_eof_stops_gracefully(monkeypatch):
    rotation = _rotation()
    prints: list[str] = []

    def raising_input(_: str) -> str:
        raise EOFError

    completed = drill(
        rotation,
        input_func=raising_input,
        print_func=prints.append,
    )

    assert completed is False
    assert any("Input ended. Drill stopped early." in line for line in prints)


def test_drill_empty_rotation():
    rotation = Rotation(name="Empty")
    prints: list[str] = []

    completed = drill(rotation, input_func=input, print_func=prints.append)

    assert completed is False
    assert any("no steps to drill" in line for line in prints)
