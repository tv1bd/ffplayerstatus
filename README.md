# 🎮 Free Fire TCP Bot - PARAHEX

Advanced Free Fire bot with dual login system (Direct Token + UID/Password)

## 🚀 Quick Start

### Method 1: Extract Tokens (Recommended)
```bash
python get_tokens.py
```
Enter your UID and password, tokens will be saved to `config.json` automatically.

### Method 2: Manual Configuration
Edit `config.json`:
```json
{
  "login_method": "direct_token",
  "direct_token": {
    "open_id": "YOUR_OPEN_ID",
    "access_token": "YOUR_ACCESS_TOKEN"
  }
}
```

### Run Bot
```bash
python TcPBoT-PARAHEX.py
```

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🎯 Features

- ✅ Direct OpenID + Access Token Login
- ✅ UID + Password Login
- ✅ Squad Management (Auto Accept/Refuse/Join)
- ✅ Room Management (Join/Leave/Info)
- ✅ Player Status Tracking (Real-time)
- ✅ Emote System (Multi-target)
- ✅ Chat Features (Squad/Clan/Private)
- ✅ Auto-Reconnect System
- ✅ AES-CBC Encryption
- ✅ Protobuf Protocol

## 📝 Commands

| Command | Description |
|---------|-------------|
| `/room UID password` | Join room |
| `/leave` | Leave room |
| `/status UID` | Check player status |
| `@a UID1 UID2 ... EMOTE_ID` | Send emote |
| `/x/CODE` | Join squad by code |
| `/inv UID` | Send squad invite |

## 📖 Documentation

- [LOGIN_GUIDE.md](LOGIN_GUIDE.md) - Detailed login instructions
- [get_tokens.py](get_tokens.py) - Token extraction tool

## � Credits & Project Lead

**Delta Bhai YT** - Concept, guidance, and complete inspiration for this project

**Developed with support from:** RedZed (PARAHEX Team)

## ⚠️ Disclaimer

This bot is for educational purposes only. Use at your own risk.

## 📄 License

MIT License - Free to use and modify
