
import threading

counter = 0

def increment():
    global counter

    for _ in range(100000):
        counter += 1


threads = []

for _ in range(5):
    thread = threading.Thread(target=increment)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Expected:", 500000)
print("Actual:", counter)
