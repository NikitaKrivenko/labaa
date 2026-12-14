from colorama import Fore, Style, init


def colorama_print(text):
    """colorama: кольоровий вивід тексту в консоль."""
    init()
    print(Fore.GREEN + text + Style.RESET_ALL)
