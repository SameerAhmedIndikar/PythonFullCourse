
"""
Simulated File Downloads with Multithreading

This script simulates downloading multiple files concurrently using multithreading.
"""

import threading
import time
import random

def download_file(file_id):
    print(f"Starting download of file {file_id}")
    time_to_download = random.uniform(0.5, 2.0)
    time.sleep(time_to_download)
    print(f"Finished download of file {file_id} in {time_to_download:.2f} seconds")

def main():
    threads = []
    num_files = 5
    for i in range(1, num_files + 1):
        t = threading.Thread(target=download_file, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("All downloads completed.")

if __name__ == "__main__":
    main()
