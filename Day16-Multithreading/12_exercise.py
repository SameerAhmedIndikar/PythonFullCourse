"""
Multithreading and Multiprocessing Exercises

This script contains 10 questions and answers to test understanding of multithreading and multiprocessing concepts.
"""

questions_and_answers = [
    ("What is the Global Interpreter Lock (GIL) in Python?", 
     "The GIL is a mutex that protects access to Python objects, preventing multiple native threads from executing Python bytecodes at once."),
    ("When is multithreading preferred over multiprocessing?", 
     "Multithreading is preferred for I/O-bound tasks where threads spend time waiting for external events."),
    ("When is multiprocessing preferred over multithreading?", 
     "Multiprocessing is preferred for CPU-bound tasks to bypass the GIL and achieve true parallelism."),
    ("What is a thread in Python?", 
     "A thread is the smallest unit of execution within a process."),
    ("What is a process in Python?", 
     "A process is an independent program with its own memory space."),
    ("Name a synchronization primitive used in threading.", 
     "Lock, RLock, Semaphore, Event, Condition are examples."),
    ("How can threads communicate safely?", 
     "Using thread-safe queues like queue.Queue."),
    ("What module provides multiprocessing capabilities in Python?", 
     "The multiprocessing module."),
    ("What is ThreadPoolExecutor used for?", 
     "It manages a pool of threads to execute calls asynchronously."),
    ("How do you share data between processes?", 
     "Using multiprocessing.Manager or shared memory objects."),
]

def main():
    for i, (q, a) in enumerate(questions_and_answers, 1):
        print(f"Q{i}: {q}")
        print(f"A{i}: {a}\n")

if __name__ == "__main__":
    main()
