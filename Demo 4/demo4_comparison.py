import asyncio
import sys
import time
from pathlib import Path

import aiohttp
import requests

sys.path.append(str(Path(__file__).parent.parent))
from shared.banner import log, reset_timer, _GREEN, _YELLOW, _RED, _BOLD, _RESET, _DIM

URLS = ["https://httpbin.org/delay/1"] * 6


# ── sequential (blocking) ─────────────────────────────────────────────────────


def fetch_sync(url: str, i: int) -> int:
    log(f"Fetching request {i} ...")
    response = requests.get(url, timeout=10)
    log(f"Done     request {i} — status {response.status_code}")
    return response.status_code


async def run_sequential() -> float:
    reset_timer()
    start = time.perf_counter()
    for i, url in enumerate(URLS, 1):
        fetch_sync(url, i)
    return time.perf_counter() - start


# ── concurrent async ──────────────────────────────────────────────────────────


async def fetch_async(session: aiohttp.ClientSession, url: str, i: int) -> int:
    log(f"Fetching request {i} ...")
    async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
        log(f"Done     request {i} — status {response.status}")
        return response.status


async def run_async_http() -> float:
    reset_timer()
    start = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        await asyncio.gather(
            *[fetch_async(session, url, i) for i, url in enumerate(URLS, 1)]
        )
    return time.perf_counter() - start


# ── comparison banner ─────────────────────────────────────────────────────────


def print_comparison(sequential: float, async_http: float) -> None:
    speedup = sequential / async_http
    inner = 56
    border = "═" * inner

    colour = _GREEN if speedup >= 3.0 else (_YELLOW if speedup >= 1.5 else _RED)

    def row(content: str = "") -> None:
        print(f"{colour}  ║{content:^{inner}}║{_RESET}")

    bar_width = 22
    seq_bar = "█" * bar_width
    async_filled = max(1, int(bar_width * async_http / sequential))
    async_bar = "█" * async_filled + "░" * (bar_width - async_filled)

    print()
    print(f"{colour}  ╔{border}╗{_RESET}")
    row()
    row("SEQUENTIAL requests  vs  ASYNC aiohttp")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    row(f"Sequential  [{seq_bar}]  {sequential:.2f}s")
    row(f"Async HTTP  [{async_bar}]  {async_http:.2f}s")
    row()
    print(f"{colour}  ╠{border}╣{_RESET}")
    row()
    speedup_label = f"Speedup:  {speedup:.1f}x faster with aiohttp"
    print(f"{colour}  ║{_BOLD}{speedup_label:^{inner}}{_RESET}{colour}║{_RESET}")
    row()
    row("All requests flew concurrently — zero extra threads")
    row()
    print(f"{colour}  ╚{border}╝{_RESET}")
    print()


# ── main ──────────────────────────────────────────────────────────────────────


async def main() -> None:
    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running SEQUENTIAL (requests, blocking)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    sequential_time = await run_sequential()

    print(f"\n{_DIM}{'─' * 56}{_RESET}")
    print(f"{_BOLD}  Running ASYNC HTTP (aiohttp + gather)...{_RESET}")
    print(f"{_DIM}{'─' * 56}{_RESET}\n")
    async_time = await run_async_http()

    print_comparison(sequential_time, async_time)


if __name__ == "__main__":
    asyncio.run(main())
