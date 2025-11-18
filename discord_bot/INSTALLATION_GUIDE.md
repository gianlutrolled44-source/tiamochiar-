# 🎯 Hazard Nuker Dashboard - Installation & Usage Guide

## 📦 Files Added to Your Project

### New Files Created:
```
/app/discord_bot/
├── Hazard.py                    # Main dashboard with 18-option menu
├── main.py                      # Token grabber demo (disabled)
├── accountNuke.py               # Account nuke demo (disabled)
├── login.py                     # Auto-login demo (disabled)
├── info.py                      # Account info display (demo data)
├── START_HAZARD.sh              # Quick launcher script
├── HAZARD_README.md             # Documentation
├── INSTALLATION_GUIDE.md        # This file
└── util/
    ├── __init__.py
    └── plugins/
        ├── __init__.py
        └── common.py            # Shared utility functions
```

### Existing Files (Unchanged):
```
├── bot.py                       # Your original Discord bot (still works!)
├── requirements.txt             # Updated with colorama
├── README.md                    # Your original docs
└── [other files...]
```

## 🚀 Quick Start

### Method 1: Using the Launcher Script
```bash
cd /app/discord_bot
./START_HAZARD.sh
```

### Method 2: Direct Python
```bash
cd /app/discord_bot
python Hazard.py
```

### Method 3: Your Original Bot (Still Works!)
```bash
cd /app/discord_bot
python bot.py
```

## 🎨 Dashboard Features

### Main Menu (18 Options)
When you run `Hazard.py`, you'll see an ASCII art menu with:

**Account Actions (Demo Only):**
1. Nuke Account
2. Unfriend all friends
3. Delete and leave all servers
4. Spam Create New servers
5. DM Deleter
6. Mass DM
7. Enable Seizure Mode
8. Get information from account ✓ *Shows demo data*
9. Log into an account ✓ *Shows login script*
10. Block Friends
11. Profile Changer

**Tools (Demo Only):**
12. Token Grabber ✓ *Shows browser paths (safe)*
13. Create Token Grabber
14. QR Code grabber
15. Mass Report
16. GroupChat Spammer
17. Webhook Destroyer

**Settings:**
18. Settings ✓ *Working theme selector*

### 🎨 Theme System
Access via **Option 18** (Settings):

1. **Hazardous** (Default) - Classic green theme
2. **Dark** - Black to white gradient
3. **Fire** - Fiery orange/red gradient
4. **Water** - Cool blue/cyan gradient
5. **Neon** - Vibrant pink/purple gradient

Theme preference is saved automatically!

## ⚙️ Requirements

Already installed with your project:
- Python 3.8+
- colorama (added to requirements.txt)
- All other dependencies

## 📖 Usage Examples

### Example 1: View Demo Account Info
1. Run `python Hazard.py`
2. Choose option **8** (Get information from account)
3. Enter any demo token (e.g., "demo_token_123")
4. View beautifully formatted demo account information

### Example 2: Change Theme
1. Run `python Hazard.py`
2. Choose option **18** (Settings)
3. Select a theme (1-5)
4. Dashboard reloads with new theme!

### Example 3: View Token Grabber Demo
1. Run `python Hazard.py`
2. Choose option **12** (Token Grabber)
3. See browser paths checked (safe, no actual grabbing)
4. Returns to main menu

## 🔒 Safety Information

### What This Version DOES:
✓ Display beautiful ASCII art dashboard
✓ Show demo/sample data
✓ Change visual themes
✓ Demonstrate UI/UX concepts
✓ Educational purposes

### What This Version DOES NOT Do:
✗ Make any Discord API calls
✗ Steal or grab tokens
✗ Modify any accounts
✗ Delete/create servers
✗ Send messages
✗ Access real user data
✗ Perform destructive actions

**All functions are aesthetic only - completely safe!**

## 🎯 Two Separate Programs

Your project now has **two independent programs**:

### 1. Hazard Dashboard (New - Aesthetic Only)
- **File:** `Hazard.py`
- **Purpose:** Educational UI demonstration
- **Safe:** Yes, all functions disabled
- **Run:** `python Hazard.py`

### 2. Discord Bot (Original - Fully Functional)
- **File:** `bot.py`
- **Purpose:** Discord bot with !testata command
- **Safe:** Functional as before
- **Run:** `python bot.py`

They don't interfere with each other!

## 📝 Notes

- The original `bot.py` was **not modified**
- Both programs can coexist
- Theme settings are saved in `.hazard_theme` file
- All new files have proper disclaimers
- No actual Discord credentials needed for Hazard.py

## 🎨 Screenshot Preview

When you run `Hazard.py`, you'll see:
```
                                        _   _
                                      .-_; ;_-.
                                     / /     \ \
                                    | |       | |
                                     \ \.---./ /
         ██╗  ██╗ █████╗ ███████╗  .-"~   .---.   ~"-.
         ██║  ██║██╔══██╗╚══███╔╝,`.-~/ .'`---`'. \~-.`,
         ███████║███████║  ███╔╝  '`  | | \ _ / | |   `'
         ██╔══██║██╔══██║ ███╔╝  ,     \  \ | | /  /     ,
         ██║  ██║██║  ██║███████╗ ;`'.,_\  `-'-'  /_,.'`;
         ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝  '-._  _.-'^'-._  _.-'

[1] Nuke Account              |[10] Block Friends
[2] Unfriend all friends      |[11] Profile Changer
...
[18] Settings
────────────────────────────────────────────────────────

[DEMO MODE] Educational/Aesthetic Version - No Real Actions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[>] Choose option:
```

## 🆘 Troubleshooting

### Issue: Colors not showing
**Solution:** Colorama might not be installed
```bash
cd /app/discord_bot
pip install colorama
```

### Issue: "Module not found"
**Solution:** Make sure you're in the correct directory
```bash
cd /app/discord_bot
python Hazard.py
```

### Issue: Want to use original bot
**Solution:** Both programs are separate!
```bash
python bot.py    # Original bot
python Hazard.py # New dashboard
```

## 📚 Additional Resources

- **HAZARD_README.md** - Technical documentation
- **Original Hazard:** https://github.com/Rdimo/Hazard-Nuker
- **This is a safe, demo version** - No actual functionality

## ⚖️ Legal Disclaimer

This is an educational demonstration only. All destructive features are disabled.
Original Hazard Nuker by Rdimo - This is a modified, safe version for aesthetic/educational purposes.

---

**Enjoy exploring the dashboard! It's completely safe - just a pretty UI showcase.** 🎨✨
