from setuptools import setup, find_packages, Extension
from Cython.Build import cythonize
import os
import re
import sys
import glob
import shutil
import subprocess

from config import PACKAGE_NAME, PYINSTALLER_PACKAGES, PYINSTALLER_HIDDEN_IMPORTS, PYINSTALLER_METADATA_PACKAGES

PACKAGE = PACKAGE_NAME
CYTHON_DIR = "build/cython"
LIB_DIR_RE = re.compile(r".*lib\..*-cpython-([0-9]*)")

FILE_DIR = os.path.dirname(__file__)
BASE_DIR = os.path.abspath(os.path.dirname(FILE_DIR))
SRC_DIR = os.path.join(BASE_DIR, "src")
BUILD_DIR = os.path.join(BASE_DIR, "build")
MY_MODULES = []


def get_export_name(file_path):
    relative_path = os.path.relpath(file_path, SRC_DIR)
    module_name = os.path.splitext(relative_path)[0].replace(os.path.sep, ".")
    print(f"Module: {module_name}")
    return module_name


def run_command(command):
    print(f"Running: {command}")
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        sys.exit(1)


def get_venv_lib_dir():
    venv_dir = os.path.join(BASE_DIR, ".venv") 
    if sys.platform.startswith("win"):
        return os.path.join(venv_dir, "Lib", "site-packages")
    else:
        python_dir = f"python{sys.version_info.major}.{sys.version_info.minor}"
        lib_dirs = ["lib64", "lib"]

        for lib_dir in lib_dirs:
            site_packages = os.path.join(venv_dir, lib_dir, python_dir, "site-packages")
            if os.path.exists(site_packages):
                return site_packages

        raise RuntimeError("Could not find venv lib directory")


def cython_build():
    src_pattern = os.path.join(SRC_DIR, "**", "*.py")
    all_py_files = glob.glob(src_pattern, recursive=True)

    extensions = []
    for file in all_py_files:
        module_name = get_export_name(file)
        # if module_name.endswith("__main__"):
        #     if module_name.count(".") == 1:
        #         continue
        if not module_name.endswith(".__init__"):
            MY_MODULES.append(module_name)
        extensions.append(Extension(module_name, [file]))

    setup(
        name=PACKAGE,
        version="0.1",
        package_dir={"": "src"},
        packages=find_packages(where="src"),
        ext_modules=cythonize(
            extensions,
            compiler_directives={
                "language_level": "3",
                "embedsignature": True,
            },
            build_dir=CYTHON_DIR,
        ),
        script_args=["build_ext"],
    )


def clean_old_package_in_venv():
    venv_lib_dir = get_venv_lib_dir()
    package_dir = os.path.join(venv_lib_dir, PACKAGE)

    if os.path.exists(package_dir):
        print(f"Cleaning old package: {package_dir}")
        shutil.rmtree(package_dir)


def install_lib_to_venv():
    build_output = glob.glob(f"{BUILD_DIR}/*")
    lib_dir = ""
    for dir in build_output:
        if LIB_DIR_RE.match(dir):
            lib_dir = dir

    venv_lib_dir = get_venv_lib_dir()

    if not lib_dir or not venv_lib_dir:
        sys.exit(1)

    clean_old_package_in_venv()
    
    shutil.copytree(lib_dir, venv_lib_dir, dirs_exist_ok=True)

    if "-s" in sys.argv:
        runtime_pattern = os.path.join(BUILD_DIR, "pyarmor_runtime_*")
        runtimes = glob.glob(runtime_pattern)

        if not runtimes or not venv_lib_dir:
            sys.exit(1)

        src_runtime_dir = runtimes[0]
        runtime_name = os.path.basename(src_runtime_dir)
        dst_runtime_dir = os.path.join(venv_lib_dir, runtime_name)
        shutil.copytree(src_runtime_dir, dst_runtime_dir, dirs_exist_ok=True)
    
    print("Installed package to venv!")


def main():
    global SRC_DIR

    if "-h" in sys.argv:
        print("-s: sercure build with pyarmor (not ready)")
        print("-c: clean up old library output, use this incase file name changes or remove files")
        print("-i: run pyinstaller after cython build")
        sys.exit()

    if "-s" in sys.argv:
        SRC_DIR = os.path.join(BUILD_DIR, "src")
        PACKAGE_DIR = os.path.join(SRC_DIR, PACKAGE)
        run_command(f"pyarmor gen -O {SRC_DIR} -r -i --no-wrap {PACKAGE_DIR}")

    if "-c" in sys.argv:
        build_output = glob.glob(f"{BUILD_DIR}/*")
        for dir in build_output:
            if LIB_DIR_RE.match(dir):
                shutil.rmtree(dir)

    cython_build()
    install_lib_to_venv()

    print(MY_MODULES)

    if "-i" in sys.argv:
        from pyinstaller import build
        build(PACKAGE, MY_MODULES, PYINSTALLER_PACKAGES, PYINSTALLER_HIDDEN_IMPORTS, PYINSTALLER_METADATA_PACKAGES)


if __name__ == "__main__":
    main()
