# Hazard utilities - Simplified for API usage
import os
import random
import requests

# Headers for Discord API requests
heads = [
    {
        "Content-Type": "application/json",
        'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; rv:76.0) Gecko/20100101 Firefox/76.0'
    },
    {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:72.0) Gecko/20100101 Firefox/72.0"
    },
    {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (X11; Debian; Linux x86_64; rv:72.0) Gecko/20100101 Firefox/72.0"
    },
    {
        "Content-Type": "application/json",
        'User-Agent': 'Mozilla/5.0 (Windows NT 3.1; rv:76.0) Gecko/20100101 Firefox/69.0'
    },
    {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (X11; Debian; Linux x86_64; rv:72.0) Gecko/20100101 Firefox/76.0"
    },
    {
       "Content-Type": "application/json",
       "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11"
    }
]

def getheaders(token=None):
    """Get random headers for Discord API requests"""
    headers = random.choice(heads).copy()
    if token:
        headers.update({"Authorization": token})
    return headers

def proxy():
    """Return None - proxy functionality disabled for API usage"""
    return None

def get_driver():
    """Return driver type - simplified for API usage"""
    return None

def print_slow(text):
    """Print text without delay for API usage"""
    print(text)

def setTitle(title):
    """Set console title - no-op for API usage"""
    pass

def validateToken(token):
    """Validate Discord token"""
    try:
        r = requests.get('https://discord.com/api/v9/users/@me', headers=getheaders(token))
        return r.status_code == 200
    except:
        return False

def validateWebhook(hook):
    """Validate Discord webhook"""
    try:
        response = requests.get(hook)
        j = response.json()["name"]
        return True
    except:
        return False

def clear():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')
