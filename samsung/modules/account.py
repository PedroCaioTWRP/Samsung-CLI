from rich.console import Console
from rich.panel import Panel

console = Console()
SUPPORT_URL = "https://www.samsung.com/br/support/"
ACCOUNT_URL = "https://account.samsung.com/"


def main():
    console.print("\n[bold color(208)]▌ Samsung Unlock Permission[/]\n")
    console.print(
        Panel(
            "Samsung does not provide a universal public consumer API equivalent "
            "to Xiaomi's account-based bootloader authorization flow.\n\n"
            "This option explains availability only. It does not submit an unlock "
            "request, change account permissions, or collect Samsung credentials.",
            title="Availability information",
            border_style="color(208)",
        )
    )
    console.print("\n[bold]Official pages[/]")
    console.print(f"Samsung Account: {ACCOUNT_URL}")
    console.print(f"Samsung Support: {SUPPORT_URL}")
    console.print("\n[dim]For device-specific policy, use Samsung Support for your region.[/]")


if __name__ == "__main__":
    main()
