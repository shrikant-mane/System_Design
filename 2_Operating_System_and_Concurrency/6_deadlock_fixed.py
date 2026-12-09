
import threading
import time

lock_a = threading.Lock()
lock_b = threading.Lock()


def task_a():
    with lock_a:
        print("Thread A acquired lock A")

        with lock_b:
            print("Thread A acquired lock B")
            time.sleep(1)

    print("Thread A completed")


def task_b():
    with lock_a:
        print("Thread B acquired lock A")

        with lock_b:
            print("Thread B acquired lock B")
            time.sleep(1)

    print("Thread B completed")


thread_a = threading.Thread(target=task_a)
thread_b = threading.Thread(target=task_b)

thread_a.start()
thread_b.start()

thread_a.join()
thread_b.join()

print("Program completed")
