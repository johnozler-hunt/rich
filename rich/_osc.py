from typing import Final

# A terminal ends an OSC string at BEL, or at ST (ESC followed by a backslash).
# See https://invisible-island.net/xterm/ctlseqs/ctlseqs.html#h3-Operating-System-Commands
_OSC_STRIP_TRANSLATE: Final[dict[int, None]] = {
    7: None,  # Bell
    27: None,  # Escape
}


def strip_osc_terminators(text: str) -> str:
    """Remove the characters that would end an OSC escape sequence.

    Args:
        text (str): A value to be written within an OSC escape sequence.

    Returns:
        str: The value with bell and escape characters removed.
    """
    return text.translate(_OSC_STRIP_TRANSLATE)
