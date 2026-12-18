"""Tests for the command-line interface."""

import json
from pathlib import Path

from ffxiv_rotation.cli import main


def _run(tmp_path: Path, *args: str):
    rotations_file = tmp_path / "rotations.json"
    return main(["--file", str(rotations_file), *args]), rotations_file


def test_new_and_list_and_show(tmp_path: Path, capsys):
    code, rotations_file = _run(tmp_path, "new", "Mythril Ingot", "--job", "Blacksmith", "--level", "90")
    assert code == 0

    code, _ = _run(tmp_path, "list")
    assert code == 0
    out = capsys.readouterr().out
    assert "Mythril Ingot" in out
    assert "Blacksmith" in out

    code, _ = _run(tmp_path, "show", "Mythril Ingot")
    assert code == 0
    out = capsys.readouterr().out
    assert "Rotation: Mythril Ingot" in out
    assert "Basic" not in out  # no steps yet


def test_add_step_then_macro(tmp_path: Path, capsys):
    _run(tmp_path, "new", "Mythril Ingot")
    code, _ = _run(
        tmp_path,
        "add",
        "Mythril Ingot",
        "Basic Synthesis",
        "--cp",
        "0",
        "--wait",
        "3",
    )
    assert code == 0

    code, _ = _run(tmp_path, "macro", "Mythril Ingot")
    assert code == 0
    out = capsys.readouterr().out
    assert '/ac "Basic Synthesis"' in out
    assert "/wait 3" in out
    assert '/echo "Rotation complete: Mythril Ingot"' in out


def test_delete(tmp_path: Path, capsys):
    _run(tmp_path, "new", "Mythril Ingot")
    code, _ = _run(tmp_path, "delete", "Mythril Ingot")
    assert code == 0

    code, _ = _run(tmp_path, "delete", "Mythril Ingot")
    assert code == 1

    code, _ = _run(tmp_path, "show", "Mythril Ingot")
    assert code == 1


def test_persistence_across_instances(tmp_path: Path):
    rotations_file = tmp_path / "rotations.json"
    main(["--file", str(rotations_file), "new", "Persisted Rot"])
    main(["--file", str(rotations_file), "add", "Persisted Rot", "Observe"])

    data = json.loads(rotations_file.read_text())
    assert "Persisted Rot" in data
    assert len(data["Persisted Rot"]["steps"]) == 1
