# 9_reload_module.py
# Reloading Modules in Python

import importlib
import mymodule  # Assume mymodule.py exists

def reload_mymodule():
    importlib.reload(mymodule)
    print("Module reloaded")

if __name__ == "__main__":
    reload_mymodule()
