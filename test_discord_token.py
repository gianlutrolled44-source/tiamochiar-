#!/usr/bin/env python3
"""
Test Discord Token Validator
Verifica che il token Discord sia valido e mostra informazioni sull'account
"""

import requests
import sys
from colorama import Fore, Style, init

init(autoreset=True)

def print_header():
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  DISCORD TOKEN VALIDATOR{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")

def test_token(token):
    """Test if Discord token is valid"""
    headers = {'Authorization': token}
    
    print(f"{Fore.YELLOW}[1/4] Testing token authentication...{Style.RESET_ALL}")
    try:
        response = requests.get('https://discord.com/api/v9/users/@me', headers=headers, timeout=10)
        
        if response.status_code == 200:
            user_data = response.json()
            print(f"{Fore.GREEN}✓ Token is VALID{Style.RESET_ALL}")
            print(f"\n{Fore.CYAN}Account Information:{Style.RESET_ALL}")
            print(f"  Username: {user_data.get('username')}#{user_data.get('discriminator')}")
            print(f"  User ID: {user_data.get('id')}")
            print(f"  Email: {user_data.get('email', 'N/A')}")
            print(f"  Verified: {user_data.get('verified', False)}")
            print(f"  MFA Enabled: {user_data.get('mfa_enabled', False)}")
            return True, user_data
        elif response.status_code == 401:
            print(f"{Fore.RED}✗ Token is INVALID (401 Unauthorized){Style.RESET_ALL}")
            print(f"  The token has expired or is incorrect")
            return False, None
        elif response.status_code == 403:
            print(f"{Fore.RED}✗ Token is FORBIDDEN (403){Style.RESET_ALL}")
            print(f"  The token doesn't have necessary permissions")
            return False, None
        else:
            print(f"{Fore.RED}✗ Unexpected status code: {response.status_code}{Style.RESET_ALL}")
            print(f"  Response: {response.text[:200]}")
            return False, None
            
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}✗ Network error: {e}{Style.RESET_ALL}")
        return False, None

def check_guilds(token):
    """Check how many guilds the account has"""
    print(f"\n{Fore.YELLOW}[2/4] Checking server count...{Style.RESET_ALL}")
    headers = {'Authorization': token}
    
    try:
        response = requests.get('https://discord.com/api/v9/users/@me/guilds', headers=headers, timeout=10)
        
        if response.status_code == 200:
            guilds = response.json()
            guild_count = len(guilds)
            print(f"{Fore.GREEN}✓ Found {guild_count} servers{Style.RESET_ALL}")
            
            if guild_count >= 100:
                print(f"{Fore.RED}  ⚠ WARNING: You have reached or are near the 100 server limit!{Style.RESET_ALL}")
                print(f"  You cannot create new servers until you leave some.")
            elif guild_count >= 90:
                print(f"{Fore.YELLOW}  ⚠ WARNING: You have {guild_count}/100 servers{Style.RESET_ALL}")
                print(f"  You can only create {100 - guild_count} more servers.")
            else:
                print(f"{Fore.GREEN}  You can create {100 - guild_count} more servers{Style.RESET_ALL}")
            
            return True, guild_count
        else:
            print(f"{Fore.RED}✗ Failed to fetch guilds: Status {response.status_code}{Style.RESET_ALL}")
            return False, 0
            
    except Exception as e:
        print(f"{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        return False, 0

def check_relationships(token):
    """Check friend count"""
    print(f"\n{Fore.YELLOW}[3/4] Checking friends...{Style.RESET_ALL}")
    headers = {'Authorization': token}
    
    try:
        response = requests.get('https://discord.com/api/v9/users/@me/relationships', headers=headers, timeout=10)
        
        if response.status_code == 200:
            relationships = response.json()
            friends = [rel for rel in relationships if rel.get('type') == 1]
            print(f"{Fore.GREEN}✓ Found {len(friends)} friends{Style.RESET_ALL}")
            return True, len(friends)
        else:
            print(f"{Fore.RED}✗ Failed to fetch relationships: Status {response.status_code}{Style.RESET_ALL}")
            return False, 0
            
    except Exception as e:
        print(f"{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        return False, 0

def test_create_server(token):
    """Test if we can create a server (dry run)"""
    print(f"\n{Fore.YELLOW}[4/4] Testing server creation capability...{Style.RESET_ALL}")
    headers = {'Authorization': token, 'Content-Type': 'application/json'}
    
    # We'll just test with a minimal payload
    # This might still fail due to limits, but will show the exact error
    payload = {'name': 'Test Server (Delete Me)', 'icon': None}
    
    try:
        response = requests.post('https://discord.com/api/v9/guilds', 
                               headers=headers, json=payload, timeout=10)
        
        if response.status_code == 201:
            server_data = response.json()
            server_id = server_data.get('id')
            print(f"{Fore.GREEN}✓ Server creation WORKS{Style.RESET_ALL}")
            print(f"  Created test server: {server_data.get('name')}")
            
            # Try to delete it immediately
            print(f"\n{Fore.YELLOW}  Cleaning up test server...{Style.RESET_ALL}")
            del_response = requests.delete(f'https://discord.com/api/v9/guilds/{server_id}', 
                                          headers=headers, timeout=10)
            if del_response.status_code == 204:
                print(f"{Fore.GREEN}  ✓ Test server deleted{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}  ⚠ Could not delete test server (you may need to delete it manually){Style.RESET_ALL}")
            
            return True
        elif response.status_code == 400:
            error_data = response.json()
            print(f"{Fore.RED}✗ Cannot create servers{Style.RESET_ALL}")
            print(f"  Reason: {error_data.get('message', 'Unknown error')}")
            
            if 'Maximum number' in str(error_data):
                print(f"\n{Fore.YELLOW}  → You have reached the maximum server limit (100){Style.RESET_ALL}")
                print(f"  → Leave or delete some servers first")
            
            return False
        elif response.status_code == 403:
            print(f"{Fore.RED}✗ Forbidden - insufficient permissions{Style.RESET_ALL}")
            return False
        else:
            print(f"{Fore.RED}✗ Failed with status {response.status_code}{Style.RESET_ALL}")
            print(f"  Response: {response.text[:200]}")
            return False
            
    except Exception as e:
        print(f"{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        return False

def main():
    print_header()
    
    # Get token from user
    token = input(f"{Fore.CYAN}Enter your Discord token: {Style.RESET_ALL}").strip()
    
    if not token:
        print(f"{Fore.RED}No token provided!{Style.RESET_ALL}")
        return 1
    
    print()
    
    # Run tests
    results = []
    
    # Test 1: Validate token
    valid, user_data = test_token(token)
    results.append(("Token Valid", valid))
    
    if not valid:
        print(f"\n{Fore.RED}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.RED}  TOKEN IS INVALID - Cannot proceed with other tests{Style.RESET_ALL}")
        print(f"{Fore.RED}{'='*70}{Style.RESET_ALL}\n")
        return 1
    
    # Test 2: Check guilds
    guild_ok, guild_count = check_guilds(token)
    results.append(("Fetch Guilds", guild_ok))
    
    # Test 3: Check friends
    friends_ok, friend_count = check_relationships(token)
    results.append(("Fetch Friends", friends_ok))
    
    # Test 4: Test server creation
    create_ok = test_create_server(token)
    results.append(("Create Server", create_ok))
    
    # Summary
    print(f"\n{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  TEST SUMMARY{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
    
    for test_name, result in results:
        status = f"{Fore.GREEN}PASS{Style.RESET_ALL}" if result else f"{Fore.RED}FAIL{Style.RESET_ALL}"
        print(f"  {test_name}: {status}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\n{Fore.CYAN}Result: {passed}/{total} tests passed{Style.RESET_ALL}")
    
    if passed == total:
        print(f"\n{Fore.GREEN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}  ✓ ALL TESTS PASSED - Token is fully functional!{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'='*70}{Style.RESET_ALL}")
        return 0
    else:
        print(f"\n{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}  ⚠ SOME TESTS FAILED{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'='*70}{Style.RESET_ALL}")
        
        if guild_count >= 100:
            print(f"\n{Fore.YELLOW}RECOMMENDATION:{Style.RESET_ALL}")
            print(f"  Your account has reached the maximum server limit.")
            print(f"  Before using 'Spam Create Servers', you must:")
            print(f"  1. Leave or delete some existing servers")
            print(f"  2. Use 'Delete/Leave Servers' operation first")
        
        return 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Test interrupted by user{Style.RESET_ALL}")
        sys.exit(130)
