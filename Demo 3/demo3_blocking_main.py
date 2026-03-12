import asyncio
import math
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, print_result_banner


def heavy_computation(n: int) -> int:
    log(f"Worker {n}: started  (blocking the event loop)")
    count = sum(
        1
        for num in range(2, n)
        if all(num % d != 0 for d in range(2, int(math.sqrt(num)) + 1))
    )
    log(f"Worker {n}: finished — {count} primes below {n}")
    return count


async def main() -> None:
    reset_timer()
    start = time.perf_counter()

    for n in [500_000, 600_000, 700_000]:
        heavy_computation(n)

    print_result_banner(time.perf_counter() - start, "CPU-BOUND ON MAIN PROCESS")


if __name__ == "__main__":
    asyncio.run(main())
