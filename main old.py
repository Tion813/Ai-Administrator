from logger import log_activity
from actions import preview_delete_temp, delete_temp_files, preview_high_ram_apps, close_apps
from system_monitor import get_system_status
from decision_engine import analyze_status
from command_parser import parse_command
from rich.console import Console
from diagnosis import diagnose
from health_score import calculate_health
from advisor import create_report
from recommender import get_recommendations
from conversation import (
    set_state,
    get_state,
    clear_state,
    remember,
    recall
)

console = Console()

def main():
    console.print("[bold cyan]AI Admin is running...[/bold cyan]")

    while True:
        user_input = input("\nYou > ").strip()
        command = parse_command(user_input)

        if command == "exit":
            response = "Shutting down AI Admin"
            console.print(f"[bold red]{response}[/bold red]")
            log_activity(user_input, response)
            break

        elif command == "status":
            status = get_system_status()
            status_message = str(status)
            console.print(status_message)

            warnings, suggestions = analyze_status(status)

            for warning in warnings:
                console.print(f"[bold yellow]{warning}[/bold yellow]")

            for suggestion in suggestions:
                console.print(f"[bold green]Suggestion: {suggestion}[/bold green]")

                # ----- Disk cleanup preview -----
                if "disk" in suggestion.lower():
                    files = preview_delete_temp()
                    console.print(f"[bold yellow]Files to be deleted ({len(files)}):[/bold yellow]")
                    for f in files[:20]:
                        console.print(f" - {f}")
                    if len(files) > 20:
                        console.print(f"...and {len(files)-20} more files")

                    decision = input("Do you want me to delete these files? (yes/no) > ").strip().lower()
                    if decision in ["yes", "y"]:
                        deleted_count = delete_temp_files(files)
                        console.print(f"[bold cyan]Deleted {deleted_count} files/folders[/bold cyan]")
                    else:
                        console.print("[bold magenta]Deletion skipped.[/bold magenta]")

                # ----- RAM-heavy apps preview -----
                elif "ram" in suggestion.lower():
                    apps = preview_high_ram_apps()
                    console.print(f"[bold yellow]Apps using high RAM:[/bold yellow]")
                    for name, mem in apps:
                        console.print(f" - {name}: {mem:.2f} MB")

                    decision = input("Do you want me to close these apps? (yes/no) > ").strip().lower()
                    if decision in ["yes", "y"]:
                        closed = close_apps(apps)
                        console.print(f"[bold cyan]Closed apps: {', '.join(closed)}[/bold cyan]")
                    else:
                        console.print("[bold magenta]No apps were closed[/bold magenta]")

                # Other suggestions
                else:
                    decision = input("Do you want me to perform this action? (yes/no) > ").strip().lower()
                    if decision in ["yes", "y"]:
                        console.print("[bold cyan]Action performed![/bold cyan]")
                    else:
                        console.print("[bold magenta]Action skipped.[/bold magenta]")

            # Log everything
            log_activity(user_input, status_message + " | " + " | ".join(warnings + suggestions))

        elif command == "ram":
            status = get_system_status()
            ram_response = f"RAM usage: {status['ram']}%"
            console.print(ram_response)

            if status['ram'] > 80:
                warning = f"High RAM usage detected ({status['ram']}%)"
                console.print(f"[bold yellow]{warning}[/bold yellow]")
                ram_response += " | " + warning

            log_activity(user_input, ram_response)

        elif command == "cpu":
            status = get_system_status()
            cpu_response = f"CPU usage: {status['cpu']}%"
            console.print(cpu_response)

            if status['cpu'] > 85:
                warning = f"CPU usage is very high ({status['cpu']}%)"
                console.print(f"[bold yellow]{warning}[/bold yellow]")
                cpu_response += " | " + warning

            log_activity(user_input, cpu_response)

        elif command == "disk":
            status = get_system_status()
            disk_response = f"Disk usage: {status['disk']}%"
            console.print(disk_response)

            if status['disk'] > 90:
                warning = f"Disk space is almost full ({status['disk']}%)"
                console.print(f"[bold yellow]{warning}[/bold yellow]")
                disk_response += " | " + warning

            log_activity(user_input, disk_response)

        elif command == "battery":
            status = get_system_status()
            if status['battery'] is not None:
                battery_response = f"Battery level: {status['battery']}%"
                console.print(battery_response)

                if status['battery'] < 20:
                    warning = f"Battery is low ({status['battery']}%)"
                    console.print(f"[bold yellow]{warning}[/bold yellow]")
                    battery_response += " | " + warning
            else:
                battery_response = "No battery detected."
                console.print(battery_response)

            log_activity(user_input, battery_response)

        else:
            unknown_response = "I don’t understand that yet."
            console.print(f"[yellow]{unknown_response}[/yellow]")
            log_activity(user_input, unknown_response)

if __name__ == "__main__":
    main()
    input("AI admin running. press ENTER to exit...")
