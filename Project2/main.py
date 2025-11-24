#!/usr/bin/env python3

from password_checker import check_password_interactive
from port_scanner import interactive_port_scan
from hash_generator import interactive_hash_file
from osint_checker import interactive_email_check


def menu():
    choices = {
        "1": ("Password Strength Checker", check_password_interactive),
        "2": ("Simple Port Scanner", interactive_port_scan),
        "3": ("File Hash Generator", interactive_hash_file),
        "4": ("Email/Username Validator (basic)", interactive_email_check),
        "0": ("Exit", None)
    }

    while True:
        print("\nCybersecurity Mini Toolbox")
        print("-" * 30)

        for k, (desc, _) in choices.items():
            print(f"{k}. {desc}")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        action = choices.get(choice)
        if not action:
            print("Invalid choice. Try again.")
            continue

        _, func = action
        if func:
            try:
                func()
            except Exception as e:
                print(f"An error occurred: {e}")


if __name__ == "__main__":
    menu()
