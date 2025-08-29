'''Managing Dependencies Using pip

This script demonstrates basic pip commands for installing, upgrading, and uninstalling packages.
'''

import subprocess
import sys

def install_package(package_name):
    '''Install a package using pip.'''
    print(f"Installing package: {package_name}")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])

def upgrade_package(package_name):
    '''Upgrade a package using pip.'''
    print(f"Upgrading package: {package_name}")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", package_name])

def uninstall_package(package_name):
    '''Uninstall a package using pip.'''
    print(f"Uninstalling package: {package_name}")
    subprocess.check_call([sys.executable, "-m", "pip", "uninstall", "-y", package_name])

if __name__ == "__main__":
    # Example usage:
    install_package("requests")
    upgrade_package("requests")
    uninstall_package("requests")
