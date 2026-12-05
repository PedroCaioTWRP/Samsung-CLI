import subprocess
from rich.console import Console
from rich.table import Table

console = Console()


def adb_property(prop):
    try:
        result = subprocess.run(
            ["adb", "shell", "getprop", prop],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip() or "Unavailable"
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return "Unavailable"


def get_device_info():
    properties = {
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

    return {
        name: adb_property(prop)
        for name, prop in properties.items()
    }


def main():
    console.print()
    console.print("[bold color(208)]▌ Samsung Device Information[/]\n")

    state = subprocess.run(
        ["adb", "get-state"],
        capture_output=True,
        text=True
    )

    if state.returncode != 0:
        console.print("[bold red]✗ No authorized ADB device detected.[/]")
        console.print("\nConnect the phone and authorize USB debugging.")
        return

    info = get_device_info()

    table = Table(title="Samsung Device Diagnostics")
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value", style="white")

    for name, value in info.items():
        table.add_row(name, value)

    console.print(table)
    console.print("\n[dim]Read-only diagnostics. No device modifications.[/]")


if __name__ == "__main__":
    main()
