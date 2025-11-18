# Hazard was proudly coded by Rdimo (https://github.com/Rdimo).
# Enhanced version with dedicated operation screens
# Copyright (c) 2021 Rdimo#6969 | https://Cheataway.com

import os
import sys
import asyncio
import aiohttp
from time import sleep
from colorama import Fore, init
import threading

# Initialize colorama
init(autoreset=True)

from util.plugins.common import clear, setTitle

THIS_VERSION = "1.3.3 Enhanced"

# Import theme functions from original Hazard.py
def getTheme():
    themes = ["hazardous", "dark", "fire", "water", "neon"]
    theme_file = os.path.join(os.path.dirname(__file__), ".hazard_theme")
    
    if not os.path.exists(theme_file):
        return 'hazardous'
    
    with open(theme_file, 'r') as f:
        text = f.read().strip()
        if not any(s in text for s in themes):
            return 'hazardous'
        return text

def banner():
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
> Enhanced by AI               ██║  ██║██║  ██║███████╗██║  ██║██║  ██║██████╔╝            ;`'.,_\  `-'-'  /_,.'`;
> Start/Stop Support           ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝              '-._  _.-'^'-._  _.-'                                      '''.replace('█', f'{Fore.WHITE}█{Fore.GREEN}') + f'''   
{Fore.WHITE}────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────{Fore.RESET}
{Fore.RESET}[{Fore.GREEN}1{Fore.RESET}]{Fore.LIGHTBLACK_EX} Nuke Account                                |{Fore.RESET}[{Fore.GREEN}10{Fore.RESET}]{Fore.LIGHTBLACK_EX} Block Friends
{Fore.RESET}[{Fore.GREEN}2{Fore.RESET}]{Fore.LIGHTBLACK_EX} Unfriend all friends                        |{Fore.RESET}[{Fore.GREEN}11{Fore.RESET}]{Fore.LIGHTBLACK_EX} Profile Changer
{Fore.RESET}[{Fore.GREEN}3{Fore.RESET}]{Fore.LIGHTBLACK_EX} Delete and leave all servers                |{Fore.RESET}[{Fore.GREEN}12{Fore.RESET}]{Fore.LIGHTBLACK_EX} Exit
{Fore.RESET}[{Fore.GREEN}4{Fore.RESET}]{Fore.LIGHTBLACK_EX} Spam Create New servers                     |
{Fore.RESET}[{Fore.GREEN}5{Fore.RESET}]{Fore.LIGHTBLACK_EX} Dm Deleter                                  |
{Fore.RESET}[{Fore.GREEN}6{Fore.RESET}]{Fore.LIGHTBLACK_EX} Mass Dm                                     |
{Fore.WHITE}────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────''')

# Global stop flag
stop_operation = False

def operation_screen(operation_name, warning):
    """Display operation configuration screen"""
    clear()
    setTitle(f"Hazard Nuker - {operation_name}")
    print(f"{Fore.CYAN}╔{'═' * 80}╗{Fore.RESET}")
    print(f"{Fore.CYAN}║{' ' * 28}{Fore.YELLOW}{operation_name}{' ' * (52 - len(operation_name))}{Fore.CYAN}║{Fore.RESET}")
    print(f"{Fore.CYAN}╚{'═' * 80}╝{Fore.RESET}\n")
    print(f"{Fore.RED}⚠️  WARNING: {warning}{Fore.RESET}\n")

async def unfriend_all_async(token):
    """Async unfriend all operation with progress"""
    global stop_operation
    stop_operation = False
    
    try:
        headers = {'Authorization': token}
        async with aiohttp.ClientSession() as session:
            print(f"{Fore.CYAN}[*] Fetching friends list...{Fore.RESET}")
            async with session.get('https://discord.com/api/v9/users/@me/relationships', headers=headers) as resp:
                if resp.status != 200:
                    print(f"{Fore.RED}[!] Invalid token or API error{Fore.RESET}")
                    return
                relationships = await resp.json()
            
            friends = [rel for rel in relationships if rel.get('type') == 1]
            total = len(friends)
            
            print(f"{Fore.GREEN}[+] Found {total} friends{Fore.RESET}")
            print(f"{Fore.YELLOW}[*] Starting unfriend operation... (Press Ctrl+C to stop){Fore.RESET}\n")
            
            unfriended = 0
            for idx, rel in enumerate(friends):
                if stop_operation:
                    print(f"\n{Fore.YELLOW}[!] Operation stopped by user{Fore.RESET}")
                    break
                
                user_id = rel['id']
                username = rel.get('user', {}).get('username', 'Unknown')
                
                async with session.delete(f'https://discord.com/api/v9/users/@me/relationships/{user_id}', headers=headers) as resp:
                    if resp.status == 204:
                        unfriended += 1
                        print(f"{Fore.GREEN}[{unfriended}/{total}] Unfriended: {username}{Fore.RESET}")
                    else:
                        print(f"{Fore.RED}[{unfriended}/{total}] Failed: {username}{Fore.RESET}")
                
                await asyncio.sleep(0.5)
            
            print(f"\n{Fore.GREEN}[✓] Operation completed! Unfriended {unfriended}/{total} friends{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

async def delete_servers_async(token):
    """Async delete/leave servers with progress"""
    global stop_operation
    stop_operation = False
    
    try:
        headers = {'Authorization': token}
        async with aiohttp.ClientSession() as session:
            print(f"{Fore.CYAN}[*] Fetching servers...{Fore.RESET}")
            async with session.get('https://discord.com/api/v9/users/@me/guilds', headers=headers) as resp:
                if resp.status != 200:
                    print(f"{Fore.RED}[!] Invalid token or API error{Fore.RESET}")
                    return
                guilds = await resp.json()
            
            total = len(guilds)
            print(f"{Fore.GREEN}[+] Found {total} servers{Fore.RESET}")
            print(f"{Fore.YELLOW}[*] Starting delete/leave operation... (Press Ctrl+C to stop){Fore.RESET}\n")
            
            deleted = 0
            left = 0
            
            for idx, guild in enumerate(guilds):
                if stop_operation:
                    print(f"\n{Fore.YELLOW}[!] Operation stopped by user{Fore.RESET}")
                    break
                
                guild_id = guild['id']
                guild_name = guild['name']
                
                # Try to delete (if owner)
                async with session.delete(f'https://discord.com/api/v9/guilds/{guild_id}', headers=headers) as resp:
                    if resp.status == 204:
                        deleted += 1
                        print(f"{Fore.GREEN}[{idx+1}/{total}] Deleted: {guild_name}{Fore.RESET}")
                    else:
                        # Leave server
                        async with session.delete(f'https://discord.com/api/v9/users/@me/guilds/{guild_id}', headers=headers) as resp2:
                            if resp2.status == 204:
                                left += 1
                                print(f"{Fore.YELLOW}[{idx+1}/{total}] Left: {guild_name}{Fore.RESET}")
                
                await asyncio.sleep(0.5)
            
            print(f"\n{Fore.GREEN}[✓] Operation completed! Deleted: {deleted}, Left: {left}{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

async def spam_servers_async(token, server_name, count):
    """Async spam create servers with progress"""
    global stop_operation
    stop_operation = False
    
    try:
        headers = {'Authorization': token, 'Content-Type': 'application/json'}
        async with aiohttp.ClientSession() as session:
            print(f"{Fore.YELLOW}[*] Creating {count} servers... (Press Ctrl+C to stop){Fore.RESET}\n")
            
            created = 0
            for i in range(count):
                if stop_operation:
                    print(f"\n{Fore.YELLOW}[!] Operation stopped by user{Fore.RESET}")
                    break
                
                payload = {'name': f'{server_name} {i+1}', 'icon': None}
                async with session.post('https://discord.com/api/v9/guilds', headers=headers, json=payload) as resp:
                    if resp.status == 201:
                        created += 1
                        print(f"{Fore.GREEN}[{created}/{count}] Created: {server_name} {i+1}{Fore.RESET}")
                    else:
                        print(f"{Fore.RED}[{created}/{count}] Failed to create server {i+1}{Fore.RESET}")
                
                await asyncio.sleep(0.5)
            
            print(f"\n{Fore.GREEN}[✓] Operation completed! Created {created}/{count} servers{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

async def delete_dms_async(token):
    """Async delete DMs with progress"""
    global stop_operation
    stop_operation = False
    
    try:
        headers = {'Authorization': token}
        async with aiohttp.ClientSession() as session:
            print(f"{Fore.CYAN}[*] Fetching DM channels...{Fore.RESET}")
            async with session.get('https://discord.com/api/v9/users/@me/channels', headers=headers) as resp:
                if resp.status != 200:
                    print(f"{Fore.RED}[!] Invalid token{Fore.RESET}")
                    return
                channels = await resp.json()
            
            dm_channels = [ch for ch in channels if ch['type'] == 1]
            print(f"{Fore.GREEN}[+] Found {len(dm_channels)} DM channels{Fore.RESET}")
            print(f"{Fore.YELLOW}[*] Deleting messages... (Press Ctrl+C to stop){Fore.RESET}\n")
            
            deleted = 0
            for channel in dm_channels:
                if stop_operation:
                    print(f"\n{Fore.YELLOW}[!] Operation stopped by user{Fore.RESET}")
                    break
                
                channel_id = channel['id']
                async with session.get(f'https://discord.com/api/v9/channels/{channel_id}/messages?limit=100', headers=headers) as resp:
                    if resp.status == 200:
                        messages = await resp.json()
                        for msg in messages:
                            if stop_operation:
                                break
                            async with session.delete(f'https://discord.com/api/v9/channels/{channel_id}/messages/{msg["id"]}', headers=headers) as del_resp:
                                if del_resp.status == 204:
                                    deleted += 1
                                    print(f"{Fore.GREEN}[{deleted}] Deleted message{Fore.RESET}")
                            await asyncio.sleep(0.3)
            
            print(f"\n{Fore.GREEN}[✓] Operation completed! Deleted {deleted} messages{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

async def mass_dm_async(token, message):
    """Async mass DM with progress"""
    global stop_operation
    stop_operation = False
    
    try:
        headers = {'Authorization': token, 'Content-Type': 'application/json'}
        async with aiohttp.ClientSession() as session:
            print(f"{Fore.CYAN}[*] Fetching friends...{Fore.RESET}")
            async with session.get('https://discord.com/api/v9/users/@me/relationships', headers=headers) as resp:
                if resp.status != 200:
                    print(f"{Fore.RED}[!] Invalid token{Fore.RESET}")
                    return
                relationships = await resp.json()
            
            friends = [rel for rel in relationships if rel.get('type') == 1]
            total = len(friends)
            print(f"{Fore.GREEN}[+] Found {total} friends{Fore.RESET}")
            print(f"{Fore.YELLOW}[*] Sending DMs... (Press Ctrl+C to stop){Fore.RESET}\n")
            
            sent = 0
            for rel in friends:
                if stop_operation:
                    print(f"\n{Fore.YELLOW}[!] Operation stopped by user{Fore.RESET}")
                    break
                
                user_id = rel['id']
                username = rel.get('user', {}).get('username', 'Unknown')
                
                payload = {'recipients': [user_id]}
                async with session.post('https://discord.com/api/v9/users/@me/channels', headers=headers, json=payload) as resp:
                    if resp.status == 200:
                        channel_data = await resp.json()
                        channel_id = channel_data['id']
                        msg_payload = {'content': message}
                        async with session.post(f'https://discord.com/api/v9/channels/{channel_id}/messages', headers=headers, json=msg_payload) as msg_resp:
                            if msg_resp.status == 200:
                                sent += 1
                                print(f"{Fore.GREEN}[{sent}/{total}] Sent to: {username}{Fore.RESET}")
                            else:
                                print(f"{Fore.RED}[{sent}/{total}] Failed: {username}{Fore.RESET}")
                await asyncio.sleep(1)
            
            print(f"\n{Fore.GREEN}[✓] Operation completed! Sent {sent}/{total} DMs{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

async def block_friends_async(token):
    """Async block friends with progress"""
    global stop_operation
    stop_operation = False
    
    try:
        headers = {'Authorization': token, 'Content-Type': 'application/json'}
        async with aiohttp.ClientSession() as session:
            print(f"{Fore.CYAN}[*] Fetching friends...{Fore.RESET}")
            async with session.get('https://discord.com/api/v9/users/@me/relationships', headers=headers) as resp:
                if resp.status != 200:
                    print(f"{Fore.RED}[!] Invalid token{Fore.RESET}")
                    return
                relationships = await resp.json()
            
            friends = [rel for rel in relationships if rel.get('type') == 1]
            total = len(friends)
            print(f"{Fore.GREEN}[+] Found {total} friends{Fore.RESET}")
            print(f"{Fore.YELLOW}[*] Blocking friends... (Press Ctrl+C to stop){Fore.RESET}\n")
            
            blocked = 0
            for rel in friends:
                if stop_operation:
                    print(f"\n{Fore.YELLOW}[!] Operation stopped by user{Fore.RESET}")
                    break
                
                user_id = rel['id']
                username = rel.get('user', {}).get('username', 'Unknown')
                payload = {'type': 2}
                
                async with session.put(f'https://discord.com/api/v9/users/@me/relationships/{user_id}', headers=headers, json=payload) as resp:
                    if resp.status == 204:
                        blocked += 1
                        print(f"{Fore.GREEN}[{blocked}/{total}] Blocked: {username}{Fore.RESET}")
                await asyncio.sleep(0.5)
            
            print(f"\n{Fore.GREEN}[✓] Operation completed! Blocked {blocked}/{total} friends{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

async def profile_changer_async(token, bio, display_name):
    """Async profile changer"""
    try:
        headers = {'Authorization': token, 'Content-Type': 'application/json'}
        payload = {}
        if bio:
            payload['bio'] = bio
        if display_name:
            payload['global_name'] = display_name
        
        print(f"{Fore.YELLOW}[*] Updating profile...{Fore.RESET}")
        
        async with aiohttp.ClientSession() as session:
            async with session.patch('https://discord.com/api/v9/users/@me', headers=headers, json=payload) as resp:
                if resp.status == 200:
                    print(f"{Fore.GREEN}[✓] Profile updated successfully!{Fore.RESET}")
                else:
                    print(f"{Fore.RED}[!] Failed to update profile{Fore.RESET}")
    
    except Exception as e:
        print(f"{Fore.RED}[!] Error: {str(e)}{Fore.RESET}")

def run_async_operation(coro):
    """Run async operation with keyboard interrupt handling"""
    global stop_operation
    try:
        asyncio.run(coro)
    except KeyboardInterrupt:
        stop_operation = True
        print(f"\n{Fore.YELLOW}[!] Stopping operation...{Fore.RESET}")
        sleep(1)
    
    input(f"\n{Fore.CYAN}Press Enter to return to main menu...{Fore.RESET}")

def operation_unfriend_all():
    operation_screen("UNFRIEND ALL", "This will remove all friends from your list!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    
    if not token:
        print(f"{Fore.RED}[!] Token is required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(unfriend_all_async(token))

def operation_delete_servers():
    operation_screen("DELETE/LEAVE SERVERS", "This will delete or leave all servers!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    
    if not token:
        print(f"{Fore.RED}[!] Token is required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(delete_servers_async(token))

def operation_spam_servers():
    operation_screen("SPAM CREATE SERVERS", "This will create multiple servers!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    server_name = input(f"{Fore.CYAN}Enter Server Name: {Fore.RESET}")
    count_str = input(f"{Fore.CYAN}Enter Count (default 50): {Fore.RESET}") or "50"
    
    try:
        count = int(count_str)
    except:
        count = 50
    
    if not token or not server_name:
        print(f"{Fore.RED}[!] Token and server name are required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(spam_servers_async(token, server_name, count))

def operation_delete_dms():
    operation_screen("DELETE DMS", "This will delete all DM messages!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    
    if not token:
        print(f"{Fore.RED}[!] Token is required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(delete_dms_async(token))

def operation_mass_dm():
    operation_screen("MASS DM", "This will send a message to all friends!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    message = input(f"{Fore.CYAN}Enter Message: {Fore.RESET}")
    
    if not token or not message:
        print(f"{Fore.RED}[!] Token and message are required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(mass_dm_async(token, message))

def operation_block_friends():
    operation_screen("BLOCK FRIENDS", "This will block all friends!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    
    if not token:
        print(f"{Fore.RED}[!] Token is required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(block_friends_async(token))

def operation_profile_changer():
    operation_screen("PROFILE CHANGER", "This will modify your profile settings!")
    token = input(f"{Fore.CYAN}Enter Discord Token: {Fore.RESET}")
    bio = input(f"{Fore.CYAN}Enter Bio (leave empty to skip): {Fore.RESET}")
    display_name = input(f"{Fore.CYAN}Enter Display Name (leave empty to skip): {Fore.RESET}")
    
    if not token:
        print(f"{Fore.RED}[!] Token is required{Fore.RESET}")
        sleep(1)
        return
    
    if not bio and not display_name:
        print(f"{Fore.RED}[!] At least one field (bio or display name) is required{Fore.RESET}")
        sleep(1)
        return
    
    print(f"\n{Fore.GREEN}[>] Starting operation...{Fore.RESET}\n")
    run_async_operation(profile_changer_async(token, bio, display_name))

def operation_nuke():
    operation_screen("NUKE ACCOUNT", "THIS WILL COMPLETELY DESTROY THE ACCOUNT!")
    print(f"{Fore.RED}[!] This operation is disabled in the enhanced version{Fore.RESET}")
    print(f"{Fore.YELLOW}[!] Use the web interface for this operation{Fore.RESET}")
    input(f"\n{Fore.CYAN}Press Enter to return...{Fore.RESET}")

def main():
    clear()
    setTitle(f"Hazard Nuker {THIS_VERSION}")
    banner()
    
    print(f"\n{Fore.YELLOW}[ENHANCED MODE] With Start/Stop Support{Fore.RESET}")
    print(f"{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Fore.RESET}\n")
    
    choice = input(f'{Fore.YELLOW}[{Fore.CYAN}>{Fore.YELLOW}]{Fore.RESET} Choose option: ')
    
    operations = {
        '1': operation_nuke,
        '2': operation_unfriend_all,
        '3': operation_delete_servers,
        '4': operation_spam_servers,
        '5': operation_delete_dms,
        '6': operation_mass_dm,
        '10': operation_block_friends,
        '11': operation_profile_changer,
        '12': lambda: sys.exit(0)
    }
    
    if choice in operations:
        operations[choice]()
        main()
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
