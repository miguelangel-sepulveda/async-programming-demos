"""
Demo 5 — Comparison
Runs the blocking version (heavy_computation on main process) and the
process-pool version back-to-back, then prints a bar chart showing
why blocking the event loop kills concurrency for CPU-bound work.
"""

import asyncio
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, _GREEN, _YELLOW, _RED, _BOLD, _RESET, _DIM


def heavy_computation(n: int) -> int:
    """Count primes up to n — pure CPU work."""
    log(f"Worker {n}: started")
    count = sum(
        1
        for num in range(2, n)
        if all(num % d != 0 for d in range(2, int(math.sqrt(num)) + 1))
    )
    log(f"Worker {n}: done — {count} primes below {n}")
    return count


WORKLOADS = [500_000, 600_000, 700_000]


async def run_blocking() -> float:
    """Run heavy tasks directly on the main process — blocks the event loop."""
    reset_timer()
    start = time.perf_counter()
    for n in WORKLOADS:
        heavy_computation(n)
    return time.perf_counter() - start


async def run_process_pool() -> float:
    """Offload heavy tasks to a ProcessPoolExecutor — event loop stays free."""
    reset_timer()
    start = time.perf_counter()
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        await asyncio.gather(
            *[loop.run_in_executor(pool, heavy_computation, n) for n in WORKLOADS]
        )
    return time.perf_counter() - start


def print_comparison(blocking: float, process_pool: float) -> None:
    speedup = blocking / process_pool
    inner = 56
    border = "═" * inner

    colour = _GREEN if speedup >= 1.5 else (_YELLOW if speedup >= 1.1 else _RED)

    def row(content: str = "") -> None:
        print(f"{colour}  ║{content:^{inner}}║{_RESET}")

    bar_width = 22
    blocking_bar = "█" * bar_width
    pool_filled = max(1, int(bar_width * process_pool / blocking))
    pool_bar = "█" * pool_filled + "░" * (bar_width - pool_filled)

    print()
    print(f"{colour}  ╔{border}╗{_RESET}")
    row()
    row("BLOCKING MAIN PROCESS  vs  PROCESS POOL")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    row(f"Blocking    [{blocking_bar}]  {blocking:.2f}s")
    row(f"ProcessPool [{pool_bar}]  {process_pool:.2f}s")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    speedup_label = f"Speedup:  {speedup:.1f}x faster with run_in_executor"
    print(f"{colour}  ║{_BOLD}{speedup_label:^{inner}}{_RESET}{colour}║{_RESET}")
    row()
    row("run_in_executor offloads CPU work to separate processes")
    row()
    print(f"{colour}  ╚{border}╝{_RESET}")
    print()


async def main() -> None:
    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running BLOCKING (heavy work on main process)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    blocking_time = await run_blocking()

    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running with ProcessPoolExecutor (run_in_executor)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    pool_time = await run_process_pool()

    print_comparison(blocking_time, pool_time)


if __name__ == "__main__":
    asyncio.run(main())
