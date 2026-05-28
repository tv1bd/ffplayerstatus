# 🔐 Free Fire Bot - Login Guide

**Project by:** Delta Bhai YT  
**Developed & Maintained by:** RedZed (PARAHEX Team)

## 📋 Two Login Methods Available:

---

## **Method 1: Direct OpenID + Access Token** ✅ (Recommended)

### Step 1: Get Your Tokens
You need to extract `open_id` and `access_token` from Garena login.

### Step 2: Edit `config.json`
```json
{
  "login_method": "direct_token",
  "direct_token": {
    "open_id": "1234567890",
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  },
  "uid_password": {
    "uid": "4434729116",
    "password": "DELTA_7OK53_BY_KALLU_CODEX_MK2A9"
  }
}
```

### Step 3: Run Bot
```bash
python TcPBoT-PARAHEX.py
```

**✅ Advantages:**
- No need for UID/Password
- Direct login (faster)
- More secure
- Token-based authentication

---

## **Method 2: UID + Password** (Default)

### Step 1: Edit `config.json`
```json
{
  "login_method": "uid_password",
  "direct_token": {
    "open_id": "YOUR_OPEN_ID_HERE",
    "access_token": "YOUR_ACCESS_TOKEN_HERE"
  },
  "uid_password": {
    "uid": "YOUR_UID_HERE",
    "password": "YOUR_PASSWORD_HERE"
  }
}
```

### Step 2: Run Bot
```bash
python TcPBoT-PARAHEX.py
```

**⚠️ Note:** This method uses Garena OAuth API to get tokens first.

---

## 🔧 Configuration Options:

| Field | Description | Example |
|-------|-------------|---------|
| `login_method` | Choose login type | `"direct_token"` or `"uid_password"` |
| `open_id` | Garena Open ID | `"1234567890"` |
| `access_token` | Garena Access Token | `"eyJhbGci..."` |
| `uid` | Free Fire UID | `"4434729116"` |
| `password` | Account Password | `"YOUR_PASSWORD"` |

---

## 📝 How to Get OpenID & Access Token:

### Method A: Using Packet Capture
1. Install **HTTP Toolkit** or **Charles Proxy**
2. Login to Free Fire
3. Capture the OAuth request to `connect.garena.com`
4. Extract `open_id` and `access_token` from response

### Method B: Using Browser DevTools
1. Open Garena website
2. Login to your account
3. Open DevTools (F12)
4. Go to Network tab
5. Look for OAuth requests
6. Copy `open_id` and `access_token`

### Method C: Using API (Programmatic)
```python
import requests

url = "https://100067.connect.garena.com/oauth/guest/token/grant"
data = {
    "uid": "YOUR_UID",
    "password": "YOUR_PASSWORD",
    "response_type": "token",
    "client_type": "2",
    "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
    "client_id": "100067"
}

response = requests.post(url, data=data)
result = response.json()

print("OpenID:", result.get("open_id"))
print("Access Token:", result.get("access_token"))
```

---

## 🚀 Quick Start:

### For Direct Token Login:
```bash
# 1. Edit config.json with your tokens
# 2. Run bot
python TcPBoT-PARAHEX.py
```

### For UID+Password Login:
```bash
# 1. Set login_method to "uid_password" in config.json
# 2. Add your UID and password
# 3. Run bot
python TcPBoT-PARAHEX.py
```

---

## ⚠️ Important Notes:

1. **Token Expiry**: Access tokens expire after ~7 hours. Bot will auto-refresh.
2. **Security**: Never share your `config.json` file publicly!
3. **Backup**: Keep a backup of your tokens
4. **Region**: Make sure your account region matches bot settings

---

## 🐛 Troubleshooting:

### Error: "Invalid tokens in config.json"
- Check if `open_id` and `access_token` are correct
- Make sure you replaced `"YOUR_OPEN_ID_HERE"` with actual values

### Error: "config.json not found"
- Create `config.json` in the same folder as bot
- Copy the template from above

### Error: "Token ExpiRed"
- Bot will auto-restart and refresh token
- If using direct token, get a new token

---

## 📞 Support:

- Telegram: @RedZedKing
- Developer: PARAHEX Team

---

**Made with ❤️ by RedZed**
