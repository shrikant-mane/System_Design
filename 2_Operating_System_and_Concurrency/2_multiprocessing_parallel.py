import multiprocessing
import time


def task(name):

    print(
        f"{name} started | "
        f"PID: {multiprocessing.current_process().pid}"
    )

    time.sleep(2)

    print(f"{name} completed")


if __name__ == "__main__":

    start = time.perf_counter()

    processes = []

    for i in range(3):

        process = multiprocessing.Process(
            target=task,
            args=(f"Task {i + 1}",)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")