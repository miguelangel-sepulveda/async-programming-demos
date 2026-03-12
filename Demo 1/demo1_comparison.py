"""
Demo 1 — Comparison
Runs sequential and concurrent versions back-to-back and
prints a side-by-side summary showing the speedup.
"""

import asyncio
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, _GREEN, _YELLOW, _RED, _BOLD, _RESET, _DIM

# ── shared coroutine ──────────────────────────────────────────────────────────


async def task(n: int) -> int:
    log(f"Task {n} started")
    await asyncio.sleep(2)
    log(f"Task {n} completed")
    return n


# ── runners ───────────────────────────────────────────────────────────────────


async def run_sequential() -> float:
    reset_timer()
    start = time.perf_counter()
    await task(1)
    await task(2)
    await task(3)
    return time.perf_counter() - start


async def run_concurrent() -> float:
    reset_timer()
    start = time.perf_counter()
    await asyncio.gather(task(1), task(2), task(3))
    return time.perf_counter() - start


# ── comparison banner ─────────────────────────────────────────────────────────


def print_comparison(seq: float, con: float) -> None:
    speedup = seq / con
    inner = 52
    border = "═" * inner

    if speedup >= 2.5:
        colour = _GREEN
    elif speedup >= 1.5:
        colour = _YELLOW
    else:
        colour = _RED

    def row(content: str = "") -> None:
        print(f"{colour}  ║{content:^{inner}}║{_RESET}")

    bar_width = 20
    seq_filled = bar_width  # always full (baseline)
    con_filled = max(1, int(bar_width * con / seq))  # proportional

    seq_bar = "█" * seq_filled
    con_bar = "█" * con_filled + "░" * (bar_width - con_filled)

    print()
    print(f"{colour}  ╔{border}╗{_RESET}")
    row()
    row("SEQUENTIAL  vs  CONCURRENT")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    row(f"Sequential   [{seq_bar}]  {seq:.2f}s")
    row(f"Concurrent   [{con_bar}]  {con:.2f}s")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    speedup_text = f"Speedup:  {speedup:.1f}x faster"
    print(f"{colour}  ║{_BOLD}{speedup_text:^{inner}}{_RESET}{colour}║{_RESET}")
    row()
    print(f"{colour}  ╚{border}╝{_RESET}")
    print()


# ── main ──────────────────────────────────────────────────────────────────────


async def main() -> None:
    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running SEQUENTIAL...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    seq_time = await run_sequential()

    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running CONCURRENT (asyncio.gather)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    con_time = await run_concurrent()

    print_comparison(seq_time, con_time)


if __name__ == "__main__":
    asyncio.run(main())
