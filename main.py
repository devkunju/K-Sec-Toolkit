
import os
from colorama import init, Fore, Style

from modules.password_checker import check_password
from modules.ip_lookup import ip_information
from modules.dns_lookup import dns_lookup
from modules.port_scanner import port_scanner
from modules.website_checker import website_checker

init(autoreset=True)

PURPLE = Fore.MAGENTA
CYAN = Fore.CYAN
GREEN = Fore.GREEN
RED = Fore.RED
WHITE = Fore.WHITE
YELLOW = Fore.YELLOW


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(PURPLE + r"""
  _  __        _____
 | |/ /       / ____|
 | ' / ______| (___   ___  ___
 |  < |______|\___ \ / _ \/ __|
 | . \        ____) |  __/ (__
 |_|\_\      |_____/ \___|\___|

    """ + Style.RESET_ALL)

    print(CYAN + "       LEARN. SCAN. SECURE.")
    print(WHITE + "       K-SEC CYBER TOOLKIT")
    print(PURPLE + "       Version 1.0.0")
    print("-" * 45)


def menu():
    print(CYAN + "\n  [1] " + WHITE + "Password Strength Checker")
    print(CYAN + "  [2] " + WHITE + "IP Information")
    print(CYAN + "  [3] " + WHITE + "DNS Lookup")
    print(CYAN + "  [4] " + WHITE + "TCP Port Scanner")
    print(CYAN + "  [5] " + WHITE + "Website Security Checker")

    print("\n" + GREEN + "  [0] " + WHITE + "Exit")
    print(PURPLE + "\n" + "-" * 45)


def main():
    while True:
        clear()
        banner()
        menu()

        choice = input(YELLOW + "\n  K-Sec > " + WHITE).strip()

        if choice == "0":
            print(GREEN + "\n  Thank you for using K-Sec!")
            print(CYAN + "  Stay Secure. Goodbye!")
            break

        tools = {
            "1": check_password,
            "2": ip_information,
            "3": dns_lookup,
            "4": port_scanner,
            "5": website_checker
        }

        if choice in tools:
            clear()
            try:
                tools[choice]()
            except Exception as error:
                print(RED + "\n  An error occurred:", error)

            input(CYAN + "\n  Press ENTER to return to K-Sec...")
        else:
            print(RED + "\n  Invalid option!")
            input("  Press ENTER to continue...")


if __name__ == "__main__":
    main()
