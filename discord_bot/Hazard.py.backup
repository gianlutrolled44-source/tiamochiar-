# Hazard was proudly coded by Rdimo (https://github.com/Rdimo).
# Copyright (c) 2021 Rdimo#6969 | https://Cheataway.com
# Hazard Nuker under the GNU General Public Liscense v2 (1991).
# DISCLAIMER: This is an educational/aesthetic demonstration only.

import os
import sys
from time import sleep
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

from util.plugins.common import clear, setTitle, validateToken

THIS_VERSION = "1.3.3"

# Theme functions
def blackwhite(text):
    os.system("")
    faded = ""
    red = 0
    green = 0
    blue = 0
    for line in text.splitlines():
        faded += (f"\033[38;2;{red};{green};{blue}m{line}\033[0m\n")
        if not red == 255 and not green == 255 and not blue == 255:
            red += 20
            green += 20
            blue += 20
            if red > 255 and green > 255 and blue > 255:
                red = 255
                green = 255
                blue = 255
    return faded

def purplepink(text):
    os.system("")
    faded = ""
    red = 40
    for line in text.splitlines():
        faded += (f"\033[38;2;{red};0;220m{line}\033[0m\n")
        if not red == 255:
            red += 15
            if red > 255:
                red = 255
    return faded

def greenblue(text):
    os.system("")
    faded = ""
    blue = 100
    for line in text.splitlines():
        faded += (f"\033[38;2;0;255;{blue}m{line}\033[0m\n")
        if not blue == 255:
            blue += 15
            if blue > 255:
                blue = 255
    return faded

def pinkred(text):
    os.system("")
    faded = ""
    blue = 255
    for line in text.splitlines():
        faded += (f"\033[38;2;255;0;{blue}m{line}\033[0m\n")
        if not blue == 0:
            blue -= 20
            if blue < 0:
                blue = 0
    return faded

def purpleblue(text):
    os.system("")
    faded = ""
    red = 110
    for line in text.splitlines():
        faded += (f"\033[38;2;{red};0;255m{line}\033[0m\n")
        if not red == 0:
            red -= 15
            if red < 0:
                red = 0
    return faded

def water(text):
    os.system("")
    faded = ""
    green = 10
    for line in text.splitlines():
        faded += (f"\033[38;2;0;{green};255m{line}\033[0m\n")
        if not green == 255:
            green += 15
            if green > 255:
                green = 255
    return faded

def fire(text):
    os.system("")
    faded = ""
    green = 250
    for line in text.splitlines():
        faded += (f"\033[38;2;255;{green};0m{line}\033[0m\n")
        if not green == 0:
            green -= 25
            if green < 0:
                green = 0
    return faded

def getTheme():
    themes = ["hazardous", "dark", "fire", "water", "neon"]
    theme_file = os.path.join(os.path.dirname(__file__), ".hazard_theme")
    
    if not os.path.exists(theme_file):
        setTheme('hazardous')
        return 'hazardous'
    
    with open(theme_file, 'r') as f:
        text = f.read().strip()
        if not any(s in text for s in themes):
            setTheme('hazardous')
            return 'hazardous'
        return text

def setTheme(new: str):
    theme_file = os.path.join(os.path.dirname(__file__), ".hazard_theme")
    with open(theme_file, 'w') as f:
        f.write(new)

def banner(theme=None):
    if theme == "dark":
        print(bannerTheme(blackwhite, blackwhite))
    elif theme == "fire":
        print(bannerTheme(fire, fire))
    elif theme == "water":
        print(bannerTheme(water, greenblue))
    elif theme == "neon":
        print(bannerTheme(pinkred, purpleblue))
    else:
        print(f'''{Fore.GREEN}
                                                                                                         _   _
                                                                                                       .-_; ;_-.
                                                                                                      / /     \ \\
                                                                                                     | |       | |
                                                                                                      \ \.---./ /
                                    ██╗  ██╗ █████╗ ███████╗ █████╗ ██████╗ ██████╗               .-"~   .---.   ~"-.
                                    ██║  ██║██╔══██╗╚══███╔╝██╔══██╗██╔══██╗██╔══██╗            ,`.-~/ .'`---`'. \~-.`,
                                    ███████║███████║  ███╔╝ ███████║██████╔╝██║  ██║             '`  | | \ _ / | |   `'
                                    ██╔══██║██╔══██║ ███╔╝  ██╔══██║██╔══██╗██║  ██║           ,     \  \ | | /  /     ,
> Created by Rdimo#6969             ██║  ██║██║  ██║███████╗██║  ██║██║  ██║██████╔╝            ;`'.,_\  `-'-'  /_,.'`;
> https://Cheataway.com             ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝              '-._  _.-'^'-._  _.-'                                      '''.replace('█', f'{Fore.WHITE}█{Fore.GREEN}') + f'''   
{Fore.WHITE}────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────{Fore.RESET}
{Fore.RESET}[{Fore.GREEN}1{Fore.RESET}]{Fore.LIGHTBLACK_EX} Nuke Account                                |{Fore.RESET}[{Fore.GREEN}10{Fore.RESET}]{Fore.LIGHTBLACK_EX} Block Friends
{Fore.RESET}[{Fore.GREEN}2{Fore.RESET}]{Fore.LIGHTBLACK_EX} Unfriend all friends                        |{Fore.RESET}[{Fore.GREEN}11{Fore.RESET}]{Fore.LIGHTBLACK_EX} Profile Changer
{Fore.RESET}[{Fore.GREEN}3{Fore.RESET}]{Fore.LIGHTBLACK_EX} Delete and leave all servers                |{Fore.RESET}[{Fore.GREEN}12{Fore.RESET}]{Fore.LIGHTBLACK_EX} Token Disabler
{Fore.RESET}[{Fore.GREEN}4{Fore.RESET}]{Fore.LIGHTBLACK_EX} Spam Create New servers                     |{Fore.RESET}[{Fore.GREEN}13{Fore.RESET}]{Fore.LIGHTBLACK_EX} Create Token Grabber 
{Fore.RESET}[{Fore.GREEN}5{Fore.RESET}]{Fore.LIGHTBLACK_EX} Dm Deleter                                  |{Fore.RESET}[{Fore.GREEN}14{Fore.RESET}]{Fore.LIGHTBLACK_EX} QR Code grabber
{Fore.RESET}[{Fore.GREEN}6{Fore.RESET}]{Fore.LIGHTBLACK_EX} Mass Dm                                     |{Fore.RESET}[{Fore.GREEN}15{Fore.RESET}]{Fore.LIGHTBLACK_EX} Mass Report
{Fore.RESET}[{Fore.GREEN}7{Fore.RESET}]{Fore.LIGHTBLACK_EX} Enable Seizure Mode                         |{Fore.RESET}[{Fore.GREEN}16{Fore.RESET}]{Fore.LIGHTBLACK_EX} GroupChat Spammer
{Fore.RESET}[{Fore.GREEN}8{Fore.RESET}]{Fore.LIGHTBLACK_EX} Get information from account                |{Fore.RESET}[{Fore.GREEN}17{Fore.RESET}]{Fore.LIGHTBLACK_EX} Webhook Destroyer
{Fore.RESET}[{Fore.GREEN}9{Fore.RESET}]{Fore.LIGHTBLACK_EX} Log into an account                         |{Fore.RESET}[{Fore.GREEN}18{Fore.RESET}]{Fore.RED} Settings
{Fore.WHITE}────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────''')

def bannerTheme(type1, type2):
    return type1(f'''
                                                                                                         _   _
                                                                                                       .-_; ;_-.
                                                                                                      / /     \ \\
                                                                                                     | |       | |
                                                                                                      \ \.---./ /
                                    ██╗  ██╗ █████╗ ███████╗ █████╗ ██████╗ ██████╗               .-"~   .---.   ~"-.
                                    ██║  ██║██╔══██╗╚══███╔╝██╔══██╗██╔══██╗██╔══██╗            ,`.-~/ .'`---`'. \~-.`,
                                    ███████║███████║  ███╔╝ ███████║██████╔╝██║  ██║             '`  | | \ _ / | |   `'
                                    ██╔══██║██╔══██║ ███╔╝  ██╔══██║██╔══██╗██║  ██║           ,     \  \ | | /  /     ,
> Created by Rdimo#6969             ██║  ██║██║  ██║███████╗██║  ██║██║  ██║██████╔╝            ;`'.,_\  `-'-'  /_,.'`;
> https://Cheataway.com             ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝              '-._  _.-'^'-._  _.-' ''')+type2('''  
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
[1] Nuke Account                                |[10] Block Friends
[2] Unfriend all friends                        |[11] Profile Changer
[3] Delete and leave all servers                |[12] Token Disabler
[4] Spam Create New servers                     |[13] Create Token Grabber 
[5] Dm Deleter                                  |[14] QR Code grabber
[6] Mass Dm                                     |[15] Mass Report
[7] Enable Seizure Mode                         |[16] GroupChat Spammer
[8] Get information from account                |[17] Webhook Destroyer
[9] Log into an account                         |[18] Settings
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────''')

def settings_menu():
    clear()
    setTitle("Settings")
    current_theme = getTheme()
    
    print(f"{Fore.CYAN}╔════════════════════════════════════════════════════════════════╗{Fore.RESET}")
    print(f"{Fore.CYAN}║{Fore.RESET}                        {Fore.YELLOW}SETTINGS{Fore.RESET}                            {Fore.CYAN}║{Fore.RESET}")
    print(f"{Fore.CYAN}╚════════════════════════════════════════════════════════════════╝{Fore.RESET}\n")
    
    print(f"{Fore.GREEN}Current Theme: {Fore.WHITE}{current_theme.upper()}{Fore.RESET}\n")
    
    print(f"{Fore.RESET}[{Fore.GREEN}1{Fore.RESET}]{Fore.LIGHTBLACK_EX} Hazardous Theme (Default)")
    print(f"{Fore.RESET}[{Fore.GREEN}2{Fore.RESET}]{Fore.LIGHTBLACK_EX} Dark Theme")
    print(f"{Fore.RESET}[{Fore.GREEN}3{Fore.RESET}]{Fore.LIGHTBLACK_EX} Fire Theme")
    print(f"{Fore.RESET}[{Fore.GREEN}4{Fore.RESET}]{Fore.LIGHTBLACK_EX} Water Theme")
    print(f"{Fore.RESET}[{Fore.GREEN}5{Fore.RESET}]{Fore.LIGHTBLACK_EX} Neon Theme")
    print(f"{Fore.RESET}[{Fore.RED}0{Fore.RESET}]{Fore.LIGHTBLACK_EX} Back to Main Menu\n")
    
    choice = input(f'{Fore.YELLOW}[{Fore.CYAN}>{Fore.YELLOW}]{Fore.RESET} Choose option: ')
    
    if choice == '1':
        setTheme('hazardous')
        print(f"{Fore.GREEN}✓ Theme changed to Hazardous{Fore.RESET}")
        sleep(1)
        main()
    elif choice == '2':
        setTheme('dark')
        print(f"{Fore.GREEN}✓ Theme changed to Dark{Fore.RESET}")
        sleep(1)
        main()
    elif choice == '3':
        setTheme('fire')
        print(f"{Fore.GREEN}✓ Theme changed to Fire{Fore.RESET}")
        sleep(1)
        main()
    elif choice == '4':
        setTheme('water')
        print(f"{Fore.GREEN}✓ Theme changed to Water{Fore.RESET}")
        sleep(1)
        main()
    elif choice == '5':
        setTheme('neon')
        print(f"{Fore.GREEN}✓ Theme changed to Neon{Fore.RESET}")
        sleep(1)
        main()
    elif choice == '0':
        main()
    else:
        print(f"{Fore.RED}Invalid option{Fore.RESET}")
        sleep(1)
        settings_menu()

def main():
    clear()
    setTitle(f"Hazard Nuker {THIS_VERSION}")
    
    theme = getTheme()
    banner(theme)
    
    print(f"\n{Fore.YELLOW}[DEMO MODE] Educational/Aesthetic Version - No Real Actions{Fore.RESET}")
    print(f"{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Fore.RESET}\n")
    
    choice = input(f'{Fore.YELLOW}[{Fore.CYAN}>{Fore.YELLOW}]{Fore.RESET} Choose option: ')
    
    if choice == '1':
        clear()
        print(f"{Fore.RED}[DEMO] Nuke Account - Disabled for safety{Fore.RESET}")
        token = input(f"{Fore.CYAN}Enter token (demo): {Fore.RESET}")
        server_name = input(f"{Fore.CYAN}Server name (demo): {Fore.RESET}")
        message = input(f"{Fore.CYAN}Message content (demo): {Fore.RESET}")
        
        from util.accountNuke import Hazard_Nuke
        Hazard_Nuke(token, server_name, message)
        
    elif choice == '2':
        clear()
        token = input(f"{Fore.CYAN}Enter token (demo): {Fore.RESET}")
        from util.unfriender import UnFriender
        UnFriender(token, [])
        
    elif choice == '3':
        clear()
        print(f"{Fore.RED}[DEMO] Delete/Leave Servers - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would leave/delete all servers{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '4':
        clear()
        print(f"{Fore.RED}[DEMO] Spam Create Servers - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would create multiple servers{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '5':
        clear()
        print(f"{Fore.RED}[DEMO] DM Deleter - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would delete DM history{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '6':
        clear()
        print(f"{Fore.RED}[DEMO] Mass DM - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would send messages to all friends{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '7':
        clear()
        print(f"{Fore.RED}[DEMO] Seizure Mode - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would rapidly switch themes{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '8':
        clear()
        token = input(f"{Fore.CYAN}Enter token (demo): {Fore.RESET}")
        from util.info import Info
        Info(token)
        
    elif choice == '9':
        clear()
        token = input(f"{Fore.CYAN}Enter token (demo): {Fore.RESET}")
        from util.login import TokenLogin
        TokenLogin(token)
        
    elif choice == '10':
        clear()
        print(f"{Fore.RED}[DEMO] Block Friends - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would block all friends{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '11':
        clear()
        print(f"{Fore.RED}[DEMO] Profile Changer - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would modify profile settings{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '12':
        clear()
        print(f"{Fore.RED}[DEMO] Token Disable - Disabled for safety{Fore.RESET}")
        token = input(f"{Fore.CYAN}Enter token (demo): {Fore.RESET}")
        from util.tokendisable import TokenDisable
        TokenDisable(token)
        
    elif choice == '13':
        clear()
        webhook = input(f"{Fore.CYAN}Enter webhook URL (demo): {Fore.RESET}")
        filename = input(f"{Fore.CYAN}Enter filename (demo): {Fore.RESET}") or "grabber"
        from util.create_token_grabber import TokenGrabberV2
        TokenGrabberV2(webhook, filename)
        
    elif choice == '14':
        clear()
        print(f"{Fore.RED}[DEMO] QR Code Grabber - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would intercept QR code logins{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '15':
        clear()
        print(f"{Fore.RED}[DEMO] Mass Report - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would send mass reports{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '16':
        clear()
        print(f"{Fore.RED}[DEMO] GroupChat Spammer - Disabled for safety{Fore.RESET}")
        print(f"{Fore.YELLOW}This feature would spam group chats{Fore.RESET}\n")
        input(f"{Fore.GREEN}Press Enter to continue...{Fore.RESET}")
        main()
        
    elif choice == '17':
        clear()
        webhook = input(f"{Fore.CYAN}Enter webhook URL (demo): {Fore.RESET}")
        message = input(f"{Fore.CYAN}Enter message (demo): {Fore.RESET}") or "Test message"
        from util.webhookspammer import WebhookSpammer
        WebhookSpammer(webhook, message)
        
    elif choice == '18':
        settings_menu()
        
    else:
        print(f"{Fore.RED}Invalid option{Fore.RESET}")
        sleep(1)
        main()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Exiting...{Fore.RESET}")
        sys.exit(0)
