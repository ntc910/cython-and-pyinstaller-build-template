
# Tested environment
Windows and Linux (Debian in WSL2)


# Setup

- Change the `PACKAGE` name in `scripts/build.py` as your wish
- Change the `package` name in `scripts/entry.py` as your wish

**NOTE:** 
- The `package` name **MUST** be similar to the folder name in `/src`
- NOTE: Every python code should be inside `package` folder


## Python venv setup
### 1. Python install manager (Windows)
Install [here](https://www.python.org/downloads/windows/)<br>
Pick a python version
```sh
py exec -V:3.13 -m venv .venv
```
Activate venv
```sh
.\.venv\Scripts\activate
```
### 2. pyenv (Linux)
Install [here](https://github.com/pyenv/pyenv) <br>

Install a python version
```sh
pyenv install 3.11
# Show  list installed python
pyenv versions
```

Pick a python version
```sh
pyenv local 3.11.15
python -m venv .venv
```
Activate venv
```sh
source .venv/bin/activate.fish
```

## Install packages
pip install -r requirements.txt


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

# Build to executable
Show help
```sh
python scripts/build.py -h
```

Build

```sh
python scripts/build.py -i
```
