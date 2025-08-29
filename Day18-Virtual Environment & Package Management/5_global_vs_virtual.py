'''Difference Between Global and Virtual Environments

This script explains the difference between global Python environments and virtual environments.
'''

def explain_difference():
    explanation = '''
Global Environment:
- The default Python environment installed on your system.
- Packages installed here are available system-wide.
- Installing packages globally can lead to version conflicts between projects.

Virtual Environment:
- An isolated Python environment created for a specific project.
- Allows managing project-specific dependencies without affecting the global environment.
- Helps maintain project consistency and avoid conflicts.

Best practice is to use virtual environments for each project to isolate dependencies.
'''
    print(explanation)

if __name__ == "__main__":
    explain_difference()
