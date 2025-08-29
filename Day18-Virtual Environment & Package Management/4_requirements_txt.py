'''Using requirements.txt for Project Consistency

This script explains how to create and use a requirements.txt file to manage project dependencies.
'''

def explain_requirements_txt():
    explanation = '''
A requirements.txt file lists all the Python packages your project depends on, along with their versions.
This file helps ensure that everyone working on the project uses the same package versions, improving consistency.

Common commands:
- To generate requirements.txt from the current environment:
    pip freeze > requirements.txt

- To install packages from requirements.txt:
    pip install -r requirements.txt
'''
    print(explanation)

if __name__ == "__main__":
    explain_requirements_txt()
