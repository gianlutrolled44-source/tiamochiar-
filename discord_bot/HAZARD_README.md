# Hazard Nuker - Educational/Aesthetic Demo

## ⚠️ DISCLAIMER
**This is an educational/aesthetic demonstration only. All functions are disabled and display demo data. No actual Discord API calls or destructive actions are performed.**

## 📁 Project Structure

```
discord_bot/
├── Hazard.py              # Main dashboard with 18-option menu
├── bot.py                 # Original Discord bot (separate, still functional)
└── util/
    ├── accountNuke.py         # Account nuke demo (disabled)
    ├── info.py                # Account info display (demo data)
    ├── login.py               # Auto-login demo (disabled)
    ├── create_token_grabber.py # Token grabber builder (disabled)
    ├── tokendisable.py        # Token disabler (disabled)
    ├── unfriender.py          # Unfriend all (disabled)
    ├── webhookspammer.py      # Webhook spammer (disabled)
    └── plugins/
        └── common.py          # Shared utility functions
```

## 🚀 How to Run

### Option 1: Hazard Dashboard (Demo)
```bash
cd /app/discord_bot
python Hazard.py
```

### Option 2: Original Discord Bot (Functional)
```bash
cd /app/discord_bot
python bot.py
```

## 🎨 Features

### Main Menu (18 Options)
1. **Nuke Account** - Demo of account destruction ✓
2. **Unfriend All Friends** - Displays demo unfriend process ✓
3. **Delete/Leave Servers** - Demo
4. **Spam Create Servers** - Demo
5. **DM Deleter** - Demo
6. **Mass DM** - Demo
7. **Seizure Mode** - Demo
8. **Get Account Info** - Displays demo account data ✓
9. **Auto Login** - Shows login script ✓
10. **Block Friends** - Demo
11. **Profile Changer** - Demo
12. **Token Disabler** - Shows token disable simulation ✓
13. **Create Token Grabber** - Token grabber builder demo ✓
14. **QR Code Grabber** - Demo
15. **Mass Report** - Demo
16. **GroupChat Spammer** - Demo
17. **Webhook Spammer** - Webhook spam simulation ✓
18. **Settings** - Theme selection ✓

### 🎨 Theme System
Access via option 18 (Settings):
- **Hazardous** (Default) - Green theme
- **Dark** - Black/White gradient
- **Fire** - Orange/Red gradient
- **Water** - Blue/Cyan gradient
- **Neon** - Pink/Purple gradient

## 📝 Notes

- All destructive functions are disabled
- Demo data is used for information display
- No actual API calls to Discord are made
- Theme preference is saved locally
- Original bot.py remains untouched and functional

## 🔒 Safety

This version is completely safe as:
- No real Discord API interactions
- No token stealing/grabbing
- No account modifications
- No server/guild actions
- Only aesthetic console output

## 📖 Original Credits

Original Hazard Nuker by Rdimo (https://github.com/Rdimo)
- This is a modified, educational demonstration version
- All actual functionality has been disabled
- Purpose: Educational/aesthetic UI demonstration only

## ⚙️ Dependencies

```bash
pip install colorama
```

Already included in `requirements.txt`
