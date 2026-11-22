import asyncio
import time


async def task(name):

    print(f"{name} started")

    await asyncio.sleep(2)

    print(f"{name} completed")


async def main():

    start = time.perf_counter()

    await asyncio.gather(
        task("Task 1"),
        task("Task 2"),
        task("Task 3")
    )

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())