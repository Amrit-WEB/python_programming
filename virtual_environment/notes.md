What is a Virtual Environment?

A Virtual Environment (venv) is an isolated Python environment that allows a project to have its own dependencies and package versions without affecting other Python projects or the global Python installation.

Why Do We Need It?
Problem

Suppose:

Project A requires Django 4.2
Project B requires Django 5.0

Installing both versions globally can create dependency conflicts.

Solution

Create a separate virtual environment for each project.

Laptop
│
├── Project-A
│ └── venv
│ └── Django 4.2
│
└── Project-B
└── venv
└── Django 5.0

Each project works independently.

Creating a Virtual Environment
Step 1: Create a Project Folder
mkdir myproject
cd myproject
Step 2: Create the Virtual Environment
python -m venv venv

Where this command denote =:

python → Python interpreter
-m venv → Run the venv module
venv → Name of the virtual environment

Project structure:

myproject
│
├── venv
│ ├── Scripts
│ ├── Lib
│ └── ...
Activating the Virtual Environment
Windows
venv\Scripts\activate

Output:

(venv) C:\myproject>
Linux / macOS
source venv/bin/activate
Installing Packages

Example:

pip install requests

The package is installed only inside the current virtual environment.

Viewing Installed Packages
pip list
Exporting Dependencies

Generate a requirements file:

pip freeze > requirements.txt

Example output:

requests==2.32.4
Installing Dependencies from requirements.txt
pip install -r requirements.txt

Useful when sharing projects with other developers.

Deactivating the Virtual Environment
deactivate

The terminal returns to the normal system Python environment.

Common Commands Cheat Sheet

# Create environment

python -m venv venv

# Activate (Windows)

venv\Scripts\activate

# Activate (Linux/Mac)

source venv/bin/activate

# Install package

pip install requests

# Show installed packages

pip list

# Export dependencies

pip freeze > requirements.txt

# Install dependencies

pip install -r requirements.txt

# Exit virtual environment

deactivate

Typical Python Project Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

This is usually the first setup done when starting a new Python project. 🚀
