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
    "Hardware": "ro.hardware",
    "Bootloader": "ro.bootloader",
    "Verified Boot": "ro.boot.verifiedbootstate",
    "Bootloader Locked": "ro.boot.flash.locked",
    "First API Level": "ro.product.first_api_level",
}


def adb_command(args):
    try:
        return subprocess.run(
            ["adb"] + args,
            capture_output=True,
            text=True,
            timeout=15
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def main():
    console.print("\n[bold color(208)]▌ Samsung Device Information[/]\n")

    state = adb_command(["get-state"])

    if state is None or state.returncode != 0:
        console.print("[bold red]✗ No authorized ADB device detected.[/]")
        console.print("\nConnect the device and authorize USB debugging.")
        return

    table = Table(title="Samsung Device Diagnostics")
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value", style="white")

    for name, prop in PROPERTIES.items():
        result = adb_command(["shell", "getprop", prop])
        value = result.stdout.strip() if result and result.returncode == 0 else ""
        table.add_row(name, value or "Unavailable")

    console.print(table)
    console.print("\n[dim]Read-only diagnostics.[/]")


if __name__ == "__main__":
    main()
