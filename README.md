# Shredio · macOS storage utility

A Python desktop prototype for exploring disk usage, identifying large files and reviewing application leftovers. A Tkinter interface groups storage, browser data and maintenance operations into separate panels.

> **Review before running.** Some actions permanently delete files, clear history or change system settings. The scripts contain machine-specific paths. Use an isolated macOS test environment with disposable files.

## Source tour

| Area | Where to start |
| --- | --- |
| Interface and confirmation dialogs | [Main Tkinter application](PYTHON/final.py) |
| File discovery | [Large files](PYTHON/large.py) and [extension finder](PYTHON/extension_finder.py) |
| Storage maintenance | [Caches](PYTHON/cache.py) and [application removal](PYTHON/uninstaller.py) |
| macOS integration | [Launch agents](PYTHON/launchagents.py) and [Spotlight](PYTHON/spotlight.py) |

## Inspect without running cleanup

Use a Python 3 installation with Tk support. Pillow supplies the image bindings used by the interface.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Pillow
python -m tkinter
python -m py_compile PYTHON/final.py
```

The Tk command opens a test window. The compile check reads the application source without executing its top-level code.

Before trying a panel, trace its button callback to the filesystem operation. In `final.py`, compare `count_files_and_folders` with `delete_files_and_folders` and check the target passed through `confirm_delete`. Redirect paths to a disposable directory, review icon locations and avoid elevated privileges.
