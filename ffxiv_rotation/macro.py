"""FFXIV macro text generation for crafting rotations."""

FINISH_ECHO = '/echo "Rotation complete: {name}"'


def rotation_to_macro(rotation) -> str:
    """Render a rotation as copy-pasteable FFXIV macro text.

    Each action becomes an /ac line followed by a /wait line, so the macro
    can be pasted straight into the in-game macro editor.
    """
    lines: list[str] = []
    for step in rotation.steps:
        lines.append(f'/ac "{step.action}"')
        if step.wait and step.wait > 0:
            lines.append(f"/wait {step.wait}")
    lines.append(FINISH_ECHO.format(name=rotation.name))
    return "\n".join(lines)
