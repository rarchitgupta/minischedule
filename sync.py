import time


def fetch(url: str) -> str:
    time.sleep(1)  # simulates network delay
    return f"fetched {url}"


def main() -> None:
    urls = ["https://example.com", "https://google.com", "https://github.com"]
    start = time.perf_counter()
    for url in urls:
        result = fetch(url)
        print(result)
    print(f"done in {time.perf_counter() - start:.2f}s")


if __name__ == "__main__":
    main()
