# Hazard Webhook Spammer - Simplified for API usage
import requests
import time
from util.plugins.common import proxy

def WebhookSpammer(WebHook, Message, count=100):
    """Spam webhook with messages"""
    results = {
        'sent': 0,
        'rate_limited': 0,
        'errors': []
    }
    
    for i in range(count):
        try:
            response = requests.post(
                WebHook,
                json={"content": Message},
                params={'wait': True}
            )
            
            if response.status_code == 204 or response.status_code == 200:
                results['sent'] += 1
            elif response.status_code == 429:
                results['rate_limited'] += 1
                retry_after = response.json().get('retry_after', 1)
                time.sleep(retry_after / 1000)
            else:
                results['errors'].append(f'Error {response.status_code}')
            
            time.sleep(0.01)
        except Exception as e:
            results['errors'].append(str(e))
            break
    
    return results
