"""
Introduction to Multithreading and Multiprocessing in Python

This script provides a basic overview and simple examples demonstrating the concepts of multithreading and multiprocessing.
"""

import threading
import multiprocessing
import time

def thread_function(name):
    print(f"Thread {name}: starting")
    time.sleep(2)
    print(f"Thread {name}: finishing")

def process_function(name):
    print(f"Process {name}: starting")
    time.sleep(2)
    print(f"Process {name}: finishing")

def main():
    print("=== Multithreading Example ===")
    threads = []
    for i in range(3):
        t = threading.Thread(target=thread_function, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\n=== Multiprocessing Example ===")
    processes = []
    for i in range(3):
        p = multiprocessing.Process(target=process_function, args=(i,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("\nSummary:")
    print("Multithreading allows multiple threads to run concurrently within the same process.")
    print("It is useful for I/O-bound tasks but limited by the Global Interpreter Lock (GIL) in CPU-bound tasks.")
    print("Multiprocessing runs multiple processes independently, bypassing the GIL, and is better for CPU-bound tasks.")

if __name__ == "__main__":
    main()
