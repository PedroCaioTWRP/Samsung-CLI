import shutil


def ensure_deps():
    try:
        import rich  # noqa: F401
    except ImportError:
        print("Missing dependency: rich")
        print("Install it with: python -m pip install 'rich>=13.0.0'")
        return False

    if shutil.which("adb") is None:
        print("Note: ADB was not found.")
        print("ADB-only features need Android Platform Tools.")
        print("Termux: pkg install android-tools")
        print("Offline firmware archive inspection still works.")
    return True
