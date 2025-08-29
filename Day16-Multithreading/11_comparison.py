"""
Comparison of Multithreading and Multiprocessing in Python

This script compares multithreading and multiprocessing performance on a CPU-bound task.
"""

import threading
import multiprocessing
import time

def cpu_bound_task(n):
    count = 0
    for i in range(n):
        count += i*i
    return count

def thread_worker(n):
    cpu_bound_task(n)

def process_worker(n):
    cpu_bound_task(n)

def main():
    n = 10**7

    print("Running with threads:")
    threads = []
    start = time.time()
    for _ in range(4):
        t = threading.Thread(target=thread_worker, args=(n,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    end = time.time()
    print(f"Threads took {end - start:.2f} seconds")

    print("\nRunning with processes:")
    processes = []
    start = time.time()
    for _ in range(4):
        p = multiprocessing.Process(target=process_worker, args=(n,))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    end = time.time()
    print(f"Processes took {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
