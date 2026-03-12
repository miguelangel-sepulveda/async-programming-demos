"""
Demo 3 — Comparison
Runs the blocking version (time.sleep inside async) and the
thread-offloaded version back-to-back, then prints a bar chart
showing why blocking the event loop kills concurrency.
"""

import asyncio
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, _GREEN, _YELLOW, _RED, _BOLD, _RESET, _DIM


# ── blocking version (bad) ────────────────────────────────────────────────────


async def task_blocking(n: int) -> None:
    log(f"Task {n} started  (blocking)")
    time.sleep(2)
    log(f"Task {n} completed")


async def run_blocking() -> float:
    reset_timer()
    start = time.perf_counter()
    await asyncio.gather(task_blocking(1), task_blocking(2), task_blocking(3))
    return time.perf_counter() - start


# ── threaded version (good) ───────────────────────────────────────────────────


def task_threaded(n: int) -> str:
    log(f"Task {n} started  (in thread)")
    time.sleep(2)
    log(f"Task {n} completed")
    return f"Task {n} done"


async def run_threaded() -> float:
    reset_timer()
    start = time.perf_counter()
    await asyncio.gather(
        asyncio.to_thread(task_threaded, 1),
        asyncio.to_thread(task_threaded, 2),
        asyncio.to_thread(task_threaded, 3),
    )
    return time.perf_counter() - start


# ── comparison banner ─────────────────────────────────────────────────────────


def print_comparison(blocking: float, threaded: float) -> None:
    speedup = blocking / threaded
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
    blocking_bar = "█" * bar_width
    threaded_filled = max(1, int(bar_width * threaded / blocking))
    threaded_bar = "█" * threaded_filled + "░" * (bar_width - threaded_filled)

    print()
    print(f"{colour}  ╔{border}╗{_RESET}")
    row()
    row("BLOCKING  vs  OFFLOADED TO THREADS")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    row(f"Blocking   [{blocking_bar}]  {blocking:.2f}s")
    row(f"Threaded   [{threaded_bar}]  {threaded:.2f}s")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    speedup_text = f"Speedup:  {speedup:.1f}x faster with threads"
    print(f"{colour}  ║{_BOLD}{speedup_text:^{inner}}{_RESET}{colour}║{_RESET}")
    row()
    print(f"{colour}  ╚{border}╝{_RESET}")
    print()


# ── main ──────────────────────────────────────────────────────────────────────


async def main() -> None:
    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running BLOCKING (time.sleep inside async)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    blocking_time = await run_blocking()

    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running THREADED (asyncio.to_thread)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    threaded_time = await run_threaded()

    print_comparison(blocking_time, threaded_time)


if __name__ == "__main__":
    asyncio.run(main())
