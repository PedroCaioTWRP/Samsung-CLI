import platform
import subprocess
import zipfile
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()


def getprop(prop):
    try:
        result = subprocess.run(
            ["getprop", prop],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return result.stdout.strip() or "Unavailable"
    except (OSError, subprocess.TimeoutExpired):
        return "Unavailable"


def device_info():
    props = {
        "Manufacturer": "ro.product.manufacturer",
        "Model": "ro.product.model",
        "Device codename": "ro.product.device",
        "Android": "ro.build.version.release",
        "Build ID": "ro.build.display.id",
        "Architecture": "ro.product.cpu.abi",
        "Bootloader locked": "ro.boot.flash.locked",
        "Verified Boot": "ro.boot.verifiedbootstate",
    }

    table = Table(title="Custom ROM — Device Information")
    table.add_column("Property", style="cyan")
    table.add_column("Value")

    for label, prop in props.items():
        table.add_row(label, getprop(prop))

    console.print(table)


def inspect_rom():
    raw = console.input("ROM ZIP path: ").strip()
    path = Path(raw).expanduser()

    if not path.is_file():
        console.print("[red]Arquivo não encontrado.[/]")
        return

    if not zipfile.is_zipfile(path):
        console.print("[red]Arquivo ZIP inválido ou não reconhecido.[/]")
        return

    try:
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()

        table = Table(title="ROM ZIP Inspection")
        table.add_column("Check")
        table.add_column("Result")

        checks = {
            "META-INF": any("META-INF/" in n for n in names),
            "Android metadata": any("metadata" in n.lower() for n in names),
            "Updater script": any("updater-script" in n.lower() for n in names),
            "Payload": any("payload.bin" in n.lower() for n in names),
        }

        for label, found in checks.items():
            table.add_row(label, "Found" if found else "Not found")

        console.print(table)
        console.print(f"\nEntries: {len(names)}")
        console.print("[yellow]Inspeção apenas. Compatibilidade não confirmada.[/]")

    except (OSError, zipfile.BadZipFile) as exc:
        console.print(f"[red]Erro ao ler ZIP: {exc}[/]")


def main():
    while True:
        console.print("\n[bold cyan]▌ Custom ROM — Secret Module[/]")
        console.print("  1  Device information")
        console.print("  2  Inspect ROM ZIP")
        console.print("  q  Back")

        choice = console.input("\n[bold cyan]Custom ROM › [/]").strip().lower()

        if choice == "1":
            device_info()
        elif choice == "2":
            inspect_rom()
        elif choice in ("q", "quit", "exit"):
            return
        else:
            console.print("[red]Opção inválida.[/]")


if __name__ == "__main__":
    main()
