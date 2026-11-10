# Nexora

## Getting started

Nexora is a Python project. Create and activate an isolated environment before
installing project dependencies or running the application. Choose **one** of
the options below.

### Clone the repository

```powershell
git clone https://github.com/amitabh-chakravertty/Nexora.git
cd Nexora
```

### Option 1: Conda

Create and activate a Conda environment:

```powershell
conda create --name nexora python=3.14
conda activate nexora
```

### Option 2: Python `venv` (recommended)

`venv` is included with Python and is a lightweight choice when you do not need
Conda's package and environment management:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for the current terminal session
and try again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

With either environment activated, install the project dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

This repository does not currently include a Python application entry point.
Add its run command here when one is available.

### Deactivate the environment

When you are finished, run:

```powershell
deactivate
```

For Conda, `conda deactivate` can be used instead.
