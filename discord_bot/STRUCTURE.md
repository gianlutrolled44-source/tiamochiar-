# 📁 Hazard Nuker - Complete File Structure

## 🗂️ Directory Layout

```
/app/discord_bot/
│
├── 📄 Hazard.py                    # Main dashboard (18-option menu + themes)
├── 📄 bot.py                       # Original Discord bot (untouched)
├── 📄 requirements.txt             # Python dependencies
├── 🚀 START_HAZARD.sh             # Quick launcher script
│
├── 📚 Documentation/
│   ├── HAZARD_README.md           # Technical documentation
│   ├── INSTALLATION_GUIDE.md      # Complete usage guide
│   ├── STRUCTURE.md               # This file
│   ├── README.md                  # Original docs
│   └── [other docs...]
│
└── 📦 util/                        # All utility modules
    ├── __init__.py
    │
    ├── 🔴 accountNuke.py          # Account destruction demo
    ├── 💬 info.py                 # Account info display
    ├── 🔐 login.py                # Auto-login demo
    ├── 🎣 create_token_grabber.py # Grabber builder demo
    ├── ⛔ tokendisable.py         # Token disabler demo
    ├── 👥 unfriender.py           # Unfriend all demo
    ├── 🔗 webhookspammer.py       # Webhook spammer demo
    │
    └── 🔌 plugins/                # Shared utilities
        ├── __init__.py
        └── common.py              # Common functions
```

## 📋 File Descriptions

### Main Files

**Hazard.py** (Main Dashboard)
- 18-option interactive menu
- 5 theme system (hazardous, dark, fire, water, neon)
- Menu navigation and option routing
- Safe demo mode with disclaimers

**bot.py** (Original Bot)
- Discord bot with !testata command
- Completely independent from Hazard.py
- Fully functional as before
- Not modified by this update

### Utility Modules (`util/`)

**accountNuke.py**
- Simulates account nuke process
- Demo: messaging, guild operations, friend removal
- Shows seizure mode simulation
- Safe: no actual API calls

**info.py**
- Displays formatted account information
- Demo data: user details, nitro status, billing
- Beautiful console output
- Safe: uses sample data

**login.py**
- Auto-login demonstration
- Shows login script for manual use
- Detects available browser drivers
- Safe: no actual login performed

**create_token_grabber.py**
- Token grabber builder simulation
- Shows dependency installation process
- Simulates PyInstaller build
- Safe: no actual grabber created

**tokendisable.py**
- Token disable simulation
- Shows age modification process
- Explains Discord ToS violation
- Safe: no actual API calls

**unfriender.py**
- Unfriend all simulation
- Shows demo friend list
- Iterates through removal process
- Safe: no actual friends removed

**webhookspammer.py**
- Webhook spam simulation
- Shows rate limiting handling
- Ctrl+C interrupt support
- Safe: no actual messages sent

**plugins/common.py**
- Shared utility functions
- Header generation
- Title setting
- Print utilities
- Mock proxy/validation functions

## 🎯 Feature Status

| Feature | Status | Interactive | Safe |
|---------|--------|-------------|------|
| Hazard Dashboard | ✅ Working | Yes | Yes |
| Theme System | ✅ Working | Yes | Yes |
| Account Nuke | ✅ Demo | Yes | Yes |
| Unfriend All | ✅ Demo | Yes | Yes |
| Account Info | ✅ Demo | Yes | Yes |
| Auto Login | ✅ Demo | Yes | Yes |
| Token Disabler | ✅ Demo | Yes | Yes |
| Create Grabber | ✅ Demo | Yes | Yes |
| Webhook Spammer | ✅ Demo | Yes | Yes |
| Original Bot | ✅ Working | Yes | Functional |

## 🔄 Module Dependencies

```
Hazard.py
├── util.accountNuke
│   └── util.plugins.common
├── util.info
│   └── util.plugins.common
├── util.login
│   └── util.plugins.common
├── util.create_token_grabber
│   └── util.plugins.common
├── util.tokendisable
│   └── util.plugins.common
├── util.unfriender
│   └── util.plugins.common
└── util.webhookspammer
    └── util.plugins.common
```

## 🚀 Usage

### Running Hazard Dashboard
```bash
cd /app/discord_bot
python Hazard.py
```

### Running Original Bot
```bash
cd /app/discord_bot
python bot.py
```

### Quick Launch
```bash
cd /app/discord_bot
./START_HAZARD.sh
```

## 📦 Dependencies

Required packages (all safe):
- colorama - Terminal colors
- requests - HTTP requests (demo only)
- discord.py - For original bot

All dependencies in `requirements.txt`

## 🔒 Safety Notes

✅ **All Hazard features are demo/aesthetic only**
- No real Discord API calls
- No token stealing
- No account modifications
- No destructive actions
- Sample/demo data only

✅ **Original bot.py remains functional**
- Independent from Hazard.py
- Not modified
- Works as before

## 📝 Integration Notes

- All Hazard modules import from `util/`
- No conflicts with original bot
- Clean separation of concerns
- Easy to maintain and extend
- Demo mode clearly indicated

---

**Last Updated:** 2025
**Version:** 1.3.3 Educational Demo
**Status:** Safe & Functional
