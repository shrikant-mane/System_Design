import threading
import time


def task(name):
    print(f"{name} started")

    time.sleep(2)

    print(f"{name} completed")


start = time.perf_counter()

threads = []

for i in range(3):

    thread = threading.Thread(
        target=task,
        args=(f"Task {i + 1}",)
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


end = time.perf_counter()

print(f"Total time: {end - start:.2f} seconds")