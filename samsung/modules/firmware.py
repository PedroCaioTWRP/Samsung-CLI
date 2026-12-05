import re
import tarfile
import zipfile
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()


def identify_firmware(filename):
    name = Path(filename).name.upper()

    patterns = {
        "BL": r"BL_[^_]+",
        "AP": r"AP_[^_]+",
        "CP": r"CP_[^_]+",
        "CSC": r"CSC_[^_]+",
        "HOME_CSC": r"HOME_CSC_[^_]+",
    }

    result = {}

    for label, pattern in patterns.items():
        match = re.search(pattern, name)
        if match:
            result[label] = match.group(0)

    model = re.search(r"SM-[A-Z0-9]+", name)
    version = re.search(r"[A-Z]{3}[0-9A-Z]{5,}", name)

    result["Model"] = model.group(0) if model else "Not identified"
    result["Firmware Version"] = (
        version.group(0) if version else "Not identified"
    )

    return result


def inspect_archive(path):
    try:
        if zipfile.is_zipfile(path):
            with zipfile.ZipFile(path) as archive:
                return archive.namelist()

        if tarfile.is_tarfile(path):
            with tarfile.open(path, "r:*") as archive:
                return archive.getnames()

    except (OSError, tarfile.TarError, zipfile.BadZipFile):
        return None

    return None


def show_firmware(path):
    file = Path(path)

    if not file.is_file():
        console.print("[bold red]✗ File not found.[/]")
        return

    info = identify_firmware(file.name)

    table = Table(title="Samsung Firmware Information")
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value")

    table.add_row("Filename", file.name)
    table.add_row("Size", f"{file.stat().st_size / (1024**2):.2f} MB")

    for key, value in info.items():
        table.add_row(key, value)

    console.print(table)

    contents = inspect_archive(file)

    if contents is None:
        console.print(
            "\n[yellow]Archive contents could not be inspected.[/]"
        )
        return

    console.print(f"\n[bold color(208)]▌ Archive Contents[/]")
    console.print(f"Files detected: {len(contents)}")

    for item in contents[:30]:
        console.print(f"  • {item}")

    if len(contents) > 30:
        console.print(f"  ... and {len(contents) - 30} more files")


def main():
    console.print("\n[bold color(208)]▌ Samsung Firmware Information[/]\n")

    while True:
        console.print("  1  Inspect firmware file")
        console.print("  2  Identify firmware filename")
        console.print("  q  Back to Operations\n")

        choice = console.input("[bold color(208)]Choice › [/]").strip().lower()

        if choice in ("q", "quit", "exit"):
            break

        if choice == "1":
            path = console.input("\nFirmware file path: ").strip()
            show_firmware(path)

        elif choice == "2":
            filename = console.input("\nFirmware filename: ").strip()
            info = identify_firmware(filename)

            for key, value in info.items():
                console.print(f"[bold]{key}:[/] {value}")

        else:
            console.print("[bold red]✗ Invalid choice.[/]")

        console.input("\n[dim]Press Enter to continue...[/]\n")


if __name__ == "__main__":
    main()
