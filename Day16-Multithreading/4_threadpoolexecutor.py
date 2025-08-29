"""
ThreadPoolExecutor in Python

This script demonstrates how to use ThreadPoolExecutor from the concurrent.futures module to manage a pool of threads.
"""

from concurrent.futures import ThreadPoolExecutor
import time
import random

def task(name):
    print(f"Task {name} starting")
    time_to_sleep = random.uniform(0.5, 2.0)
    time.sleep(time_to_sleep)
    print(f"Task {name} finished after {time_to_sleep:.2f} seconds")
    return name

def main():
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(task, i) for i in range(5)]

        for future in futures:
            result = future.result()
            print(f"Result from task {result}")

if __name__ == "__main__":
    main()
