import shutil
import subprocess

from rich.console import Console
from rich.table import Table

console = Console()

PROPERTIES = {
    "Model": "ro.product.model",
    "Device": "ro.product.device",
    "Bootloader": "ro.bootloader",
    "Boot state": "ro.boot.bootloader",
    "Verified Boot": "ro.boot.verifiedbootstate",
    "Bootloader locked": "ro.boot.flash.locked",
    "OEM unlock": "ro.oem_unlock_supported",
    "Android": "ro.build.version.release",
    "Security patch": "ro.build.version.security_patch",
}

def run(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=12,
            check=False,
        )
        return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""

def main():
    console.print("\n[bold cyan]▌ Samsung Bootloader Manager[/]\n")

    if not shutil.which("adb"):
        console.print("[red]ADB não instalado. Use: pkg install android-tools[/]")
        return

    devices = run(["adb", "devices", "-l"])

    serials = [
        line.split()[0]
        for line in devices.splitlines()[1:]
        if len(line.split()) >= 2 and line.split()[1] == "device"
    ]

    if not serials:
        console.print("[yellow]Nenhum dispositivo ADB autorizado.[/]")
        console.print("Conecte um aparelho com depuração USB autorizada.")
        return

    for serial in serials:
        table = Table(title=f"Bootloader Status — {serial}")
        table.add_column("Property", style="cyan")
        table.add_column("Value")

        values = {}

        for label, prop in PROPERTIES.items():
            value = run([
                "adb", "-s", serial, "shell", "getprop", prop
            ])
            values[label] = value or "Unavailable"
            table.add_row(label, values[label])

        console.print(table)

        locked = values["Bootloader locked"]
        supported = values["OEM unlock"]

        if locked == "0":
            console.print("[green]O sistema informa bootloader desbloqueado.[/]")
        elif locked == "1":
            console.print("[yellow]O sistema informa bootloader bloqueado.[/]")
        else:
            console.print("[dim]Estado de bloqueio não confirmado.[/]")

        if supported == "1":
            console.print("[green]Propriedade OEM unlock suportada.[/]")
        elif supported == "0":
            console.print("[yellow]Propriedade OEM unlock não suportada.[/]")
        else:
            console.print("[dim]Disponibilidade OEM não confirmada.[/]")

    console.print(
        "\n[dim]Somente leitura. Nenhuma configuração foi alterada.[/]"
    )

if __name__ == "__main__":
    main()
