# Python Virtual Environment (venv)

## Table of Contents

1. What is a Virtual Environment?
2. Why Do We Need It?
3. Creating a Virtual Environment
4. Activating a Virtual Environment
5. Installing Packages
6. Managing Dependencies
7. Deactivating the Environment
8. Common Commands
9. Best Practices
10. Quick Summary

---

# 1. What is a Virtual Environment?

A **Virtual Environment** is an isolated Python environment created for a specific project.

It allows each project to have its own:

- Python packages
- Package versions
- Dependencies

without affecting other Python projects or the global Python installation.

---

# 2. Why Do We Need It?

Imagine:

Project A requires:

```text id="1z7j6z"
Django 4.2
```

Project B requires:

```text id="mr90jo"
Django 5.0
```

Installing packages globally can create version conflicts.

A virtual environment solves this problem by keeping project dependencies isolated.

---

# Example

```text id="gz9f6v"
Laptop
│
├── Project-A
│   └── venv
│       └── Django 4.2
│
└── Project-B
    └── venv
        └── Django 5.0
```

Each project manages its own packages independently.

---

# 3. Creating a Virtual Environment

## Create a Project Folder

```bash id="yzvn7r"
mkdir myproject
cd myproject
```

---

## Create the Virtual Environment

```bash id="fw5ey8"
python -m venv venv
```

### Breakdown

```text id="s5zb7v"
python    → Python interpreter
-m venv   → Run venv module
venv      → Environment name
```

---

## Generated Structure

```text id="g7u2l2"
myproject/
│
├── venv/
│   ├── Scripts/
│   ├── Lib/
│   ├── Include/
│   └── pyvenv.cfg
```

---

# 4. Activating a Virtual Environment

## Windows

```bash id="ckhnml"
venv\Scripts\activate
```

Output:

```bash id="0p7vkl"
(venv) C:\myproject>
```

---

## Linux / macOS

```bash id="n0v6bm"
source venv/bin/activate
```

Output:

```bash id="1vzn9t"
(venv) $
```

The `(venv)` prefix indicates the environment is active.

---

# 5. Installing Packages

Install packages using pip.

Example:

```bash id="qobqmk"
pip install requests
```

---

## Verify Installation

```bash id="t3fhrx"
pip list
```

Example:

```text id="p9z7jv"
Package     Version
----------- -------
requests    2.32.4
pip         25.x
```

---

# 6. Managing Dependencies

## Generate requirements.txt

```bash id="y6k7nz"
pip freeze > requirements.txt
```

Example:

```text id="0xv1r4"
requests==2.32.4
```

---

## Install Dependencies from File

```bash id="n9nsgm"
pip install -r requirements.txt
```

Useful when:

- Sharing projects
- Deploying applications
- Setting up projects on another machine

---

# 7. Deactivating the Environment

Exit the virtual environment:

```bash id="l7tz0x"
deactivate
```

After deactivation, the terminal returns to the global Python environment.

---

# 8. Common Commands

## Create Environment

```bash id="vd1ulc"
python -m venv venv
```

---

## Activate Environment (Windows)

```bash id="8m9h8e"
venv\Scripts\activate
```

---

## Activate Environment (Linux/macOS)

```bash id="j3l0oa"
source venv/bin/activate
```

---

## Install Package

```bash id="ql2e8w"
pip install package_name
```

Example:

```bash id="dfw4t6"
pip install requests
```

---

## Show Installed Packages

```bash id="wdhlnk"
pip list
```

---

## Export Dependencies

```bash id="mjlwmc"
pip freeze > requirements.txt
```

---

## Install Dependencies

```bash id="ah7cf3"
pip install -r requirements.txt
```

---

## Exit Environment

```bash id="j6gtg7"
deactivate
```

---

# 9. Best Practices

## Always Create a Virtual Environment

Create a virtual environment for every Python project.

---

## Add venv to .gitignore

Do not commit the virtual environment folder to Git.

Example:

```gitignore id="wpg9v2"
venv/
```

---

## Commit requirements.txt

Commit:

```text id="zkh7sl"
requirements.txt
```

Do not commit:

```text id="t5m3ah"
venv/
```

---

## Use Meaningful Environment Names

Common names:

```text id="jjfcgm"
venv
env
.venv
```

Most developers use:

```text id="hmd5z6"
venv
```

---

# 10. Quick Summary

| Command                           | Purpose                    |
| --------------------------------- | -------------------------- |
| `python -m venv venv`             | Create virtual environment |
| `venv\Scripts\activate`           | Activate (Windows)         |
| `source venv/bin/activate`        | Activate (Linux/macOS)     |
| `pip install package`             | Install package            |
| `pip list`                        | View installed packages    |
| `pip freeze > requirements.txt`   | Export dependencies        |
| `pip install -r requirements.txt` | Install dependencies       |
| `deactivate`                      | Exit environment           |

---

# Typical Project Setup

```bash id="rlrjlwm"
# Create project
mkdir myproject
cd myproject

# Create virtual environment
python -m venv venv

# Activate environment
venv\Scripts\activate

# Install dependencies
pip install requests

# Save dependencies
pip freeze > requirements.txt
```

---

# Key Takeaway

A Virtual Environment provides an isolated workspace for a Python project, ensuring that dependencies remain separate, reproducible, and conflict-free.
