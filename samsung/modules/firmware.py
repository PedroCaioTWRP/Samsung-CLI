import re
import tarfile
import zipfile
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()


def identify_firmware(filename):
    name = Path(filename).name.upper()
    result = {}
    for label in ("BL", "AP", "CP", "CSC", "HOME_CSC"):
        match = re.search(rf"(?:^|_){label}_[^_]+", name)
        if match:
            result[label] = match.group(0).lstrip("_")
    model = re.search(r"SM-[A-Z0-9]+", name)
    result["Model"] = model.group(0) if model else "Not identified"
    return result


def archive_entries(path):
    try:
        if zipfile.is_zipfile(path):
            with zipfile.ZipFile(path) as archive:
                return [(item.filename, item.file_size) for item in archive.infolist()]
        if tarfile.is_tarfile(path):
            with tarfile.open(path, "r:*") as archive:
                return [(item.name, item.size) for item in archive.getmembers()]
    except (OSError, tarfile.TarError, zipfile.BadZipFile):
        return None
    return None


def inspect_file(path):
    file_path = Path(path).expanduser()
    if not file_path.is_file():
        console.print("[bold red]✗ File not found.[/]")
        return

    table = Table(title="Samsung Firmware Package")
    table.add_column("Property", style="bold color(208)")
    table.add_column("Value")
    table.add_row("Filename", file_path.name)
    table.add_row("Size", f"{file_path.stat().st_size / (1024 ** 2):.2f} MB")
    for key, value in identify_firmware(file_path.name).items():
        table.add_row(key, value)
    console.print(table)

    entries = archive_entries(file_path)
    if entries is None:
        console.print("\n[yellow]Archive format not recognized or contents unavailable.[/]")
        return

    console.print(f"\n[bold color(208)]Archive entries: {len(entries)}[/]")
    for name, size in entries[:25]:
        console.print(f"  • {name}  [dim]({size:,} bytes)[/]")
    if len(entries) > 25:
        console.print(f"  ... and {len(entries) - 25} more entries")
    console.print(
        "\n[dim]Inspection only: this tool does not flash, unpack, or modify firmware.[/]"
    )


def main():
    console.print("\n[bold color(208)]▌ Samsung Firmware Inspector[/]\n")
    while True:
        console.print("  1  Inspect firmware package")
        console.print("  2  Identify firmware filename")
        console.print("  q  Back to Operations\n")
        try:
            choice = console.input("[bold color(208)]Choice › [/]").strip().lower()
        except (KeyboardInterrupt, EOFError):
            return

        if choice in ("q", "quit", "exit"):
            return
        if choice == "1":
            inspect_file(console.input("\nFirmware file path: ").strip())
        elif choice == "2":
            filename = console.input("\nFirmware filename: ").strip()
            for key, value in identify_firmware(filename).items():
                console.print(f"[bold]{key}:[/] {value}")
        else:
            console.print("[bold red]✗ Invalid choice.[/]")

        try:
            console.input("\n[dim]Press Enter to continue...[/]")
        except (KeyboardInterrupt, EOFError):
            return


if __name__ == "__main__":
    main()
