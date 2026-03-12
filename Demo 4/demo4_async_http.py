import asyncio
import sys
import time
from pathlib import Path

import aiohttp

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, print_result_banner

URLS = ["https://httpbin.org/delay/1"] * 6


async def fetch(session: aiohttp.ClientSession, url: str, i: int) -> int:
    log(f"Fetching request {i} ...")
    timeout = aiohttp.ClientTimeout(total=10)
    async with session.get(url, timeout=timeout) as response:
        log(f"Done     request {i} — status {response.status}")
        return response.status


async def main() -> None:
    reset_timer()
    start = time.perf_counter()

    urls = enumerate(URLS, 1)
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url, i) for i, url in urls]
        await asyncio.gather(*tasks)

    print_result_banner(time.perf_counter() - start, "CONCURRENT ASYNC HTTP")


if __name__ == "__main__":
    asyncio.run(main())
