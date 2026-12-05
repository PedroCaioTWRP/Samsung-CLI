
import subprocess
import sys

from rich.console import Console
from samsung import deps
from samsung.theme import animate_text

VERSION = "1.0.0"
AUTHOR = "PedroCaioTWRP"

console = Console()
ORANGE = "bold #00E5FF"
RED = "bold red"

TOOLS = {
    "1": ("Unlock Bootloader", "samsung.modules.device"),
    "2": ("Flash Samsung Firmware", "samsung.modules.firmware"),
    "3": ("Samsung Assistant", "samsung.modules.adb"),
    "4": ("Firmware Content Extractor", "samsung.modules.diagnostics"),
    "5": ("Apply Unlock Permission", "samsung.modules.account"),
    "6": ("Samsung Device Detector", "samsung.modules.device_info"),
    "7": ("Bootloader Manager", "samsung.modules.bootloader"),
}


def print_header():
    console.print()
    animate_text(console, "SamsungTool", duration=2.0)
    console.print(f"  [dim]v{VERSION}[/]")
    console.print(f"  [dim]{AUTHOR}[/]\\n")


def print_menu():
    console.print(f"[{ORANGE}]▌[/] Operations\n")

    for number, (name, _) in TOOLS.items():
        console.print(f"  [{ORANGE}]{number}[/]  {name}")

    console.print(f"\n  [{ORANGE}]q[/]  Quit\n")


def run_module(module):
    try:
        subprocess.run(
            [sys.executable, "-m", module],
            check=False
        )
    except KeyboardInterrupt:
        console.print("\n[yellow]Operation interrupted.[/]")
    except OSError as error:
        console.print(f"\n[red]Execution error: {error}[/]")


def main():
    if not deps.ensure_deps():
        return

    print_header()

    while True:
        print_menu()

        try:
            choice = console.input(
                f"[{ORANGE}]▌[/] Choice › "
            ).strip().lower()
        except (KeyboardInterrupt, EOFError):
            choice = "q"

        if choice in ("q", "quit", "exit"):
            console.print(
                "\n[bold #00E5FF]SamsungTool closed.[/]"
            )
            break

        if choice not in TOOLS:
            console.print(f"\n[{RED}]✗ Invalid choice.[/]")
            continue

        name, module = TOOLS[choice]

        console.print(f"\n[{ORANGE}]▌[/] {name}\n")
        run_module(module)

        try:
            console.input(
                "\n[dim]Press Enter to return to Operations...[/]"
            )
        except (KeyboardInterrupt, EOFError):
            break

        console.print()


if __name__ == "__main__":
    main()

