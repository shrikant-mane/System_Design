
import threading
import time

lock_a = threading.Lock()
lock_b = threading.Lock()


def task_a():
    print("Thread A: Acquiring lock A")
    lock_a.acquire()

    print("Thread A: Lock A acquired")

    time.sleep(1)

    print("Thread A: Waiting for lock B")
    lock_b.acquire()

    print("Thread A: Lock B acquired")

    lock_b.release()
    lock_a.release()


def task_b():
    print("Thread B: Acquiring lock B")
    lock_b.acquire()

    print("Thread B: Lock B acquired")

    time.sleep(1)

    print("Thread B: Waiting for lock A")
    lock_a.acquire()

    print("Thread B: Lock A acquired")

    lock_a.release()
    lock_b.release()


thread_a = threading.Thread(target=task_a)
thread_b = threading.Thread(target=task_b)

thread_a.start()
thread_b.start()

thread_a.join()
thread_b.join()

print("Program completed")
