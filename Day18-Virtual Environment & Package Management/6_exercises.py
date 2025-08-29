'''Exercises on Virtual Environments & Package Management

This file contains 10 exercises with answers to practice concepts related to:
- Creating and activating virtual environments
- Managing dependencies with pip
- Using requirements.txt
- Understanding global vs virtual environments
'''

def exercise_1():
    print("Exercise 1: Create a virtual environment named 'env1'.")
    print("Answer:")
    print("python -m venv env1\n")

def exercise_2():
    print("Exercise 2: Activate the virtual environment 'env1' on Windows.")
    print("Answer:")
    print("env1\\Scripts\\activate\n")

def exercise_3():
    print("Exercise 3: Activate the virtual environment 'env1' on Unix or MacOS.")
    print("Answer:")
    print("source env1/bin/activate\n")

def exercise_4():
    print("Exercise 4: Install the package 'requests' using pip.")
    print("Answer:")
    print("pip install requests\n")

def exercise_5():
    print("Exercise 5: Upgrade the package 'requests' using pip.")
    print("Answer:")
    print("pip install --upgrade requests\n")

def exercise_6():
    print("Exercise 6: Uninstall the package 'requests' using pip.")
    print("Answer:")
    print("pip uninstall requests\n")

def exercise_7():
    print("Exercise 7: Generate a requirements.txt file from the current environment.")
    print("Answer:")
    print("pip freeze > requirements.txt\n")

def exercise_8():
    print("Exercise 8: Install packages from a requirements.txt file.")
    print("Answer:")
    print("pip install -r requirements.txt\n")

def exercise_9():
    print("Exercise 9: Explain the difference between global and virtual environments.")
    print("Answer:")
    print("Global environment is the system-wide Python installation.\n"
          "Virtual environment is an isolated environment for a project.\n"
          "Virtual environments prevent package conflicts and ensure project consistency.\n")

def exercise_10():
    print("Exercise 10: How to deactivate a virtual environment?")
    print("Answer:")
    print("Simply run the command: deactivate\n")

def run_all_exercises():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    exercise_7()
    exercise_8()
    exercise_9()
    exercise_10()

if __name__ == "__main__":
    run_all_exercises()
