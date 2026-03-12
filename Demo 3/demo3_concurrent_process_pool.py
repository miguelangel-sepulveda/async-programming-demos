import asyncio
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, print_result_banner


def heavy_computation(n: int) -> int:
    log(f"Worker {n}: started")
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

    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        await asyncio.gather(
            loop.run_in_executor(pool, heavy_computation, 500_000),
            loop.run_in_executor(pool, heavy_computation, 600_000),
            loop.run_in_executor(pool, heavy_computation, 700_000),
        )

    print_result_banner(time.perf_counter() - start, "CONCURRENT — PROCESS POOL")


if __name__ == "__main__":
    asyncio.run(main())
