import asyncio
import argparse
import time
from job import Job
from worker import worker


async def fetch(url: str) -> str:
    await asyncio.sleep(1)  # simulates network delay
    return f"fetched {url}"


async def main(num_workers: int, concurrency: int) -> None:
    queue = asyncio.Queue()
    semaphore = asyncio.Semaphore(concurrency)
    workers = [asyncio.create_task(worker(f"worker-{i}", queue, semaphore)) for i in range(num_workers)]

    urls = ["https://example.com", "https://google.com", "https://github.com"]
    start = time.perf_counter()
    for url in urls:
        await queue.put(Job(fn=fetch, args=(url,)))

    await queue.join()
    print(f"done in {time.perf_counter() - start:.2f}s")

    for w in workers:
        w.cancel()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--concurrency", type=int, default=2)
    args = parser.parse_args()

    asyncio.run(main(args.workers, args.concurrency))
