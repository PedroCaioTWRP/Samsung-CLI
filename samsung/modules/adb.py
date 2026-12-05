import subprocess

from rich.console import Console
from rich.table import Table

console = Console()


def adb(args):
    try:
        result = subprocess.run(
            ["adb", *args], capture_output=True, text=True, timeout=20, check=False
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
        table.add_row(key, str(value) if value not in (None, "") else "Unavailable")
    console.print(table)


def device_info():
    properties = {
        "Manufacturer": "ro.product.manufacturer",
        "Model": "ro.product.model",
        "Android": "ro.build.version.release",
        "Build": "ro.build.display.id",
        "Security Patch": "ro.build.version.security_patch",
        "Device": "ro.product.device",
    }
    data = {name: adb(["shell", "getprop", prop]) for name, prop in properties.items()}
    show_table("Samsung Device Information", data)


def battery_info():
    output = adb(["shell", "dumpsys", "battery"])
    if output is None:
        console.print("[red]Unable to read battery information.[/]")
        return

    labels = {"level", "status", "health", "temperature", "voltage"}
    data = {}
    for line in output.splitlines():
        if ":" not in line:
            continue
        key, value = line.strip().split(":", 1)
        if key in labels:
            data[key.title()] = value.strip()

    if "Temperature" in data:
        try:
            data["Temperature"] = f"{int(data['Temperature']) / 10:.1f} °C"
        except ValueError:
            pass
    if "Voltage" in data:
        data["Voltage"] = f"{data['Voltage']} mV"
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
    apps = sorted(line.replace("package:", "", 1) for line in output.splitlines())
    console.print("\n[bold color(208)]▌ Installed User Applications[/]")
    console.print(f"Total: {len(apps)}")
    for package in apps:
        console.print(f"  • {package}")


def main():
    while True:
        console.print("\n[bold color(208)]▌ Samsung Device Assistant[/]\n")
        console.print("  1  Read Device Information")
        console.print("  2  Battery Information")
        console.print("  3  Storage Information")
        console.print("  4  List Installed Applications")
        console.print("  q  Back to Operations\n")
        try:
            choice = console.input("[bold color(208)]Choice › [/]").strip().lower()
        except (KeyboardInterrupt, EOFError):
            return

        if choice in ("q", "quit", "exit"):
            return
        if choice not in {"1", "2", "3", "4"}:
            console.print("[red]Invalid choice.[/]")
            continue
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

        try:
            console.input("\n[dim]Press Enter to continue...[/]")
        except (KeyboardInterrupt, EOFError):
            return


if __name__ == "__main__":
    main()
