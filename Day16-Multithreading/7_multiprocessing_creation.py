"""
Multiprocessing Process Creation in Python

This script demonstrates how to create and start processes using the multiprocessing module.
"""# ✅ Importing multiprocessing module and time (to simulate delay)
import multiprocessing
import time

# ✅ This is the task each process will run independently
def square_numbers():
    for i in range(5):
        print(f"[{multiprocessing.current_process().name}] Squaring {i}: {i*i}")
        time.sleep(1)  # simulate CPU work

# ✅ The main block ensures this doesn't run multiple times due to multiprocessing on Windows
if __name__ == "__main__":
    # Create two separate processes that run the same function
    process1 = multiprocessing.Process(target=square_numbers, name="Process-1")
    process2 = multiprocessing.Process(target=square_numbers, name="Process-2")

    # Start both processes
    process1.start()
    process2.start()

    # Wait for both to finish before continuing
    process1.join()
    process2.join()

    print("\n✅ Both processes completed!")
