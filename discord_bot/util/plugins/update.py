# Hazard was proudly coded by Rdimo (https://github.com/Rdimo).
# Copyright (c) 2021 Rdimo#6969 | https://Cheataway.com
# Hazard Nuker under the GNU General Public Liscense v2 (1991).

import requests
import os
import shutil
import re
import sys

from zipfile import ZipFile
from time import sleep
from bs4 import BeautifulSoup
from colorama import Fore

from util.plugins.common import *

def search_for_updates():
    clear()
    setTitle("Hazard Nuker Checking For Updates. . .")
    r = requests.get("https://github.com/Rdimo/Hazard-Nuker/releases/latest")
    soup = str(BeautifulSoup(r.text, 'html.parser'))

    s1 = re.search('<title>', soup)
    s2 = re.search('·', soup)

    # Controllo se le ricerche hanno avuto successo
    if s1 is None or s2 is None:
        print(f"{Fore.RED}Update check failed: could not find version info.")
        return  # esce dalla funzione senza generare errori

    result_string = soup[s1.end():s2.start()]

    if THIS_VERSION not in result_string:
        soup = BeautifulSoup(requests.get("https://github.com/Rdimo/Hazard-Nuker/releases").text, 'html.parser')
        update_url = None
        for link in soup.find_all('a'):
            if "releases/download" in str(link):
                update_url = f"https://github.com/{link.get('href')}"
                break  # prende il primo link valido

        if update_url is None:
            print(f"{Fore.RED}Update check failed: no release URL found.")
            return

        new_version = requests.get(update_url)
        setTitle("Hazard Nuker New Update Found!")
        print(f"{Fore.YELLOW}New update available! Current version: {THIS_VERSION}")
        choice = str(input(f'{Fore.GREEN}[{Fore.YELLOW}>>>{Fore.GREEN}] {Fore.RESET}Update? (Y to update): {Fore.RED}'))

        if choice.upper() == 'Y':
            # codice di aggiornamento originale qui...
            pass
        else:
            return
