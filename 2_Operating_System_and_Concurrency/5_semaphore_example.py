
import threading
import time

# Allow only 2 threads at a time
semaphore = threading.Semaphore(2)


def access_resource(thread_name):
    print(f"{thread_name} is waiting")

    with semaphore:
        print(f"{thread_name} entered resource")

        time.sleep(2)

        print(f"{thread_name} leaving resource")


threads = []

for i in range(5):
    thread = threading.Thread(
        target=access_resource,
        args=(f"Thread-{i + 1}",)
    )

    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("All threads completed")
