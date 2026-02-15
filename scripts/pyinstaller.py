import PyInstaller.__main__
import time
import os
from datetime import timedelta
from PyInstaller.utils.hooks import collect_all, collect_submodules, collect_data_files


def safe_collect_all(pkg):
    try:
        d, b, h = collect_all(pkg)
        print(f"Collected {pkg}: {len(d)} datas, {len(b)} binaries, {len(h)} hidden")
        return d, b, h
    except Exception as e:
        print(f"Warning: collect_all({pkg}) failed: {e}")
        return [], [], []


def build(project_name, my_modules, debug=False):
    """
    Build executable using PyInstaller

    Args:
        project_name: Tên project (default: "SpecRag")
        my_modules: List custom modules need for hidden imports
        debug: Enable debug mode
    """
    if my_modules is None:
        my_modules = []

    start_time = time.perf_counter()

    datas = []
    binaries = []
    hidden_imports = []

    # If you get the error module not found, you MUST add them manually
    packages = [
        # "torch",
        # "transformers",
    ]

    for pkg in packages:
        d, b, h = safe_collect_all(pkg)
        datas += d
        binaries += b
        hidden_imports += h


    hidden_imports += [
        # "transformers.integrations",
        # "transformers.utils",
    ]

    # hidden_imports += collect_submodules("transformers")
    hidden_imports += my_modules

    # Packages need copy metadata
    metadata_packages = [
        # "transformers",
        # "torch",
    ]

    # Build arguments
    args = [
        "./scripts/entry.py",
        "-D",
        f"-n={project_name}",
        "--clean",
        "-y",
        *([f"--copy-metadata={pkg}" for pkg in metadata_packages] if metadata_packages else []),
        *([f"--add-data={src}{os.pathsep}{dest}" for src, dest in datas] if datas else []),
        *([f"--add-binary={src}{os.pathsep}{dest}" for src, dest in binaries] if binaries else []),
        *([f"--hidden-import={hi}" for hi in hidden_imports] if hidden_imports else []),
        *((["--debug", "imports", "--log-level", "DEBUG"]) if debug else []),
    ]

    print(f"Building {project_name}...")
    PyInstaller.__main__.run(args)

    end_time = time.perf_counter()
    elapsed = timedelta(seconds=int(end_time - start_time))
    print(f"✓ Build finished: {elapsed}")
