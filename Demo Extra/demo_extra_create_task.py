import asyncio
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, _BOLD, _RESET, _DIM, _CYAN, _YELLOW


async def fetch_data() -> list[int]:
    log(f"{_YELLOW}[fetch_data ]{_RESET} Starting slow data fetch...")

    await asyncio.sleep(3)

    log(f"{_YELLOW}[fetch_data ]{_RESET} Fetch complete! Got 5 records.")
    return [10, 20, 30, 40, 50]


async def main():
    reset_timer()

    log(f"{_CYAN}[main       ]{_RESET} Program started.")

    fetch_task = asyncio.create_task(fetch_data())

    log(
        f"{_CYAN}[main       ]{_RESET} Fetch dispatched. Doing other work in the meantime..."
    )

    for i in range(1, 4):
        await asyncio.sleep(1)
        log(f"{_CYAN}[main       ]{_RESET} ... still working (step {i}/3)")

    log(f"{_CYAN}[main       ]{_RESET} Other work done. Waiting for fetch result...")
    data = await fetch_task

    log(f"{_CYAN}[main       ]{_RESET} {_BOLD}Got data: {data}{_RESET}")
    log(f"{_CYAN}[main       ]{_RESET} Processing results — all done!")

    print()
    print(f"  {_DIM}Notice how [fetch_data] and [main] ran at the same time.{_RESET}")
    print(
        f"  {_DIM}Without create_task, the fetch would have blocked everything.{_RESET}"
    )
    print()


if __name__ == "__main__":
    asyncio.run(main())
