import threading
import time


def task(name):
    print(
        f"{name} started | "
        f"Thread ID: {threading.get_ident()}"
    )

    time.sleep(2)

    print(f"{name} completed")

start_time = time.time()

# Creating Thread
t1 = threading.Thread(target=task, args=('Task 1',))
t2 = threading.Thread(target=task, args=('Task 2',))
t3 = threading.Thread(target=task, args=('Task 3',))
# target specifies the function the thread should execute.
# args provides arguments to that function.


# Start Thread
t1.start()
t2.start()
t3.start()

# # Wait for all threads 
t1.join()
t2.join()
t3.join()

# join() => The current thread should wait until this particular thread finishes execution

end_time = time.time()

print("Total execution time:", end_time - start_time)