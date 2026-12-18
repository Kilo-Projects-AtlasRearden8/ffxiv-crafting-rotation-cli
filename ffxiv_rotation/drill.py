"""Interactive step-by-step drill mode for crafting rotations."""

from typing import Callable

from .models import Rotation

InputFunc = Callable[[str], str]
PrintFunc = Callable[[str], None]


def drill(
    rotation: Rotation,
    input_func: InputFunc = input,
    print_func: PrintFunc = print,
) -> bool:
    """Walk through a rotation step by step.

    Returns True when the full rotation was completed, False if the user
    quit early. input_func/print_func are injectable for testing.
    """
    total = len(rotation.steps)
    if total == 0:
        print_func(f"Rotation '{rotation.name}' has no steps to drill.")
        return False

    print_func(f"Drilling rotation: {rotation.name} ({total} steps)")
    if rotation.job:
        print_func(f"Job: {rotation.job}" + (f" | Level: {rotation.level}" if rotation.level is not None else ""))
    print_func(f"Total CP cost: {rotation.total_cp()}")
    print_func("-" * 40)

    for index, step in enumerate(rotation.steps, start=1):
        print_func(f"Step {index}/{total}: {step.action}")
        print_func(f"  CP cost: {step.cp_cost} | Wait: {step.wait}s")
        if step.notes:
            print_func(f"  Notes: {step.notes}")
        try:
            answer = input_func("Press Enter when complete, or type 'q' to quit: ")
        except EOFError:
            print_func("Input ended. Drill stopped early.")
            return False
        if answer.strip().lower() == "q":
            print_func("Drill stopped early.")
            return False

    print_func("-" * 40)
    print_func(f"Rotation '{rotation.name}' complete! Well done.")
    return True
