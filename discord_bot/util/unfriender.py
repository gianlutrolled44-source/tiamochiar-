# Hazard Unfriender - Simplified for API usage
import requests
from util.plugins.common import getheaders

def UnFriender(token, friends):
    """Unfriend all friends"""
    results = {
        'removed': 0,
        'errors': []
    }
    
    for friend in friends:
        try:
            resp = requests.delete(
                f'https://discord.com/api/v9/users/@me/relationships/{friend["id"]}',
                headers=getheaders(token)
            )
            if resp.status_code == 204:
                results['removed'] += 1
        except Exception as e:
            results['errors'].append(str(e))
    
    return results
