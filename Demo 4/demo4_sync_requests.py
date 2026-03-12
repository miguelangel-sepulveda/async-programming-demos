import asyncio
import sys
import time
from pathlib import Path

import requests

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, print_result_banner

URLS = ["https://httpbin.org/delay/1"] * 6


def fetch(url: str, i: int) -> int:
    log(f"Fetching request {i} ...")
    response = requests.get(url, timeout=10)
    log(f"Done     request {i} — status {response.status_code}")
    return response.status_code


async def main() -> None:
    reset_timer()
    start = time.perf_counter()

    for i, url in enumerate(URLS, 1):
        fetch(url, i)

    print_result_banner(time.perf_counter() - start, "SEQUENTIAL HTTP REQUESTS")


if __name__ == "__main__":
    asyncio.run(main())
