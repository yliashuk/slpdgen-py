#!/usr/bin/env python3
"""Build slpdgen standalone binary with PyInstaller. Works on Linux and Windows."""
import shutil
import subprocess
import sys
from pathlib import Path

WIN = sys.platform == 'win32'
VENV = Path('.venv-build')
VENV_PYTHON = VENV / ('Scripts/python.exe' if WIN else 'bin/python')

if not VENV_PYTHON.exists():
    subprocess.run([sys.executable, '-m', 'venv', VENV], check=True)

subprocess.run([VENV_PYTHON, '-m', 'pip', 'install', 
                '-r', 'requirements.txt', 'pyinstaller'
                ], check=True)

subprocess.run([
    VENV_PYTHON, '-m', 'PyInstaller', 
    '--onefile', 
    '--name', 'slpdgen-py',
    *([] if WIN else ['--strip']),
    '--add-data', 'src/backends/python/templates:backends/python/templates',
    '--add-data', 'src/backends/dissector/templates:backends/dissector/templates',
    'src/main.py',
], check=True)

shutil.rmtree('build', ignore_errors=True)
Path('slpdgen-py.spec').unlink(missing_ok=True)

exe = Path('dist') / ('slpdgen-py.exe' if WIN else 'slpdgen-py')
print(f'Binary: {exe} ({exe.stat().st_size >> 20} MB)')