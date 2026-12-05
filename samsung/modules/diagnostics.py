import tarfile
import zipfile
from pathlib import PurePosixPath

from rich.console import Console
from rich.table import Table

console = Console()


def inspect_archive(path):
    try:
        if zipfile.is_zipfile(path):
            with zipfile.ZipFile(path) as archive:
                return [
                    (item.filename, item.file_size, item.compress_size)
                    for item in archive.infolist()
                ]
        if tarfile.is_tarfile(path):
            with tarfile.open(path, "r:*") as archive:
                return [(item.name, item.size, item.size) for item in archive.getmembers()]
    except (OSError, tarfile.TarError, zipfile.BadZipFile):
        return None
    return None


def is_unsafe_path(name):
    path = PurePosixPath(name.replace("\\", "/"))
    return path.is_absolute() or ".." in path.parts


def main():
    console.print("\n[bold color(208)]▌ Firmware Content Extractor[/]\n")
    console.print(
        "[dim]Safe archive inventory. Files are listed, not extracted or executed.[/]\n"
    )
    try:
        path = console.input("Firmware archive path: ").strip()
    except (KeyboardInterrupt, EOFError):
        return

    entries = inspect_archive(path)
    if entries is None:
        console.print("[bold red]✗ Unsupported, unreadable, or invalid archive.[/]")
        return

    table = Table(title="Firmware Archive Inventory")
    table.add_column("Entry")
    table.add_column("Size", justify="right")
    table.add_column("Compressed", justify="right")
    table.add_column("Path Check")

    unsafe_count = 0
    total_size = 0
    for name, size, compressed in entries:
        unsafe = is_unsafe_path(name)
        unsafe_count += int(unsafe)
        total_size += size
        table.add_row(
            name,
            f"{size:,} B",
            f"{compressed:,} B",
            "[red]Review[/]" if unsafe else "[green]OK[/]",
        )

    console.print(table)
    console.print(f"\nEntries: {len(entries)}")
    console.print(f"Uncompressed total: {total_size:,} bytes")
    console.print(f"Paths needing review: {unsafe_count}")
    console.print(
        "\n[dim]No archive member was written to disk. This avoids accidental "
        "overwrites and path traversal during extraction.[/]"
    )


if __name__ == "__main__":
    main()
