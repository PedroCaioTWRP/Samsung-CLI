import subprocess

from rich.console import Console
from rich.table import Table

console = Console()

PROPERTIES = {
    "Manufacturer": "ro.product.manufacturer",
    "Brand": "ro.product.brand",
    "Model": "ro.product.model",
    "Device": "ro.product.device",
    "Android Version": "ro.build.version.release",
    "Build ID": "ro.build.id",
    "Security Patch": "ro.build.version.security_patch",
    "Verified Boot": "ro.boot.verifiedbootstate",
    "Bootloader Locked": "ro.boot.flash.locked",
    "OEM Unlock Supported": "ro.oem_unlock_supported",
}


def adb(args):
    try:
        result = subprocess.run(
            ["adb", *args], capture_output=True, text=True, timeout=15, check=False
        )
        return result if result.returncode == 0 else None
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def main():
    console.print("\n[bold color(208)]▌ Samsung Bootloader Status[/]\n")
    state = adb(["get-state"])
    if state is None or state.stdout.strip() != "device":
        console.print("[bold red]✗ No authorized ADB device detected.[/]")
        console.print("Connect a device, enable USB debugging, and authorize this computer.")
        return

    table = Table(title="Read-only Device Diagnostics")
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value")
    values = {}
    for label, prop in PROPERTIES.items():
        result = adb(["shell", "getprop", prop])
        value = result.stdout.strip() if result else ""
        values[label] = value
        table.add_row(label, value or "Unavailable")
    console.print(table)

    locked = values.get("Bootloader Locked", "")
    if locked == "1":
        console.print("\n[yellow]Bootloader status: locked.[/]")
    elif locked == "0":
        console.print("\n[green]Bootloader status: unlocked.[/]")
    else:
        console.print("\n[dim]Bootloader lock state could not be determined.[/]")

    console.print(
        "\n[dim]Read-only diagnostics only. This module does not unlock the "
        "bootloader or change device settings.[/]"
    )


if __name__ == "__main__":
    main()
