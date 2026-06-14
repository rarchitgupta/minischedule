import asyncio
from job import Job


async def worker(name: str, queue: asyncio.Queue, semaphore: asyncio.Semaphore) -> None:
    while True:
        job: Job = await queue.get()
        try:
            async with semaphore:
                for attempt in range(1, job.max_retries + 1):
                    try:
                        result = await job.run()
                        print(f"[{name}] job {job.id} done — result: {result}")
                        break
                    except Exception as e:
                        if attempt == job.max_retries:
                            print(f"[{name}] job {job.id} gave up after {attempt} attempts — {e}")
                        else:
                            wait = 2 ** attempt
                            print(f"[{name}] job {job.id} failed (attempt {attempt}), retrying in {wait}s...")
                            await asyncio.sleep(wait)
        finally:
            queue.task_done()
