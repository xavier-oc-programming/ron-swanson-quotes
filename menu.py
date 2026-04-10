import os
import sys
import subprocess
from pathlib import Path
from art import LOGO

base = Path(__file__).parent
options = {
    "1": base / "original" / "main.py",
    "2": base / "advanced" / "main.py",
}

clear = True
while True:
    if clear:
        os.system("cls" if os.name == "nt" else "clear")
    clear = True

    print(LOGO)
    print("Ron Swanson Quotes App")
    print("─" * 40)
    print("1. Original  — course build (single file)")
    print("2. Advanced  — refactored with QuoteApp class")
    print("q. Quit")
    print()

    choice = input("Choose a build: ").strip().lower()

    if choice in options:
        path = options[choice]
        subprocess.run([sys.executable, str(path)], cwd=str(path.parent))
        input("\nPress Enter to return to menu...")
    elif choice == "q":
        break
    else:
        print("Invalid choice. Try again.")
        clear = False
