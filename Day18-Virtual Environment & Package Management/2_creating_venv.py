'''Creating and Activating Virtual Environments with venv

This script demonstrates how to create and activate virtual environments using the built-in venv module.
'''

import os
import sys
import subprocess

def create_virtualenv(env_name="venv"):
    '''Create a virtual environment with the given name.'''
    print(f"Creating virtual environment '{env_name}'...")
    subprocess.check_call([sys.executable, "-m", "venv", env_name])
    print(f"Virtual environment '{env_name}' created.")

def activation_instructions(env_name="venv"):
    '''Print instructions to activate the virtual environment based on the OS.'''
    if os.name == "nt":  # Windows
        activate_cmd = f"{env_name}\\Scripts\\activate"
    else:  # Unix or MacOS
        activate_cmd = f"source {env_name}/bin/activate"
    print(f"To activate the virtual environment, run:\n{activate_cmd}")

if __name__ == "__main__":
    create_virtualenv()
    activation_instructions()
