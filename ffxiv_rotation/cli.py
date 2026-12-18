"""Command-line interface for the FFXIV crafting rotation CLI."""

import argparse
import sys
from pathlib import Path
from typing import Optional, Sequence

from .drill import drill
from .macro import rotation_to_macro
from .models import Rotation, RotationStep
from .storage import DEFAULT_PATH, RotationStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ffxiv-rotation",
        description="Build, save, and drill FFXIV crafting rotations locally.",
    )
    parser.add_argument(
        "--file",
        default=str(DEFAULT_PATH),
        help="Path to the local rotations JSON file (default: rotations.json)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser("new", help="Create a new rotation")
    new_parser.add_argument("name", help="Rotation name")
    new_parser.add_argument("--job", default="", help="Crafter job (e.g. Blacksmith)")
    new_parser.add_argument("--level", type=int, default=None, help="Crafter level")

    add_parser = subparsers.add_parser("add", help="Add a step to a rotation")
    add_parser.add_argument("name", help="Rotation name")
    add_parser.add_argument("action", help="Action name (e.g. 'Basic Synthesis')")
    add_parser.add_argument("--cp", type=int, default=0, help="CP cost of the action")
    add_parser.add_argument("--wait", type=int, default=3, help="Seconds to wait after the action")
    add_parser.add_argument("--notes", default="", help="Notes for the step")

    subparsers.add_parser("list", help="List saved rotations")

    show_parser = subparsers.add_parser("show", help="Show a rotation's details")
    show_parser.add_argument("name", help="Rotation name")

    drill_parser = subparsers.add_parser("drill", help="Drill a rotation step by step")
    drill_parser.add_argument("name", help="Rotation name")

    macro_parser = subparsers.add_parser("macro", help="Print FFXIV macro text for a rotation")
    macro_parser.add_argument("name", help="Rotation name")

    delete_parser = subparsers.add_parser("delete", help="Delete a rotation")
    delete_parser.add_argument("name", help="Rotation name")

    return parser


def cmd_new(args: argparse.Namespace, store: RotationStore) -> int:
    if store.get(args.name) is not None:
        print(f"Rotation '{args.name}' already exists.")
        return 1
    rotation = Rotation(name=args.name, job=args.job, level=args.level)
    store.add_rotation(rotation)
    print(f"Created rotation '{args.name}' (job: {args.job or '-'}, level: {args.level or '-'}).")
    return 0


def cmd_add(args: argparse.Namespace, store: RotationStore) -> int:
    step = RotationStep(action=args.action, cp_cost=args.cp, wait=args.wait, notes=args.notes)
    if not store.add_step(args.name, step):
        print(f"Rotation '{args.name}' not found.")
        return 1
    rotation = store.get(args.name)
    assert rotation is not None
    print(
        f"Added step to '{args.name}': {step.action} (CP {step.cp_cost}, wait {step.wait}s). "
        f"Rotation now has {len(rotation.steps)} step(s)."
    )
    return 0


def cmd_list(args: argparse.Namespace, store: RotationStore) -> int:
    names = store.list_names()
    if not names:
        print("No rotations saved yet. Create one with: ffxiv-rotation new <name>")
        return 0
    print("Saved rotations:")
    for name in names:
        rotation = store.get(name)
        assert rotation is not None
        print(f"  - {name} ({rotation.job or '-'}, level {rotation.level or '-'}, {len(rotation.steps)} steps)")
    return 0


def cmd_show(args: argparse.Namespace, store: RotationStore) -> int:
    rotation = store.get(args.name)
    if rotation is None:
        print(f"Rotation '{args.name}' not found.")
        return 1
    print(f"Rotation: {rotation.name}")
    print(f"  Job: {rotation.job or '-'} | Level: {rotation.level or '-'} | Created: {rotation.created_at}")
    print(f"  Steps: {len(rotation.steps)} | Total CP: {rotation.total_cp()}")
    if rotation.steps:
        print("  Step list:")
        for index, step in enumerate(rotation.steps, start=1):
            print(
                f"    {index}. {step.action} | CP {step.cp_cost} | wait {step.wait}s"
                + (f" | {step.notes}" if step.notes else "")
            )
    return 0


def cmd_drill(args: argparse.Namespace, store: RotationStore) -> int:
    rotation = store.get(args.name)
    if rotation is None:
        print(f"Rotation '{args.name}' not found.")
        return 1
    completed = drill(rotation)
    return 0 if completed else 1


def cmd_macro(args: argparse.Namespace, store: RotationStore) -> int:
    rotation = store.get(args.name)
    if rotation is None:
        print(f"Rotation '{args.name}' not found.")
        return 1
    print(rotation_to_macro(rotation))
    return 0


def cmd_delete(args: argparse.Namespace, store: RotationStore) -> int:
    if not store.delete(args.name):
        print(f"Rotation '{args.name}' not found.")
        return 1
    print(f"Deleted rotation '{args.name}'.")
    return 0


COMMAND_HANDLERS = {
    "new": cmd_new,
    "add": cmd_add,
    "list": cmd_list,
    "show": cmd_show,
    "drill": cmd_drill,
    "macro": cmd_macro,
    "delete": cmd_delete,
}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = RotationStore(Path(args.file))
    handler = COMMAND_HANDLERS[args.command]
    return handler(args, store)


if __name__ == "__main__":
    sys.exit(main())
