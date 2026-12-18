# FFXIV Crafting Rotation CLI

A friendly, local-first Python CLI to build, save, and drill FFXIV (Final Fantasy XIV) crafting rotations, with step-by-step macro output you can paste straight into the game.

Crafters forget rotation steps mid-synthesis. You're halfway through a 12-step synthesis, CP is running low, and you can't remember whether Byregot's Blow or Standard Touch comes next. This tool solves that: build your rotation once, save it locally, drill through it step by step, and export an in-game macro — no browser tabs, no launcher, no internet required.

Built and published by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026). Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC. His book *The Massive AI Manual* and hub site dylanasdale.github.io explain things "like a friend would": plain English, step by step, never condescending.

## What it does

- **Build rotations** — name each step, set its CP cost and wait time, add notes
- **Save locally** — rotations live in a plain JSON file (`rotations.json`) on your computer
- **List, show, and delete** — manage your saved rotations anytime
- **Drill mode** — walk through a rotation step by step so you never lose your place mid-synthesis
- **Macro export** — print copy-pasteable FFXIV macro text (`/ac` + `/wait` lines) for the in-game macro editor
- **Fully offline** — no accounts, API keys, personal data, or network access

## Usage

Install in editable mode (run once in this folder):

```bash
pip install -e .
```

Create a rotation:

```bash
ffxiv-rotation new "Mythril Ingot" --job Blacksmith --level 90
```

Add steps one at a time:

```bash
ffxiv-rotation add "Mythril Ingot" "Basic Synthesis" --cp 0 --wait 3
ffxiv-rotation add "Mythril Ingot" "Standard Touch" --cp 18 --wait 3
ffxiv-rotation add "Mythril Ingot" "Byregot's Blow" --cp 44 --wait 3
```

List your saved rotations:

```bash
ffxiv-rotation list
```

See a rotation's full details:

```bash
ffxiv-rotation show "Mythril Ingot"
```

Drill through a rotation step by step (press Enter after each step, or type `q` to quit):

```bash
ffxiv-rotation drill "Mythril Ingot"
```

Export an FFXIV macro to paste into the in-game macro editor:

```bash
ffxiv-rotation macro "Mythril Ingot"
```

Delete a rotation you no longer need:

```bash
ffxiv-rotation delete "Mythril Ingot"
```

Use a different storage file:

```bash
ffxiv-rotation --file my_rotations.json list
```

Or run as a module:

```bash
python -m ffxiv_rotation new "Mythril Ingot" --job Blacksmith
```

## Example rotation file

Rotations are stored in plain JSON. Here's what `rotations.json` looks like:

```json
{
  "Mythril Ingot": {
    "name": "Mythril Ingot",
    "job": "Blacksmith",
    "level": 90,
    "steps": [
      {
        "action": "Basic Synthesis",
        "cp_cost": 0,
        "wait": 3,
        "notes": ""
      },
      {
        "action": "Standard Touch",
        "cp_cost": 18,
        "wait": 3,
        "notes": ""
      },
      {
        "action": "Byregot's Blow",
        "cp_cost": 44,
        "wait": 3,
        "notes": ""
      }
    ],
    "created_at": "2026-12-18T16:14:00+00:00"
  }
}
```

Nothing is sent over the network. Edit the file by hand if you like — the CLI reads it fresh each time.

## Tests

Run the test suite offline with pytest:

```bash
pytest
```

All tests pass without network access.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Credit

Created by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, guides, and practical tools.
