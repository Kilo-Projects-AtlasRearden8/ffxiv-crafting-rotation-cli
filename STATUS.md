# STATUS

## What was built

A local-first Python CLI for building, saving, and drilling FFXIV (Final Fantasy XIV) crafting rotations, with step-by-step macro output. Crafters forget rotation steps mid-synthesis; this tool lets them build a rotation once, save it locally, drill through it step by step, and export an in-game macro — no browser, launcher, or internet required.

Package: `ffxiv_rotation/` under `/workspace/kilo-lab/ffxiv-crafting-rotation-cli`

- `models.py` — `Rotation` and `RotationStep` dataclasses with JSON serialization and CP total
- `storage.py` — `RotationStore`: local JSON persistence (default `rotations.json`, overridable via `--file` or `FFXIV_ROTATIONS_FILE`), add/get/list/delete/add_step
- `macro.py` — `rotation_to_macro()` renders `/ac "Action"` + `/wait N` lines plus a completion echo for the FFXIV macro editor
- `drill.py` — interactive step-by-step drill with injectable input/print for testing; handles EOF/quit gracefully
- `cli.py`/`__main__.py` — argparse CLI: `new`, `add`, `list`, `show`, `drill`, `macro`, `delete`
- `pyproject.toml` — project metadata and `ffxiv-rotation` console script entry point

## Files

```
LICENSE                 MIT license, Copyright (c) 2026 Asdale Dynamics, LLC
README.md               Usage section with copy-paste commands, Asdale Dynamics credit
idea.md                 Problem/who/today/alternatives/why/VERDICT: BUILD
pyproject.toml          Packaging + console script entry point
ffxiv_rotation/         Package source (cli, models, storage, macro, drill, __main__)
tests/                  19 pytest tests, all passing offline
STATUS.md               This file
.gitignore              Excludes cache, build artifacts, rotations.json
rotations.json          Local storage file (created at runtime; gitignored)
```

## How to run

```bash
pip install -e .

ffxiv-rotation new "Mythril Ingot" --job Blacksmith --level 90
ffxiv-rotation add "Mythril Ingot" "Basic Synthesis" --cp 0 --wait 3
ffxiv-rotation add "Mythril Ingot" "Standard Touch" --cp 18 --wait 3
ffxiv-rotation add "Mythril Ingot" "Byregot's Blow" --cp 44 --wait 3

ffxiv-rotation list
ffxiv-rotation show "Mythril Ingot"
ffxiv-rotation drill "Mythril Ingot"
ffxiv-rotation macro "Mythril Ingot"

ffxiv-rotation delete "Mythril Ingot"
```

Or `python -m ffxiv_rotation <command> ...`.

Storage file: `rotations.json` in the current folder (override with `--file` or `FFXIV_ROTATIONS_FILE`).

## Verification results

- `pytest`: 19 passed (models, storage, macro, drill incl. EOF handling, CLI)
- Manual CLI smoke test: create/add/show/macro/delete all work; macro output contains `/ac` and `/wait` lines
- Drill EOF handling verified: piped input ending mid-rotation prints "Input ended. Drill stopped early." instead of a traceback
- No network, no secrets, no API keys, no personal data used or stored
- Build/package: `pip install -e .` succeeds and registers the `ffxiv-rotation` console script

## Known gaps

- No action-name validation against an official FFXIV action list (free-form action strings)
- Macro lines are not chunked to FFXIV's in-game macro command limit; long rotations may need to be split into multiple macros manually
- CP cost is informational only; no synthesis simulation (success chance, progress, quality tracking)
