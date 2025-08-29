"""
Thread Communication in Python

This script demonstrates how threads can communicate using the Queue module.
"""

import threading
import queue
import time

def producer(q):
    for i in range(5):
        print(f"Producing item {i}")
        q.put(i)
        time.sleep(0.5)
    q.put(None)  # Signal to consumer to stop

def consumer(q):
    while True:
        item = q.get()
        if item is None:
            break
        print(f"Consuming item {item}")
        time.sleep(1)
    print("Consumer done")

def main():
    q = queue.Queue()
    t1 = threading.Thread(target=producer, args=(q,))
    t2 = threading.Thread(target=consumer, args=(q,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Thread communication example completed.")

if __name__ == "__main__":
    main()
