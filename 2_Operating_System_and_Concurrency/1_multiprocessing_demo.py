import multiprocessing
import os
import time


def task(name):
    print(
        f"{name} started | "
        f"Process ID: {os.getpid()}"
    )

    time.sleep(2)

    print(f"{name} completed")


if __name__ == "__main__":

    start_time = time.time()

    p1 = multiprocessing.Process(
        target=task,
        args=("Task 1",)
    )

    p2 = multiprocessing.Process(
        target=task,
        args=("Task 2",)
    )

    p3 = multiprocessing.Process(
        target=task,
        args=("Task 3",)
    )

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    print("Total execution time:", time.time() - start_time)


    """
Why is if __name__ == "__main__": important?
This is particularly important on macOS and Windows.

Python's multiprocessing may use the spawn start method.

With spawn, a fresh Python interpreter starts and imports the module again. Without the main guard, process creation could recursively happen.

Therefore, always use the main guard when creating multiprocessing workers in scripts
    """