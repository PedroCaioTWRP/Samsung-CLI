import subprocess
from rich.console import Console
from rich.table import Table

console = Console()


def adb(args, timeout=20):
    try:
        result = subprocess.run(
            ["adb"] + args,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        if result.returncode != 0:
            return None
        return result.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def connected():
    return adb(["get-state"]) == "device"


def show_table(title, data):
    table = Table(title=title)
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value")

    for key, value in data.items():
        table.add_row(key, str(value or "Unavailable"))

    console.print(table)


def device_info():
    props = {
        "Manufacturer": "ro.product.manufacturer",
        "Model": "ro.product.model",
        "Android": "ro.build.version.release",
        "Build": "ro.build.display.id",
        "Security Patch": "ro.build.version.security_patch",
        "Device": "ro.product.device",
        "Bootloader": "ro.bootloader",
        "Verified Boot": "ro.boot.verifiedbootstate",
        "Bootloader Locked": "ro.boot.flash.locked",
    }

    data = {
        name: adb(["shell", "getprop", prop])
        for name, prop in props.items()
    }
    show_table("Samsung Device Information", data)


def battery_info():
    output = adb(["shell", "dumpsys", "battery"])

    if output is None:
        console.print("[red]Unable to read battery.[/]")
        return

    data = {}

    for line in output.splitlines():
        if ":" not in line:
            continue

        key, value = line.strip().split(":", 1)

        if key in ("level", "status", "health", "temperature", "voltage"):
            data[key.title()] = value.strip()

    if "Temperature" in data:
        try:
            data["Temperature"] = (
                f"{int(data['Temperature']) / 10:.1f} °C"
            )
        except ValueError:
            pass

    show_table("Battery Information", data)


def storage_info():
    output = adb(["shell", "df", "-h", "/data"])

    if output:
        console.print(output)
    else:
        console.print("[red]Storage information unavailable.[/]")


def installed_apps():
    output = adb(["shell", "pm", "list", "packages", "-3"])

    if output is None:
        console.print("[red]Unable to list applications.[/]")
        return

    apps = [
        line.replace("package:", "")
        for line in output.splitlines()
    ]

    console.print(f"[bold]Installed user apps: {len(apps)}[/]")

    for app in apps:
        console.print(f"  • {app}")


def reboot_device():
    console.print(
        "[yellow]This will restart the connected Android device.[/]"
    )

    confirm = console.input("Type REBOOT to confirm: ").strip()

    if confirm != "REBOOT":
        console.print("[dim]Cancelled.[/]")
        return

    result = adb(["reboot"])

    if result is None:
        console.print("[green]Reboot command sent.[/]")
    else:
        console.print("[red]Could not send reboot command.[/]")


def main():
    actions = {
        "1": ("Device Information", device_info),
        "2": ("Battery Information", battery_info),
        "3": ("Storage Information", storage_info),
        "4": ("Installed Applications", installed_apps),
        "5": ("Restart Device", reboot_device),
    }

    while True:
        console.print("\n[bold color(208)]▌ Samsung Device Assistant[/]\n")

        for key, (name, _) in actions.items():
            console.print(f"  {key}  {name}")

        console.print("  q  Back to Operations\n")

        choice = console.input(
            "[bold color(208)]Choice › [/]"
        ).strip().lower()

        if choice in ("q", "quit", "exit"):
            return

        if choice not in actions:
            console.print("[red]Invalid choice.[/]")
            continue

        if not connected():
            console.print(
                "[red]No authorized ADB device detected.[/]"
            )
        else:
            actions[choice][1]()

        console.input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
