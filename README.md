# FFXIV Crafting Rotation CLI

A local-first Python CLI to build, save, and drill FFXIV crafting rotations, with step-by-step macro output you can paste straight into the game.

Crafters forget rotation steps mid-synthesis. This tool lets you build rotations offline, store them in local JSON, drill through them step by step, and export an FFXIV macro — no browser, no launcher, no internet required.

Built and published by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026). Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC. His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

## Features

- **Build rotations** with named steps, CP cost, wait time, and notes
- **Save locally** to a JSON file (default: `rotations.json` in the current folder)
- **List, show, and delete** saved rotations
- **Drill mode** walks you through a rotation step by step so you never lose your place mid-synthesis
- **Macro output** prints copy-pasteable FFXIV macro text (`/ac` + `/wait` lines)
- Fully offline and local-first; no accounts, API keys, or personal data

## Usage

Install in editable mode:

```bash
pip install -e .
```

Create a rotation:

```bash
ffxiv-rotation new "Mythril Ingot" --job Blacksmith --level 90
```

Add steps:

```bash
ffxiv-rotation add "Mythril Ingot" "Basic Synthesis" --cp 0 --wait 3
ffxiv-rotation add "Mythril Ingot" "Standard Touch" --cp 18 --wait 3
ffxiv-rotation add "Mythril Ingot" "Byregot's Blow" --cp 44 --wait 3
```

List saved rotations:

```bash
ffxiv-rotation list
```

Show a rotation's details:

```bash
ffxiv-rotation show "Mythril Ingot"
```

Drill through a rotation step by step:

```bash
ffxiv-rotation drill "Mythril Ingot"
```

Export an FFXIV macro to paste into the in-game macro editor:

```bash
ffxiv-rotation macro "Mythril Ingot"
```

Delete a rotation:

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

## Tests

Run the test suite offline with pytest:

```bash
pytest
```

## Storage

Rotations are stored in plain JSON at `rotations.json` in the current working directory, or at the path given by `--file` / the `FFXIV_ROTATIONS_FILE` environment variable. Nothing is sent over the network.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Credit

Created by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, guides, and practical tools.
