from rich.console import Console
from rich.panel import Panel

console = Console()

OPTIONS = {
    "1": (
        "Samsung Account Information",
        "https://account.samsung.com/"
    ),
    "2": (
        "Find ID / Recover Account",
        "https://account.samsung.com/"
    ),
    "3": (
        "Samsung Account Security",
        "https://account.samsung.com/"
    ),
    "4": (
        "Samsung Support",
        "https://www.samsung.com/br/support/"
    ),
}


def main():
    while True:
        console.print(
            "\n[bold color(208)]▌ Samsung Account Information[/]\n"
        )

        console.print("  1  Samsung Account Information")
        console.print("  2  Find ID / Recover Account")
        console.print("  3  Samsung Account Security")
        console.print("  4  Samsung Support")
        console.print("  q  Back to Operations\n")

        choice = console.input(
            "[bold color(208)]Choice › [/]"
        ).strip().lower()

        if choice in ("q", "quit", "exit"):
            return

        if choice not in OPTIONS:
            console.print("[bold red]✗ Invalid choice.[/]")
            continue

        title, url = OPTIONS[choice]

        console.print(
            Panel(
                f"[bold]{title}[/]\n\n{url}\n\n"
                "Open this official Samsung page in your browser.",
                title="Samsung Account",
                border_style="color(208)"
            )
        )

        console.print(
            "\n[dim]No passwords or account credentials are collected.[/]"
        )

        console.input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
