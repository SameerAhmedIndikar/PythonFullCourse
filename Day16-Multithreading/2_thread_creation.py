"""
Thread Creation and Starting in Python

This script demonstrates how to create and start threads using the threading module.
"""

import threading
import time

def worker(number):
    print(f"Thread {number} starting")
    time.sleep(1)
    print(f"Thread {number} finished")

def main():
    threads = []
    for i in range(5):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("All threads have finished execution.")

if __name__ == "__main__":
    main()
