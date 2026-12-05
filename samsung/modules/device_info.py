import shutil
import subprocess

from rich.console import Console
from rich.table import Table

console = Console()

PROPERTIES = {
    "Manufacturer": "ro.product.manufacturer",
    "Brand": "ro.product.brand",
    "Model": "ro.product.model",
    "Device": "ro.product.device",
    "Android": "ro.build.version.release",
    "Build": "ro.build.display.id",
    "Security patch": "ro.build.version.security_patch",
    "Bootloader": "ro.bootloader",
}

def adb_command(*args):
    try:
        result = subprocess.run(
            ["adb", *args],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        return result.stdout.strip(), result.stderr.strip()
    except (OSError, subprocess.TimeoutExpired):
        return "", "ADB command failed or timed out."

def main():
    console.print("\n[bold cyan]▌ Samsung Device Detector[/]\n")

    if not shutil.which("adb"):
        console.print("[bold red]ADB não encontrado.[/]")
        console.print("Instale com: pkg install android-tools")
        return

    output, error = adb_command("devices", "-l")

    if error and not output:
        console.print(f"[red]{error}[/]")
        return

    devices = []
    for line in output.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 2:
            devices.append((parts[0], parts[1]))

    if not devices:
        console.print("[yellow]Nenhum dispositivo ADB detectado.[/]")
        console.print("Ative a depuração USB e conecte o aparelho.")
        return

    for serial, state in devices:
        console.print(f"\n[bold cyan]Dispositivo: {serial}[/]")

        if state != "device":
            console.print(f"[yellow]Estado: {state}[/]")
            continue

        table = Table(title="Device Information")
        table.add_column("Property", style="cyan")
        table.add_column("Value")

        for label, prop in PROPERTIES.items():
            value, _ = adb_command(
                "-s", serial, "shell", "getprop", prop
            )
            table.add_row(label, value or "Unavailable")

        console.print(table)

    console.print("\n[dim]Diagnóstico somente de leitura.[/]")

if __name__ == "__main__":
    main()
