import multiprocessing
import os

def worker():
    print("Worker process:", os.getpid())


if __name__ == "__main__":

    print("Starting process")
    print("main process id: ", os.getpid())
    p = multiprocessing.Process(target=worker)

    p.start()
    p.join()

    print("Process completed")