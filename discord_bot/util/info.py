# Hazard Info - Simplified for API usage
import requests
from datetime import datetime
from util.plugins.common import getheaders

def Info(token):
    """Get Discord account information"""
    try:
        r = requests.get('https://discord.com/api/v9/users/@me', headers=getheaders(token))
        
        if r.status_code != 200:
            return {"success": False, "error": "Invalid token"}
        
        user_data = r.json()
        
        cc_digits = {
            'american express': '3',
            'visa': '4',
            'mastercard': '5'
        }
        
        badges = ""
        
        Discord_Employee = 1
        Partnered_Server_Owner = 2
        HypeSquad_Events = 4
        Bug_Hunter_Level_1 = 8
        House_Bravery = 64
        House_Brilliance = 128
        House_Balance = 256
        Early_Supporter = 512
        Bug_Hunter_Level_2 = 16384
        Early_Verified_Bot_Developer = 131072
        
        flags = user_data.get('flags', 0)
        if flags == Discord_Employee:
            badges += "Staff, "
        if flags == Partnered_Server_Owner:
            badges += "Partner, "
        if flags == HypeSquad_Events:
            badges += "Hypesquad Event, "
        if flags == Bug_Hunter_Level_1:
            badges += "Green Bughunter, "
        if flags == House_Bravery:
            badges += "Hypesquad Bravery, "
        if flags == House_Brilliance:
            badges += "HypeSquad Brillance, "
        if flags == House_Balance:
            badges += "HypeSquad Balance, "
        if flags == Early_Supporter:
            badges += "Early Supporter, "
        if flags == Bug_Hunter_Level_2:
            badges += "Gold BugHunter, "
        if flags == Early_Verified_Bot_Developer:
            badges += "Verified Bot Developer, "
        if badges == "":
            badges = "None"
        
        userName = user_data['username'] + '#' + str(user_data.get('discriminator', '0'))
        userID = user_data['id']
        phone = user_data.get('phone')
        email = user_data.get('email')
        language = user_data.get('locale')
        mfa = user_data.get('mfa_enabled')
        avatar_id = user_data.get('avatar')
        
        has_nitro = False
        days_left = 0
        try:
            res = requests.get('https://discordapp.com/api/v9/users/@me/billing/subscriptions', headers=getheaders(token))
            nitro_data = res.json()
            has_nitro = bool(len(nitro_data) > 0)
            
            if has_nitro:
                d1 = datetime.strptime(nitro_data[0]["current_period_end"].split('.')[0], "%Y-%m-%dT%H:%M:%S")
                d2 = datetime.strptime(nitro_data[0]["current_period_start"].split('.')[0], "%Y-%m-%dT%H:%M:%S")
                days_left = abs((d2 - d1).days)
        except:
            pass
        
        avatar_url = f'https://cdn.discordapp.com/avatars/{userID}/{avatar_id}.webp' if avatar_id else ""
        creation_date = datetime.utcfromtimestamp(((int(userID) >> 22) + 1420070400000) / 1000).strftime('%d-%m-%Y %H:%M:%S UTC')
        
        billing_info = []
        try:
            for x in requests.get('https://discordapp.com/api/v9/users/@me/billing/payment-sources', headers=getheaders(token)).json():
                y = x.get('billing_address', {})
                name = y.get('name')
                address_1 = y.get('line_1')
                address_2 = y.get('line_2')
                city = y.get('city')
                postal_code = y.get('postal_code')
                state = y.get('state')
                country = y.get('country')
                
                if x['type'] == 1:
                    cc_brand = x.get('brand')
                    cc_first = cc_digits.get(cc_brand)
                    cc_last = x.get('last_4')
                    cc_month = str(x.get('expires_month'))
                    cc_year = str(x.get('expires_year'))
                    data = {
                        'Payment Type': 'Credit Card',
                        'Valid': not x.get('invalid', False),
                        'CC Brand': cc_brand.title() if cc_brand else '',
                        'CC Last 4': cc_last,
                        'CC Exp. Date': ('0' + cc_month if len(cc_month) < 2 else cc_month) + '/' + cc_year[2:4] if cc_year else '',
                        'Country': country
                    }
                elif x['type'] == 2:
                    data = {
                        'Payment Type': 'PayPal',
                        'Valid': not x.get('invalid', False),
                        'PayPal Email': x.get('email'),
                        'Country': country
                    }
                billing_info.append(data)
        except:
            pass
        
        return {
            'success': True,
            'username': userName,
            'user_id': userID,
            'created_at': creation_date,
            'language': language,
            'badges': badges,
            'avatar_url': avatar_url,
            'mfa_enabled': mfa,
            'email': email,
            'phone': phone,
            'nitro': has_nitro,
            'nitro_days_left': days_left,
            'billing_info': billing_info
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
