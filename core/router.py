from agents import app_launcher, file_cleaner, script_runner, system_status


def route_task(command: str):
    

    if command == "open_chrome":
        app_launcher.open_chrome()
    elif command == "open_vscode":
        app_launcher.open_vscode()
    elif command == "show_cpu":
        system_status.show_cpu()
    elif command == "clear_downloads":
        file_cleaner.clear_downloads()
    elif command == "run_script":
        script_runner.run_script()
    else:
        print("❌ Unknown command:", command)

    