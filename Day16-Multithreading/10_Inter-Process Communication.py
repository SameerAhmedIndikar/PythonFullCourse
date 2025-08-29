# 1. ✅ multiprocessing.Value (share one variable)
from multiprocessing import Process, Value
import time

# Increment the shared value
def add_100(number):
    for _ in range(100):
        time.sleep(0.01)
        number.value += 1  # modify shared value

if __name__ == "__main__":
    shared_number = Value('i', 0)  # 'i' = integer, initial value = 0

    p1 = Process(target=add_100, args=(shared_number,))
    p2 = Process(target=add_100, args=(shared_number,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()

    print("✅ Final result:", shared_number.value)


# ---------------------------------------------------------------------------


# 2. ✅ multiprocessing.Array (share a list)
from multiprocessing import Process, Array

def square_elements(arr):
    for i in range(len(arr)):
        arr[i] = arr[i] * arr[i]

if __name__ == "__main__":
    numbers = Array('i', [1, 2, 3, 4])

    p = Process(target=square_elements, args=(numbers,))
    p.start()
    p.join()

    print("✅ Squared Array:", list(numbers))


# ---------------------------------------------------------------------------

# 3. ✅ multiprocessing.Queue (send/receive messages)

from multiprocessing import Process, Queue

def worker(q):
    q.put("Hello from process!")  # send message

if __name__ == "__main__":
    q = Queue()

    p = Process(target=worker, args=(q,))
    p.start()
    p.join()

    print("✅ Message received:", q.get())  # receive message
