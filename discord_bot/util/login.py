# Hazard Login - Simplified for API usage
import requests
from util.plugins.common import getheaders

def TokenLogin(token):
    """Get token login script"""
    try:
        j = requests.get("https://discord.com/api/v9/users/@me", headers=getheaders(token)).json()
        user = j["username"] + "#" + str(j.get("discriminator", "0"))
        
        script = f"""
document.body.appendChild(document.createElement('iframe')).contentWindow.localStorage.token = `\"{token}\"`
location.reload();
        """
        
        return {
            'success': True,
            'user': user,
            'script': script,
            'message': f'Login script generated for {user}',
            'instructions': 'Paste this script into browser console on discord.com/login'
        }
    except Exception as e:
        return {'success': False, 'error': str(e)}
