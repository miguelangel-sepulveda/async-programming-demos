import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import print_result_banner, reset_timer

TOTAL = 100_000
_completed = 0


def _progress_bar(done: int, total: int, width: int = 40) -> str:
    filled = int(width * done / total)
    bar = "█" * filled + "░" * (width - filled)
    pct = done / total * 100
    return f"  [{bar}] {done:>7}/{total}  {pct:5.1f}%"


async def task():
    global _completed
    await asyncio.sleep(1)

    _completed += 1
    # Update the progress line in-place every 1 000 completions
    if _completed % 1_000 == 0 or _completed == TOTAL:
        print(_progress_bar(_completed, TOTAL), end="\r", flush=True)


async def main():
    global _completed
    _completed = 0
    reset_timer()

    import time

    start = time.perf_counter()

    print(f"\n  Spawning {TOTAL:,} concurrent async tasks...\n")
    tasks = [task() for _ in range(TOTAL)]

    # Print initial empty bar
    print(_progress_bar(0, TOTAL), end="\r", flush=True)

    await asyncio.gather(*tasks)

    # Move past the progress line
    print(_progress_bar(TOTAL, TOTAL))

    print_result_banner(time.perf_counter() - start, "100 000 ASYNC TASKS COMPLETED")


if __name__ == "__main__":
    asyncio.run(main())
