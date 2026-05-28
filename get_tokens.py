#!/usr/bin/env python3
"""
Free Fire Token Extractor
Get OpenID and Access Token from UID + Password

Project by: Delta Bhai YT
Developed by: RedZed (PARAHEX Team)
"""

import requests
import json

def get_tokens(uid, password):
    """
    Extract OpenID and Access Token from Garena OAuth
    
    Args:
        uid (str): Free Fire UID
        password (str): Account Password
    
    Returns:
        tuple: (open_id, access_token) or (None, None) if failed
    """
    url = "https://100067.connect.garena.com/oauth/guest/token/grant"
    
    headers = {
        "Host": "100067.connect.garena.com",
        "User-Agent": "GarenaMSDK/5.5.2P3(SM-A125F;Android 11;en-US;USA;)",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "close"
    }
    
    data = {
        "uid": uid,
        "password": password,
        "response_type": "token",
        "client_type": "2",
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_id": "100067"
    }
    
    try:
        print(f"\n[+] Requesting tokens for UID: {uid}...")
        response = requests.post(url, headers=headers, data=data, timeout=10)
        
        if response.status_code != 200:
            print(f"[!] Error: HTTP {response.status_code}")
            print(f"[!] Response: {response.text}")
            return None, None
        
        result = response.json()
        
        open_id = result.get("open_id")
        access_token = result.get("access_token")
        
        if open_id and access_token:
            print(f"[✓] Successfully extracted tokens!")
            return open_id, access_token
        else:
            print(f"[!] Failed to extract tokens")
            print(f"[!] Response: {result}")
            return None, None
            
    except requests.exceptions.RequestException as e:
        print(f"[!] Network Error: {e}")
        return None, None
    except json.JSONDecodeError:
        print(f"[!] Invalid JSON response")
        return None, None


def save_to_config(open_id, access_token):
    """Save tokens to config.json"""
    config = {
        "login_method": "direct_token",
        "direct_token": {
            "open_id": open_id,
            "access_token": access_token
        },
        "uid_password": {
            "uid": "4434729116",
            "password": "DELTA_7OK53_BY_KALLU_CODEX_MK2A9"
        }
    }
    
    try:
        with open("config.json", "w") as f:
            json.dump(config, f, indent=2)
        print(f"\n[✓] Tokens saved to config.json")
        return True
    except Exception as e:
        print(f"[!] Failed to save config: {e}")
        return False


def main():
    print("=" * 60)
    print("  Free Fire Token Extractor")
    print("  Developer: RedZed PARAHEX")
    print("=" * 60)
    
    # Get user input
    uid = input("\n[?] Enter your Free Fire UID: ").strip()
    password = input("[?] Enter your Password: ").strip()
    
    if not uid or not password:
        print("[!] UID and Password cannot be empty!")
        return
    
    # Extract tokens
    open_id, access_token = get_tokens(uid, password)
    
    if open_id and access_token:
        print("\n" + "=" * 60)
        print("  Extracted Tokens:")
        print("=" * 60)
        print(f"\nOpenID: {open_id}")
        print(f"\nAccess Token: {access_token[:50]}...")
        print("\n" + "=" * 60)
        
        # Ask to save
        save = input("\n[?] Save to config.json? (y/n): ").strip().lower()
        
        if save == 'y':
            if save_to_config(open_id, access_token):
                print("\n[✓] Done! You can now run the bot with:")
                print("    python TcPBoT-PARAHEX.py")
        else:
            print("\n[i] Tokens not saved. Copy them manually to config.json")
    else:
        print("\n[!] Failed to extract tokens. Please check your credentials.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Interrupted by user")
    except Exception as e:
        print(f"\n[!] Unexpected error: {e}")
