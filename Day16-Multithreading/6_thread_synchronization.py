"""
Thread Synchronization in Python

This script demonstrates the use of synchronization primitives such as Lock, RLock, and Semaphore to manage access to shared resources among threads.
"""

import threading
import time

# Example using Lock
def lock_example(lock, thread_num):
    print(f"Thread {thread_num} waiting to acquire lock")
    with lock:
        print(f"Thread {thread_num} has acquired lock")
        time.sleep(1)
    print(f"Thread {thread_num} has released lock")

# Example using RLock (reentrant lock)
def rlock_example(rlock, thread_num):
    print(f"Thread {thread_num} attempting to acquire RLock first time")
    rlock.acquire()
    print(f"Thread {thread_num} acquired RLock first time")
    rlock.acquire()
    print(f"Thread {thread_num} acquired RLock second time")
    time.sleep(1)
    rlock.release()
    print(f"Thread {thread_num} released RLock once")
    rlock.release()
    print(f"Thread {thread_num} released RLock twice")

# Example using Semaphore
def semaphore_example(sem, thread_num):
    print(f"Thread {thread_num} waiting to acquire semaphore")
    sem.acquire()
    print(f"Thread {thread_num} acquired semaphore")
    time.sleep(1)
    sem.release()
    print(f"Thread {thread_num} released semaphore")

def main():
    print("=== Lock Example ===")
    lock = threading.Lock()
    threads = []
    for i in range(3):
        t = threading.Thread(target=lock_example, args=(lock, i))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

    print("\n=== RLock Example ===")
    rlock = threading.RLock()
    t = threading.Thread(target=rlock_example, args=(rlock, 1))
    t.start()
    t.join()

    print("\n=== Semaphore Example ===")
    sem = threading.Semaphore(2)  # Allow up to 2 threads to access
    threads = []
    for i in range(4):
        t = threading.Thread(target=semaphore_example, args=(sem, i))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

    print("All synchronization examples completed.")

if __name__ == "__main__":
    main()
