
# Tested environment
Windows and Linux (Ubuntu in WSL2)


# Setup

1. Change the `PACKAGE` name in `scripts/build.py`


## Python venv setup
### 1. Python install manager (Windows)
Pick a python version
```sh
py exec -V:3.13 -m venv .venv
```
Activate venv
```sh
.\.venv\Scripts\activate
```
### 2. pyenv (Linux)
Pick a python version
```sh
pyenv local 3.13.9
python -m venv .venv
```
Activate venv
```sh
source .venv/bin
```

## Install packages
pip install -r .\requirements.txt


<br>

# Build your package to cython
This command will scan the the `src` folder and install the `package` to venv as a lib.<br>
If you modify the code in `src`, you **MUST** build again.
```sh
python scripts/build.py
```
You may get this error:
```
error: Microsoft Visual C++ 14.0 or greater is required. Get it with "Microsoft C++ Build Tools": https://visualstudio.microsoft.com/visual-cpp-build-tools/
```
Just install Visual Studio with invidual components (Tested with Community 2026):
- MSVC Build Tools for x64/x86 (latest)
- Windows 11 SDK

# Run the program
```sh
python scripts/entry.py
```
