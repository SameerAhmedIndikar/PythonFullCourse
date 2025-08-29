"""
Multiprocessing Shared Memory in Python

This script demonstrates sharing data between processes using multiprocessing.Manager.
"""

import multiprocessing
import time

def worker(shared_list, num):
    print(f"Process {num} starting")
    shared_list.append(num)
    time.sleep(1)
    print(f"Process {num} finished")

def main():
    with multiprocessing.Manager() as manager:
        shared_list = manager.list()
        processes = []
        for i in range(5):
            p = multiprocessing.Process(target=worker, args=(shared_list, i))
            processes.append(p)
            p.start()

        for p in processes:
            p.join()

        print(f"Shared list contents: {list(shared_list)}")

if __name__ == "__main__":
    main()
