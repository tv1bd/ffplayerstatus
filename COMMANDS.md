# 🎮 Free Fire Bot - Complete Command Guide

**Project by:** Delta Bhai YT  
**Developed & Maintained by:** RedZed (PARAHEX Team)

## 📋 Table of Contents
1. [Login Methods](#login-methods)
2. [Room Commands](#room-commands)
3. [Player Status Commands](#player-status-commands)
4. [Emote Commands](#emote-commands)
5. [Squad Commands](#squad-commands)
6. [Advanced Commands](#advanced-commands)
7. [Greeting Commands](#greeting-commands)

---

## 🔐 Login Methods

### Method 1: UID + Password (Default)
```python
Uid , Pw = '4434729116','DELTA_7OK53_BY_KALLU_CODEX_MK2A9'
open_id , access_token = await GeNeRaTeAccEss(Uid , Pw)
```

### Method 2: Direct OpenID + Access Token
```python
await client.MaiiiinE(
    use_direct_token=True,
    direct_open_id="YOUR_OPEN_ID_HERE",
    direct_access_token="YOUR_ACCESS_TOKEN_HERE"
)
```

**How to get OpenID & Access Token:**
1. Login to Free Fire via Garena OAuth
2. Capture the response from: `https://100067.connect.garena.com/oauth/guest/token/grant`
3. Extract `open_id` and `access_token` from JSON response

---

## 🏠 Room Commands

### `/room <UID> <password>`
**Description:** Join a specific room  
**Example:** `/room 123456789 1234`  
**Usage:** Send in chat to join a room

### `/leave`
**Description:** Leave current room  
**Example:** `/leave`  
**Usage:** Send in chat to exit room

---

## 📊 Player Status Commands

### `/status <UID>`
**Description:** Check any player's real-time status  
**Example:** `/status 123456789`  
**Shows:**
- Player Status: SOLO / INSQUAD / INGAME / MATCHMAKING / IN ROOM / OFFLINE
- Game Mode: BR RANK, CS RANK, TRAINING, BERMUDA, CLASH SQUAD, etc.
- Squad Info: Owner UID, member count
- Game Duration: How long they've been playing

**Special:** Use `***` as placeholder for `106`  
**Example:** `/status 14***268919` → `/status 14106268919`

---

## 🎭 Emote Commands

### `@a <UID1> <UID2> <UID3> <UID4> <UID5> <EMOTE_ID>`
**Description:** Send emote to multiple players (Squad only!)  
**Example:** `@a 123456789 987654321 555555555 909000001`  
**Note:** 
- Last number = Emote ID
- Maximum 5 players at once
- Only works in Squad chat
- If used in private chat, bot will reply "Only In Squad!"

**Popular Emote IDs:**
- `909000001` - Default emote
- `123456789` - Custom emote (example)

---

## 🤝 Squad Commands

### `/x/<CODE>`
**Description:** Join squad using squad code  
**Example:** `/x/ABC123`  
**Usage:** Send squad code to bot in private chat

### `/inv <UID>`
**Description:** Send squad invitation to a player  
**Example:** `/inv 123456789`  
**Usage:** Bot will send squad invite to specified UID

### `/s5`
**Description:** Squad operations (auto invite system)  
**Usage:** Use in private chat only  
**Effect:** Bot will:
1. Send message "Accept My Inv Fast"
2. Open squad
3. Change squad settings
4. Send invitation
5. Exit after 3 seconds

---

## ⚡ Advanced Commands

### `/kick`
**Description:** Lag/kick system (packet flooding)  
**Warning:** Sends 2111 packets to create server lag  
**Effect:** May cause temporary lag or kick players  
**Usage:** Use with caution!

### `/mq`
**Description:** Clan request spam  
**Effect:** Sends 100 clan join requests rapidly  
**Usage:** For testing purposes only

### `/s`
**Description:** Ghost mode / Special function  
**Effect:** Activates hidden feature (FS function)  
**Usage:** Send `/s` in chat

---

## 💬 Greeting Commands

### `hi` / `hello` / `fin` / `fen` / `wach` / `slm` / `cc` / `salam`
**Description:** Bot will respond with greeting  
**Response:** 
```
Hello Im Dev RedZed
Telegram: @RedZedKing
```

---

## 🤖 Auto Features

### Auto Squad Management
- **Auto Accept/Refuse Invites:** Bot automatically handles squad invitations
- **Auto Counter Invite:** When refusing, bot sends invite back
- **Auto Join Squad:** Accepts squad invites and joins automatically

### Auto Chat Features
- **Welcome Message:** Sends welcome when joining squad
- **Clan Chat Auto-Join:** If bot account is in clan, auto-joins clan chat
- **Colored Messages:** All messages have random color formatting

### Auto Status Tracking
- **Real-time Monitoring:** Continuously tracks player status
- **Room Detection:** Automatically detects when player enters room
- **Squad Detection:** Tracks squad members and owner

---

## 📝 Command Usage Examples

### Example 1: Check Friend Status
```
You: /status 123456789
Bot: [FFFF00]INSQUAD (2/4)
     - SQUAD OWNER: 987🗿654🗿321
     - [00FF00]SELECTED [FFFFFF]: BERMUDA
```

### Example 2: Join Room
```
You: /room 555555555 1234
Bot: *Joins room*
Bot: [B][00FF00]- PLAYER IS IN ROOM!
     - Room Name: Pro Room
     - Players: 8/12
     - Mode: CLASH SQUAD
```

### Example 3: Send Emote to Squad
```
You: @a 111111111 222222222 333333333 909000001
Bot: [B][C][FF0000]
     ACTIVE Target -> 111🗿111🗿111
     *Sends emote to all 3 players*
```

---

## 🔧 Configuration

### Change Bot Account
Edit line 621 in `TcPBoT-PARAHEX.py`:
```python
Uid , Pw = 'YOUR_UID','YOUR_PASSWORD'
```

### Use Direct Token
Modify the `StarTinG()` function call:
```python
await client.MaiiiinE(
    use_direct_token=True,
    direct_open_id="your_open_id",
    direct_access_token="your_access_token"
)
```

---

## ⚠️ Important Notes

1. **Squad Commands:** Most emote/squad commands only work in squad chat
2. **Rate Limiting:** Don't spam commands too fast
3. **Token Expiry:** Bot auto-refreshes token every 7 hours
4. **Reconnection:** Bot automatically reconnects if connection drops
5. **Encryption:** All packets are AES-CBC encrypted
6. **Region:** Bot works in all regions (BD, IND, ME, etc.)

---

## 🆘 Troubleshooting

### Bot Not Responding
- Check if bot is online (see console output)
- Verify you're in squad chat for squad commands
- Check command syntax

### Login Failed
- Verify UID and password are correct
- Check if account is banned
- Ensure account is registered in Free Fire

### Commands Not Working
- Make sure you're using correct command format
- Check if you have permission (squad member, etc.)
- Verify bot has stable connection

---

## 👨‍💻 Developer Info

**Developer:** RedZed (PARAHEX Team)  
**Telegram:** @RedZedKing  
**Version:** OB53 Compatible  
**Protocol:** TCP + Protobuf + AES Encryption

---

## 📞 Support

For issues or questions:
- Telegram: @RedZedKing
- Check console output for error messages
- Verify all dependencies are installed: `pip install -r requirements.txt`
