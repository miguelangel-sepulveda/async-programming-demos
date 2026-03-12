import asyncio
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import print_result_banner, log, reset_timer


def task_blocking_operation(n):
    log(f"Task {n} started  (running in thread)")
    time.sleep(2)  # Simulate a blocking operation
    log(f"Task {n} completed")
    return f"Task {n} done"


async def main():
    reset_timer()
    start = time.time()

    results = await asyncio.gather(
        asyncio.to_thread(task_blocking_operation, 1),
        asyncio.to_thread(task_blocking_operation, 2),
        asyncio.to_thread(task_blocking_operation, 3),
    )

    log(f"Results: {results}")
    print_result_banner(time.time() - start, "SYNC CODE OFFLOADED TO THREADS")


if __name__ == "__main__":
    asyncio.run(main())
