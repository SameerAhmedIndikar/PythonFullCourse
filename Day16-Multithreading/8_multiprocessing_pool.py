"""
Multiprocessing Pool in Python

This script demonstrates how to use multiprocessing.Pool to parallelize function execution.
"""

import multiprocessing
import time

def worker(num):
    print(f"Process {num} starting")
    time.sleep(2)
    print(f"Process {num} finished")
    return num * num

def main():
    with multiprocessing.Pool(processes=3) as pool:
        results = pool.map(worker, range(5))
    print(f"Results: {results}")

if __name__ == "__main__":
    main()
