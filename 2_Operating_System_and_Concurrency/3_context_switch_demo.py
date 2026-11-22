import os
import time
import resource
import threading


def get_context_switches():
    usage = resource.getrusage(resource.RUSAGE_SELF)

    return {
        "voluntary": usage.ru_nvcsw,
        "involuntary": usage.ru_nivcsw
    }


def io_task():
    time.sleep(1)


def cpu_task():
    total = 0

    for i in range(5_000_000):
        total += i * i


def run_experiment(name, function):
    before = get_context_switches()

    start = time.perf_counter()

    function()

    end = time.perf_counter()

    after = get_context_switches()

    print(f"\n{name}")
    print(f"Execution time: {end - start:.2f} seconds")

    print(
        "Voluntary context switches:",
        after["voluntary"] - before["voluntary"]
    )

    print(
        "Involuntary context switches:",
        after["involuntary"] - before["involuntary"]
    )


def sequential_io():
    io_task()
    io_task()
    io_task()


def threaded_io():
    threads = []

    for _ in range(3):
        t = threading.Thread(target=io_task)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


def threaded_cpu():
    threads = []

    for _ in range(3):
        t = threading.Thread(target=cpu_task)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


if __name__ == "__main__":

    run_experiment(
        "Sequential I/O",
        sequential_io
    )

    run_experiment(
        "Threaded I/O",
        threaded_io
    )

    run_experiment(
        "Threaded CPU",
        threaded_cpu
    )