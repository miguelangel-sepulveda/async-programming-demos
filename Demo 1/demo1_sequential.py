import asyncio
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import print_result_banner, log, reset_timer


async def task(n):
    log(f"Task {n} started")
    await asyncio.sleep(2)
    log(f"Task {n} completed")
    return n


async def main():
    reset_timer()
    start_time = time.time()

    r1 = await task(1)
    r2 = await task(2)
    r3 = await task(3)

    log(f"Results: {r1}, {r2}, {r3}")
    print_result_banner(time.time() - start_time, "SEQUENTIAL   3 TASKS")


if __name__ == "__main__":
    asyncio.run(main())
