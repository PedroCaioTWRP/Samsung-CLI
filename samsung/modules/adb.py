import subprocess
from rich.console import Console
from rich.table import Table

console = Console()


def adb(args):
    try:
        result = subprocess.run(
            ["adb"] + args,
            capture_output=True,
            text=True,
            timeout=20
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def connected():
    return adb(["get-state"]) == "device"


def show_table(title, data):
    table = Table(title=title)
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value")

    for key, value in data.items():
        table.add_row(key, value or "Unavailable")

    console.print(table)


def device_info():
    props = {
        "Manufacturer": "ro.product.manufacturer",
        "Model": "ro.product.model",
        "Android": "ro.build.version.release",
        "Build": "ro.build.display.id",
        "Security Patch": "ro.build.version.security_patch",
        "Device": "ro.product.device"
    }

    data = {
        name: adb(["shell", "getprop", prop])
        for name, prop in props.items()
    }
    show_table("Samsung Device Information", data)


def battery_info():
    output = adb(["shell", "dumpsys", "battery"])

    if not output:
        console.print("[red]Unable to read battery information.[/]")
        return

    data = {}

    for line in output.splitlines():
        if ":" in line:
            key, value = line.strip().split(":", 1)
            if key in ("level", "status", "health", "temperature", "voltage"):
                data[key.title()] = value.strip()

    if "Temperature" in data:
        try:
            data["Temperature"] = f"{int(data['Temperature']) / 10:.1f} °C"
        except ValueError:
            pass

    show_table("Battery Information", data)


def storage_info():
    output = adb(["shell", "df", "-h", "/data"])

    if output:
        console.print("\n[bold color(208)]▌ Storage Information[/]")
        console.print(output)
    else:
        console.print("[red]Unable to read storage information.[/]")


def installed_apps():
    output = adb(["shell", "pm", "list", "packages", "-3"])

    if output is None:
        console.print("[red]Unable to list applications.[/]")
        return

    apps = [line.replace("package:", "") for line in output.splitlines()]

    console.print(f"\n[bold color(208)]▌ Installed User Applications[/]")
    console.print(f"Total: {len(apps)}")

    for app in apps:
        console.print(f"  • {app}")


def main():
    while True:
        console.print("\n[bold color(208)]▌ Samsung Device Assistant[/]\n")
        console.print("  1  Read Device Information")
        console.print("  2  Battery Information")
        console.print("  3  Storage Information")
        console.print("  4  List Installed Applications")
        console.print("  q  Back to Operations\n")

        choice = console.input("[bold color(208)]Choice › [/]").strip().lower()

        if choice in ("q", "quit", "exit"):
            return

        if not connected():
            console.print("[bold red]✗ No authorized ADB device detected.[/]")
            console.print("Connect the device and authorize USB debugging.")
        elif choice == "1":
            device_info()
        elif choice == "2":
            battery_info()
        elif choice == "3":
            storage_info()
        elif choice == "4":
            installed_apps()
        else:
            console.print("[red]Invalid choice.[/]")

        console.input("\n[dim]Press Enter to continue...[/]")


if __name__ == "__main__":
    main()
