import os
import platform
import shutil
import subprocess

_MARKER = os.path.expanduser("~/.samsung_cli_deps_ok")

def _is_termux():
    return os.path.exists("/data/data/com.termux")

def ensure_deps():
    if shutil.which("adb") is None:
        print("ADB não encontrado.")
        if _is_termux():
            print("Instale com: pkg install android-tools")
        else:
            print("Instale o Android Platform Tools.")
        return False

    try:
        import rich
    except ImportError:
        print("Instale Rich com: python -m pip install rich")
        return False

    return True
