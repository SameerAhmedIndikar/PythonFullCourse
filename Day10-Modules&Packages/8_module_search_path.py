# 8_module_search_path.py
# Python Module Search Path

import sys

def show_module_search_path():
    print("Python module search path (sys.path):")
    for path in sys.path:
        print(path)

if __name__ == "__main__":
    show_module_search_path()
