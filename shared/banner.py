import time as _time

# ── Colour codes ──────────────────────────────────────────────────────────────
_RESET = "\033[0m"
_BOLD = "\033[1m"
_GREEN = "\033[92m"
_YELLOW = "\033[93m"
_RED = "\033[91m"
_CYAN = "\033[96m"
_DIM = "\033[2m"

# ── Timestamped logger ────────────────────────────────────────────────────────
_demo_start: float = _time.perf_counter()


def reset_timer() -> None:
    """Call at the very start of main() to reset the log clock."""
    global _demo_start
    _demo_start = _time.perf_counter()


def log(msg: str) -> None:
    """Print a timestamped log line: [0.00s] message"""
    elapsed = _time.perf_counter() - _demo_start
    print(f"{_DIM}[{elapsed:5.2f}s]{_RESET} {msg}")


# ── ASCII digit art ───────────────────────────────────────────────────────────
ASCII_DIGITS = {
    "0": ["█████", "█   █", "█   █", "█   █", "█████"],
    "1": ["  █  ", " ██  ", "  █  ", "  █  ", "█████"],
    "2": ["█████", "    █", "█████", "█    ", "█████"],
    "3": ["█████", "    █", " ████", "    █", "█████"],
    "4": ["█   █", "█   █", "█████", "    █", "    █"],
    "5": ["█████", "█    ", "█████", "    █", "█████"],
    "6": ["█████", "█    ", "█████", "█   █", "█████"],
    "7": ["█████", "    █", "   █ ", "  █  ", "  █  "],
    "8": ["█████", "█   █", "█████", "█   █", "█████"],
    "9": ["█████", "█   █", "█████", "    █", "█████"],
    ".": [" ", " ", " ", " ", "█"],
}

GLYPH_W = 5  # digit column width
DOT_W = 1  # dot column width
SPACING = 2  # gap between glyphs


def _render_ascii_time(text: str) -> str:
    """Render a numeric string (digits + dot) as 5-row block ASCII art."""
    rows = [""] * 5
    for ch in text:
        glyph = ASCII_DIGITS.get(ch)
        if glyph is None:
            continue
        w = DOT_W if ch == "." else GLYPH_W
        for i in range(5):
            rows[i] += glyph[i].ljust(w) + " " * SPACING
    return "\n".join(rows)


def print_result_banner(elapsed: float, title: str = "COMPLETED") -> None:
    """Print a framed ASCII-art banner with the elapsed time.

    Colour:  green  < 2 s
             yellow 2–6 s
             red    > 6 s

    Args:
        elapsed: Time in seconds to display.
        title:   Short title shown in the header of the banner.
    """
    time_str = f"{elapsed:.2f}"

    if elapsed < 2:
        colour = _GREEN
    elif elapsed < 6:
        colour = _YELLOW
    else:
        colour = _RED

    # Dynamic box width: wide enough for the art + side padding
    art_width = sum((DOT_W if ch == "." else GLYPH_W) + SPACING for ch in time_str)
    inner = max(50, art_width + 6)

    border = "═" * inner

    def row(content: str = "", c: str = "") -> None:
        print(f"{c}  ║{content:^{inner}}║{_RESET}")

    print()
    print(f"{colour}  ╔{border}╗{_RESET}")
    row("", colour)
    row(f"*** {title} ***", colour)
    row("", colour)
    print(f"{colour}  ╠{border}╣{_RESET}")
    row("", colour)
    row("─── TIME ELAPSED ───", colour)
    row("", colour)

    for line in _render_ascii_time(time_str).splitlines():
        print(f"{_BOLD}{colour}  ║  {line:<{inner - 2}}║{_RESET}")

    row("", colour)
    row("[ SECONDS ]", colour)
    row("", colour)
    print(f"{colour}  ╚{border}╝{_RESET}")
    print()
