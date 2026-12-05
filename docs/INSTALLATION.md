# Installation

Samsung-CLI is a command-line project for Samsung device diagnostics and firmware archive inspection.

## Requirements

- Python 3.9 or newer
- Git (to clone the repository)
- Rich (installed automatically by the project package)
- Android Debug Bridge (ADB) for operations that communicate with an Android device

## Termux

```bash
pkg update
pkg install python git android-tools
git clone https://github.com/PedroCaioTWRP/Samsung-CLI.git
cd Samsung-CLI
python -m pip install .
```

Start the application:

```bash
samsung
```

If the `samsung` command is not available, try:

```bash
python -m samsung.cli
```

## Linux, macOS and Windows

1. Install Python 3.9 or newer.
2. Install Git.
3. Clone the repository:

```bash
git clone https://github.com/PedroCaioTWRP/Samsung-CLI.git
cd Samsung-CLI
```

4. Install the project:

```bash
python -m pip install .
```

5. Run:

```bash
samsung
```

On some systems, use `python3` instead of `python`.
