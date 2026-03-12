import asyncio
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import print_result_banner, log, reset_timer


async def task_blocking_operation(n):
    log(f"Task {n} started  (blocking sleep — will freeze the loop)")
    time.sleep(2)  # Simulate a blocking operation
    log(f"Task {n} completed")


async def main():
    reset_timer()
    start = time.time()

    await asyncio.gather(
        task_blocking_operation(1),
        task_blocking_operation(2),
        task_blocking_operation(3),
    )

    print_result_banner(time.time() - start, "SYNC CODE BLOCKING TASKS")


if __name__ == "__main__":
    asyncio.run(main())
