import subprocess
import sys
from rich.console import Console
from samsung import deps

VERSION = "1.0.0"
console = Console()

ORANGE = "bold color(208)"
WHITE = "bold white"
DIM = "dim"
RED = "bold red"

TOOLS = {
    "1": ("Samsung Bootloader Information", "samsung.modules.device"),
    "2": ("Samsung Firmware Information", "samsung.modules.firmware"),
    "3": ("Samsung Device Assistant", "samsung.modules.adb"),
    "4": ("Firmware Content Extractor", "samsung.modules.diagnostics"),
    "5": ("Samsung Account Information", "samsung.modules.account"),
}

def print_header():
    console.print()
    console.print(
        f"[{ORANGE}]▌[/] [{WHITE}]Samsung[/][{ORANGE}]Tool[/]  [{DIM}]v{VERSION}[/]"
    )
    console.print("  [dim]PedroCaioTWRP[/]\n")

def print_menu():
    console.print(f"[{ORANGE}]▌[/] [{WHITE}]Operations[/]\n")
    for key, (desc, _) in TOOLS.items():
        console.print(f"  [{ORANGE}]{key}[/]  {desc}")
    console.print(f"\n  [{ORANGE}]q[/]  Quit\n")

def get_choice():
    if len(sys.argv) > 1:
        return sys.argv[1].lower()
    try:
        return console.input(
            f"[{ORANGE}]▌[/] [{WHITE}]Choice[/] [{DIM}]›[/] "
        ).strip().lower()
    except (KeyboardInterrupt, EOFError):
        console.print(f"\n[{ORANGE}]Cancelled[/]")
        sys.exit(0)

def main():
    if deps.ensure_deps() is False:
        sys.exit(1)

    print_header()
    print_menu()
    choice = get_choice()

    if choice in ("q", "quit", "exit"):
        sys.exit(0)

    if choice not in TOOLS:
        console.print(f"[{RED}]✗[/] Invalid choice: {choice}")
        sys.exit(1)

    desc, module = TOOLS[choice]
    console.print(f"\n[{ORANGE}]▌[/] {desc}\n")
    subprocess.run([sys.executable, "-m", module])

if __name__ == "__main__":
    main()
