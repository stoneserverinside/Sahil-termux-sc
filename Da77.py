# ===== Standard Library =====
import os
import sys
import time
import json
import re
import uuid
import io
import struct
import base64
import random
import string
import signal
import subprocess
import hashlib
import marshal
import zlib
from datetime import datetime
from urllib.parse import (
    urlparse,
    parse_qs,
    unquote,
    quote
)

# ===== Third-Party Libraries =====
import requests
import urllib3
import pyotp
import pyfiglet

from colorama import Fore, Back, Style, init

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import box

from Crypto.Cipher import AES, PKCS1_v1_5
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
console = Console()

# Initialize Colorama
init(autoreset=True)

# Enable Bold Font in Terminal
os.system("echo -e '\033[1m'")
#save file
SAVE_DIR = "/sdcard/EncryptedFiles"

# Color Variables
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"

# Unicode Symbols
BULLET = "•"
ARROW = "▶"

# Fixed Color Theme
PRIMARY_COLOR = Fore.CYAN     # Primary theme color
INPUT_COLOR = Fore.YELLOW     # Input prompt color
LINE_COLOR = Fore.MAGENTA     # Stylish line color
ERROR_COLOR = Fore.RED        # Error or alert messages
SUCCESS_COLOR = Fore.GREEN    # Success messages or confirmations
WHITE_COLOR= Fore.WHITE
# Fake User-Agent List
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Linux; Android 10; SM-G973F/537.36 (KHTML, like Gecko) Chrome/89.0.4389.72 Mobile Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Safari/537.36"
]

# ✅ Proxy System (Disabled by Default)
ENABLE_PROXY = False  # Change to True to Enable Proxy System
PROXIES = [
    # Example: "http://username:password@proxy_ip:port",
    # Example: "http://proxy_ip:port",
]

# Function to Get Random Proxy
def get_random_proxy():
    if ENABLE_PROXY and PROXIES:
        return {"http": random.choice(PROXIES), "https": random.choice(PROXIES)}
    return None  # Return None if proxy is disabled
    
# GitHub approval list (Change this URL)
GITHUB_APPROVAL_URL = "https://github.com/Darkstar-xd/Termux-Loader-Approval/blob/main/Approval.txt"

# Function to generate unique key
def get_unique_id():
    try:
        unique_str = str(os.getuid()) + os.getlogin() if os.name != 'nt' else str(os.getlogin())
        return hashlib.sha256(unique_str.encode()).hexdigest()
    except Exception as e:
        print(f'Error generating unique ID: {e}')
        exit(1)

# Function to check approval
def check_permission(unique_key):
    approved = True # To ensure that approval check only happens once
    approval_requested = False  # To check if approval has been requested already
    
    while not approved:
        try:
            response = requests.get(GITHUB_APPROVAL_URL)
            if response.status_code == 200:
                data = response.text
                if unique_key in data:
                    print(Style.BRIGHT + Fore.GREEN + "[✓] Your Approval successful.")
                    approved = True  # Exit loop once approved
                else:
                    if not approval_requested:  # Check if we have already requested approval
                        print(Style.BRIGHT + Fore.GREEN + "[•] Waiting For Approval...")  # Display the waiting message once
                        print_stylish_line()
                        approval_requested = True
                        send_approval_request(unique_key)  # Send approval request if not yet sent
                    time.sleep(5)  # Delay for a short while before rechecking
            else:
                print(f"[✘] Failed to fetch approval list. Status Code: {response.status_code}")
                time.sleep(10)
        except Exception as e:
            print(f"[✘] Error checking approval: {e}")
            time.sleep(10)

# Function to send approval request via WhatsApp
def send_approval_request(unique_key):
    try:
        message = f'Hello Sahīīl Sīīr! Please Approve My Token: {unique_key}'
        os.system(f'am start https://wa.me/+9057623371?text={quote(message)} >/dev/null 2>&1')        
        # No print statement here, it won't show in the terminal
    except Exception as e:
        print(Style.BRIGHT + Fore.RED + f'Error sending approval request: {e}')
        exit(1)
# Centralized function to print bold text
def print_bold(text, delay=0.1):
    """Prints text in bold with a typing effect"""
    console.print(text, style="bold", end='', flush=True)
    time.sleep(delay)
    print()  # Add a newline after the text
    
def banner():
    # Clear screen
    os.system("clear" if os.name == "posix" else "cls")

    # Generate ASCII text
    try:
        text = pyfiglet.figlet_format("THE DARK", font="epic")
    except:
        text = pyfiglet.figlet_format("THE DARK", font="epic")

    # Color palette
    colors = [
        Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN,
        Fore.LIGHTRED_EX, Fore.LIGHTGREEN_EX, Fore.LIGHTYELLOW_EX,
        Fore.LIGHTBLUE_EX, Fore.LIGHTMAGENTA_EX, Fore.LIGHTCYAN_EX
    ]

    # Print each character with random color and immediate reset
    for line in text.splitlines():
        for ch in line:
            if ch.strip() == "":
                print(" ", end="")
            else:
                color = random.choice(colors)
                print(Style.BRIGHT + color + ch + Style.RESET_ALL, end="")
        print()  # new line
        time.sleep(0.02)  # op

# ANSI Colors
RESET = "\033[0m"
RED = "\033[1;31m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
BLUE = "\033[1;34m"
MAGENTA = "\033[1;35m"
CYAN = "\033[1;36m"
WHITE = "\033[1;37m"

# Unicode Bold Text Converter
def bold_unicode(text):
    normal = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    bold = "𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇𝟬𝟭𝟮𝟯𝟰𝟱𝟲𝟯𝟴𝟵"
    return ''.join(bold[normal.index(c)] if c in normal else c for c in text)

# Developer Info Box
def print_developer_info():
    print(
        f"{Style.BRIGHT}{CYAN}┏━━━━━━━━━━━━━━━━━━━━━━━━ < {bold_unicode('Developer Info')} > ━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        f"{Style.BRIGHT}{RED}┃ {bold_unicode('[•] Developer')}  ▶  {GREEN}{bold_unicode('SahiiL  '):<28}                    ┃\n"
        f"{Style.BRIGHT}{GREEN}┃ [•] {bold_unicode('Facebook')}   ▶  {RED}{bold_unicode('Thew Hitler'):<28}                    ┃\n"
        f"{Style.BRIGHT}{YELLOW}┃ [•] {bold_unicode('Giithub')}    ▶  {BLUE}{bold_unicode('Darkstar xd'):<28}                    ┃\n"
        f"{Style.BRIGHT}{BLUE}┃ [•] {bold_unicode('Team ')}      ▶  {YELLOW}{bold_unicode('Darkstar '):<28}                    ┃\n"
        f"{Style.BRIGHT}{CYAN}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{RESET}"
    )

# Tool Info Box
def print_tool_info():
    print(
        f"{Style.BRIGHT}{CYAN}┏━━━━━━━━━━━━━━━━━━━━━━━━━━ < {bold_unicode('Tool Info')} > ━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        f"{Style.BRIGHT}{BLUE}┃ [•] {bold_unicode('Tool Type')}  ▶  {YELLOW}{bold_unicode('Termux Post Convo'):<26}                      ┃\n"
        f"{Style.BRIGHT}{GREEN}┃ [•] {bold_unicode('Version')}    ▶  {BLUE}{bold_unicode('8.07.06'):<34}              ┃\n"
        f"{Style.BRIGHT}{YELLOW}┃ [•] {bold_unicode('Updates')}    ▶  {MAGENTA}{bold_unicode('Last Update On 29/Dec/2025'):<34}              ┃\n"
        f"{Style.BRIGHT}{CYAN}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{RESET}"
    )
{Style.BRIGHT}

def print_subscription_info():
    print(
        f"{Style.BRIGHT}{CYAN}╭━━━━━━━━━━━━━━━━━━━━━━ < {bold_unicode('Subscription Info')} > ━━━━━━━━━━━━━━━━━━━━━━╮\n"
        f"{Style.BRIGHT}{RED}┃ [•] {bold_unicode('Access Type')}  ▶  {GREEN}{bold_unicode('Paid Tool'):<32}              ┃\n"
        f"{Style.BRIGHT}{GREEN}┃ [•] {bold_unicode('Monthly Plan')} ▶  {YELLOW}{bold_unicode('150 Rs / Month'):<32}              ┃\n"
        f"{Style.BRIGHT}{YELLOW}┃ [•] {bold_unicode('Yearly Plan')}  ▶  {MAGENTA}{bold_unicode('1500 Rs / Year'):<32}              ┃\n"
        f"{Style.BRIGHT}{CYAN}╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯{RESET}"
    )
    
# IP Info Box
def print_ip_info():
    try:
        res = requests.get("https://ipinfo.io/json", timeout=3)
        data = res.json()
        ip = bold_unicode(data.get("ip", "Unknown"))
        country = bold_unicode(data.get("country", "Unknown"))
        region = bold_unicode(data.get("region", "Unknown"))
        city = bold_unicode(data.get("city", "Unknown"))
    except:
        ip = country = region = city = bold_unicode("Unknown")

    print(
        f"{Style.BRIGHT}{GREEN}┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━ < {bold_unicode('IP Info')} > ━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        f"{GREEN}┃ [•] {bold_unicode('Country')}    ▶  {country:<34}              ┃\n"
        f"{GREEN}┃ [•] {bold_unicode('State')}      ▶  {region:<34}              ┃\n"
        f"{GREEN}┃ [•] {bold_unicode('City')}       ▶  {city:<34}              ┃\n"
        f"{GREEN}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{RESET}"
    )

# Date & Time Info Box
def print_time_info():
    now = datetime.now()
    date = bold_unicode(now.strftime("%Y-%m-%d"))
    time = bold_unicode(now.strftime("%I:%M:%S %p"))  # 12-hour format with AM/PM

    print(
        f"{Style.BRIGHT}{CYAN}┏━━━━━━━━━━━━━━━━━━━━━━━━━━ < {bold_unicode('Today Time')} > ━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        f"{RED}┃ [•] {bold_unicode('Time Now')}   ▶  {time:<34}              ┃\n"
        f"{YELLOW}┃ [•] {bold_unicode('Today Date')} ▶  {date:<34}              ┃\n"
        f"{CYAN}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{RESET}"
    )

# Master Function – Manual Call Will Print All Boxes
def display_boxes():
    print_developer_info()
    print_tool_info()
    print_time_info()      # <- Added here
    print_subscription_info()
    print_ip_info()

# Function to print a stylish glowing line
def print_stylish_line():
    print(Style.BRIGHT + Fore.CYAN + "━" * 69 + Style.RESET_ALL)

# Function to check the password
def check_password():
    password = "DARKSTAR_X"  # Replace with your desired password
    attempts = 3  # Number of allowed attempts

    while attempts > 0:
        print_stylish_line() 
        entered_password = input(Style.BRIGHT + Fore.YELLOW + "[•] ENTER PASSWORD ▶ ")
        if entered_password == password:
            print(Style.BRIGHT + Fore.GREEN + "[✓] Password correct! Proceeding...")
            print_stylish_line()
            return True
        else:
            attempts -= 1
            print(Style.BRIGHT + Fore.RED + f"[✗] Incorrect password! You have {attempts} attempts left.")
            print_stylish_line()  # Print stylish line after wrong password attempt

    print(Style.BRIGHT + Fore.RED + "[✗] Too many incorrect attempts. Exiting")
    print_stylish_line()  # Print final stylish line before exiting
    sys.exit(1)

# Menu option 
def show_menu():
    print(Style.BRIGHT + Fore.CYAN + "╭─━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" < MENU > ") + "━━━━━━━━━━━━━━━━━━━━━━━━━━━─╮")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN+ "[01]"  + bold_unicode(" Encryptor").ljust(62) + Fore.MAGENTA+ "┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[02]"  + bold_unicode(" Check Token").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[03]"  + bold_unicode(" Check Cookies").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[04]"  + bold_unicode(" Fetch Gc UID").ljust(62) + Fore.MAGENTA + "┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[05]"  + bold_unicode(" Get Page Token").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[06]"  + bold_unicode(" Run Post Loader").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[07]"  + bold_unicode(" Run Convo Loader").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[08]"  + bold_unicode(" Cookies Post Loader").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[09]"  + bold_unicode(" Get EAAD6 Token (via Cookies)").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[10]"  + bold_unicode(" Get Eaad Token By Cookies (Normal Token)").ljust(62) + Fore.MAGENTA +"┃")        
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[11]" + bold_unicode(" Get EAABwz Token By Cookies (facebook ipad token)").ljust(62) + Fore.MAGENTA +"┃")  
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[12]" + bold_unicode(" Get EAAAU Token By Facebook Login (Without Approval I'd)").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[13]"  + bold_unicode(" Get EAAD6 Token + Cookies By Facebook Login (USING 2FA)").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.GREEN +"[14]" + bold_unicode(" Run Post Loader Using Page Id Token (Adwanced Post Loader)").ljust(62) + Fore.MAGENTA +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.RED + "[15]"  + bold_unicode(" EXIT").ljust(62) + Fore.MAGENTA + "┃")
    print(Style.BRIGHT + Fore.CYAN + "╰─━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━─╯"+ Style.RESET_ALL)
    print_stylish_line()
    choice = input(Style.BRIGHT + INPUT_COLOR + "[?] 𝗖𝗵𝗼𝗼𝘀𝗲 𝗔𝗻 𝗢𝗽𝘁𝗶𝗼𝗻 ▶ ")
    print_stylish_line()

    if choice == '1':
        Enc()
    elif choice == '2':
        token_checker()
    elif choice == '3':
    	cookies_checker_menu()
    elif choice == '4':
        fetch_gc_info()  
    elif choice == '5':
        extract_page_tokens()
    elif choice == '6':
        start_loader()    
    elif choice == '7':    
         start_convo()
    elif choice == '8':        
         Wall()
    elif choice == '9':        
         run_token_generator()
    elif choice == '10':
    	eaad_via_cookie()    
    elif choice == '11':        
         insta_token()
    elif choice == '12':
        login_token_menu()    
    elif choice == '13':
    	Token_by_2fa()
    elif choice == '14':
        comment_by_page()
        
    elif choice == '15':
        print(Style.BRIGHT + Fore.RED + "Exiting... Goodbye!")
        exit()
    else:
        print(Style.BRIGHT + Fore.RED + "Invalid choice, try again.")
        show_menu()

# Token Checker function
def token_checker():
    print(Style.BRIGHT +  Fore.GREEN + "[+] Enter the path to your token file ")
    token_file = input(Style.BRIGHT + INPUT_COLOR + "[•] Token File Path ▶ ")
    
    print(Style.BRIGHT + Fore.GREEN + "[•] Validating tokens...")
    valid_tokens, invalid_tokens = validate_tokens(token_file)

    if valid_tokens:
        print(Style.BRIGHT + Fore.GREEN + f"[✓] Valid Tokens:")
        for idx, token, name in valid_tokens:
            print(Style.BRIGHT + Fore.GREEN + f"[✓] Token {idx} ▶ {name}")
        print_stylish_line()

    if invalid_tokens:
        print(Style.BRIGHT + Fore.RED + f"[✗] Invalid Tokens ▶ {', '.join(map(str, invalid_tokens))}")
        print_stylish_line()

    print(Style.BRIGHT + Fore.CYAN + "[✓] Token validation completed.")
    print_stylish_line()
    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to continue ")  
    clear_screen()
    
    banner()
    
    # Print Developer Info & IP Address Info in Cyan Box
    display_boxes()
    print_stylish_line()
    print_stylish_line()    
 
    # Show menu after passing all checks
    show_menu()

# Validate Tokens
def validate_tokens(token_file):
    valid_tokens = []
    invalid_tokens = []

    try:
        with open(token_file, "r") as file:
            tokens = file.readlines()

        for idx, token in enumerate(tokens, start=1):
            token = token.strip()
            url = "https://graph.facebook.com/v19.0/me"
            headers = {
                "Authorization": f"Bearer {token}",
                "User-Agent": random.choice(USER_AGENTS)
            }

            proxy = get_random_proxy()
            response = requests.get(url, headers=headers, proxies=proxy)
            data = response.json()

            if "name" in data:
                valid_tokens.append((idx, token, data["name"]))
                print(Style.BRIGHT + Fore.GREEN + f"[✓] Token {idx} ▶ {data['name']} (Valid)")
                print_stylish_line()
            else:
                invalid_tokens.append(idx)
                print(Style.BRIGHT + Fore.RED + f"[✗] Token {idx} ▶ Invalid")
                print_stylish_line()

    except Exception as e:
        print(Style.BRIGHT + Fore.RED + "[✗] Error ▶ Unable to validate tokens")

    return valid_tokens, invalid_tokens

def fetch_gc_info():
    try:
        # Define colors at the top so they're always accessible
        green_color = "\033[1;32m"
        blue_color = "\033[1;34m"
        reset_color = "\033[0m"
        border_color = "\033[1;36m"
        red_color = "\033[1;31m"
        success_color = "\033[1;33m"

        # User input for token
        access_token = input(Style.BRIGHT + SUCCESS_COLOR + "[•] Enter your Facebook access token ▶ ")

        # API to get the user's account name
        account_url = "https://graph.facebook.com/v17.0/me"
        params = {"access_token": access_token, "fields": "name"}
        account_response = requests.get(account_url, params=params)

        if account_response.status_code != 200:
            print_stylish_line()
            print(f"{red_color}[✗] Invalid or expired token!{reset_color}")
            print_stylish_line()
            input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to return to menu ")
            clear_screen()
            banner()
            display_boxes()
            print_stylish_line()
            print_stylish_line()
            show_menu()
            return

        account_data = account_response.json()
        account_name = account_data.get("name", "Unknown Account")

        # API to get list of group chats
        url = "https://graph.facebook.com/v17.0/me/conversations"
        params = {"access_token": access_token, "fields": "id,name"}
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        # Function to fetch GC name if missing
        def get_group_name(group_id, token):
            try:
                group_url = f"https://graph.facebook.com/v17.0/{group_id}"
                params = {"access_token": token, "fields": "name"}
                res = requests.get(group_url, params=params)
                res.raise_for_status()
                return res.json().get("name", f"Group {group_id}")
            except requests.exceptions.RequestException:
                return f"Group {group_id}"

        # Start of process
        print_stylish_line()
        print(f"{border_color} {green_color}{'[✓] Account Name      ▶':<30} {account_name:<50}{reset_color}")
        print_stylish_line()

        if "data" in data:
            total_groups = len(data['data'])
            print(f"{border_color} {green_color}{'[✓] Total Group Chats ▶':<30} {total_groups}{reset_color}")
            print_stylish_line()

            for idx, chat in enumerate(data["data"], 1):
                chat_id = chat["id"].replace("t_", "")
                chat_name = chat.get("name", get_group_name(chat_id, access_token))
                print(f"{border_color}{idx}. {blue_color}{chat_name:<40}{reset_color}")
                print(f"   {green_color}UID: {chat_id:<30}{reset_color}")
                print_stylish_line()

            print(f"{border_color}[✓] Process Completed{reset_color}")
            print_stylish_line()
        else:
            print(f"{red_color}[✗] Failed to fetch group chat details. Check your token.{reset_color}")
            print_stylish_line()

    except requests.exceptions.RequestException as e:
        print_stylish_line()
        print(f"{red_color}[✗] Error▶ {e}{reset_color}")
        print_stylish_line()

    except Exception as e:
        print_stylish_line()
        print(f"{red_color}[✗] Unexpected error▶ {e}{reset_color}")
        print_stylish_line()

    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to continue ")
    clear_screen()
    banner()
    display_boxes()
    print_stylish_line()
    print_stylish_line()
    show_menu()
    
# Helper function to go back to menu
def go_back_to_menu():
    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to return to menu ")
    clear_screen()
    banner()
    display_boxes()
    print_stylish_line()
    print_stylish_line()
    show_menu()

# Function to fetch user details
def get_user_details(token):
    url = f"https://graph.facebook.com/v18.0/me?fields=id,name&access_token={token}"
    response = requests.get(url).json()
    return response

# Function to fetch managed pages & tokens
def get_page_tokens(token):
    url = f"https://graph.facebook.com/v18.0/me/accounts?access_token={token}"
    response = requests.get(url).json()
    return response

def extract_page_tokens():
    user_token = input(Style.BRIGHT + Fore.GREEN + "[•] Enter Your Facebook Token ▶ ").strip()
    print_stylish_line()
    print(Style.BRIGHT + Fore.BLUE + f"[•] Fetching User Details  ")
    print_stylish_line()

    user_details = get_user_details(user_token)
    if "error" in user_details:
        print(Style.BRIGHT + Fore.RED + f"[✗] Error ▶ {user_details['error']['message']}\n")
        print_stylish_line()
        return go_back_to_menu()

    user_name = user_details.get("name", "N/A")
    user_id = user_details.get("id", "N/A")
    print(Style.BRIGHT + Fore.GREEN + f"[✓] User Name ▶ {user_name}")
    print(Style.BRIGHT + Fore.GREEN + f"[✓] User ID   ▶ {user_id}")
    print_stylish_line()
    print(Style.BRIGHT + Fore.MAGENTA + f"[•] Fetching Managed Pages  ")
    print_stylish_line()
    
    pages_data = get_page_tokens(user_token)

    if "error" in pages_data:
        print(Style.BRIGHT + Fore.RED + f"[✗] Error Fetching Pages ▶ {pages_data['error']['message']}")
        print_stylish_line()
        return go_back_to_menu()

    if not ("data" in pages_data and pages_data["data"]):
        print(Style.BRIGHT + Fore.RED + "[✗] No managed pages found for this user.")
        print_stylish_line()
        return go_back_to_menu()

    # === Save directly in Internal Storage (/sdcard/) ===
    folder_name = "/sdcard/Page Tokens"
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

    while True:
        file_name = input(Style.BRIGHT + Fore.YELLOW + "[•] Enter file name to save tokens (without extension) ▶ ").strip()
        file_path = os.path.join(folder_name, f"{file_name}.txt")

        if os.path.exists(file_path):
            print(Style.BRIGHT + Fore.RED + f"[✗] File '{file_name}.txt' already exists. Please choose another name.")
        else:
            break

    # === Write only tokens line by line ===
    with open(file_path, "w", encoding="utf-8") as f:
        for i, page in enumerate(pages_data["data"], start=1):
            f.write(page['access_token'] + "\n")

            # Print on console also
            print(Style.BRIGHT + Fore.GREEN + f"[✓] Page {i}  ▶ {page['name']}")
            print(Style.BRIGHT + Fore.YELLOW + f"[✓] Page ID ▶ {page['id']}")
            print(Style.BRIGHT + Fore.MAGENTA + f"[✓] Token Saved ▶ {page['access_token']}")
            print_stylish_line()

            if i < len(pages_data["data"]):
                print(Style.BRIGHT + Fore.CYAN + "[•] Waiting 5 seconds before next page...")
                time.sleep(5)

    print(Style.BRIGHT + Fore.GREEN + f"[✓] All tokens saved successfully in ▶ {file_path}")
    print_stylish_line()

    input(Style.BRIGHT + Fore.GREEN + "[✔] Press Enter to return to menu ")  
    clear_screen()
    banner()
    display_boxes()
    print_stylish_line()
    print_stylish_line()
    show_menu()
    
def make_folder():
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)

def encrypt_base64(code):
    encoded = base64.b64encode(code.encode())
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"# Encrypted by Sahil Khan\n"
        f"# Method: Base64\n"
        f"# Encrypted on: {now}\n"
        "import base64\n"
        f"exec(base64.b64decode({repr(encoded)}).decode())"
    )

def encrypt_marshal(code):
    compiled = compile(code, "<string>", "exec")
    marshaled = marshal.dumps(compiled)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"# Encrypted by Sahil Khan\n"
        f"# Method: Marshal\n"
        f"# Encrypted on: {now}\n"
        "import marshal\n"
        f"exec(marshal.loads({repr(marshaled)}))"
    )

def encrypt_zlib(code):
    compressed = zlib.compress(code.encode())
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"# Encrypted by Sahil Khan\n"
        f"# Method: Zlib\n"
        f"# Encrypted on: {now}\n"
        "import zlib\n"
        f"exec(zlib.decompress({repr(compressed)}).decode())"
    )

def encrypt_all(code):
    compiled = compile(code, "<string>", "exec")
    marshaled = marshal.dumps(compiled)
    compressed = zlib.compress(marshaled)
    encoded = base64.b64encode(compressed)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"# Encrypted by Sahil Khan\n"
        f"# Method: Base64 + Zlib + Marshal\n"
        f"# Encrypted on: {now}\n"
        "import zlib, marshal, base64\n"
        f"exec(marshal.loads(zlib.decompress(base64.b64decode({repr(encoded)}))))"
    )

def get_path():
    path = input(Style.BRIGHT + Fore.YELLOW + "[+] Enter full path of .py file to encrypt ▶ ").strip()
    if not os.path.isfile(path):
        print_stylish_line()
        print(Fore.RED + Style.BRIGHT +  "[✗] File not found. Please enter a valid file path.")
        print_stylish_line()
        return None
    return path   

def save_file(original_path, encrypted_code, suffix):
    name = os.path.splitext(os.path.basename(original_path))[0]
    out_path = os.path.join(SAVE_DIR, f"{name}_{suffix}_encrypted.py")
    with open(out_path, "w") as f:
        f.write(encrypted_code)
    print_stylish_line()
    print(Style.BRIGHT + Fore.GREEN + f"[✓] File Encrypted Successfully!")
    print(Style.BRIGHT + Fore.GREEN + f"[•] Saved at ▶ {out_path}")
    print_stylish_line()

def print_stylish_line():
    print(Fore.CYAN + Style.BRIGHT + "━" * 69 + Style.RESET_ALL)

def Enc():
    make_folder()
    print(Style.BRIGHT + Fore.CYAN + "┏━━━━━━━━━━━━━━━━━━━━━━━━━━" + " < " + Fore.CYAN + "𝗘𝗡𝗖𝗥𝗬𝗣𝗧𝗢𝗥" + Fore.CYAN + " > " + "━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[1]"  + " 𝗕𝗮𝘀𝗲𝟲𝟰 𝗘𝗻𝗰𝗿𝘆𝗽𝘁𝗶𝗼𝗻".ljust(63) + Fore.BLUE +"┃")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN +"[2]"  + " 𝗠𝗮𝗿𝘀𝗵𝗮𝗹 𝗘𝗻𝗰𝗿𝘆𝗽𝘁𝗶𝗼𝗻".ljust(63) + Fore.YELLOW +"┃")
    print(Style.BRIGHT + Fore.RED + "┃ " + Style.BRIGHT + Fore.GREEN +"[3]"  + " 𝗭𝗹𝗶𝗯 𝗘𝗻𝗰𝗿𝘆𝗽𝘁𝗶𝗼𝗻".ljust(63) + Fore.GREEN +"┃")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.GREEN +"[4]"  + " 𝗔𝗹𝗹 (𝗕𝗮𝘀𝗲𝟲𝟰 + 𝗠𝗮𝗿𝘀𝗵𝗮𝗹 + 𝗭𝗹𝗶𝗯)".ljust(63) + Fore.MAGENTA + "┃")
    print(Style.BRIGHT + Fore.CYAN + "┃ " + Style.BRIGHT + Fore.GREEN +"[5]"  + " 𝗕𝗮𝗰𝗸 𝗧𝗼 𝗠𝗲𝗻𝘂".ljust(63) + Fore.CYAN +"┃")
    print(Style.BRIGHT + Fore.MAGENTA + "┃ " + Style.BRIGHT + Fore.RED +"[6]"  + " 𝗘𝘅𝗶𝘁".ljust(63) + Fore.RED + "┃")
    print(Style.BRIGHT + Fore.CYAN + "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"+ Style.RESET_ALL)
    print_stylish_line()

    while True:
        choice = input(Fore.YELLOW + Style.BRIGHT + "[?] Enter your choice ▶ ").strip()
        print_stylish_line()

        if choice == "6":
            print(Fore.MAGENTA + Style.BRIGHT + "\n👋 𝗘𝘅𝗶𝘁𝗶𝗻𝗴... 𝗦𝘁𝗮𝘆 𝗦𝗲𝗰𝘂𝗿𝗲 𝗗𝗲𝗮𝗿 𝗨𝘀𝗲𝗿!\n" + Style.RESET_ALL)
            sys.exit()
        elif choice == "5":
            back()
            return
        elif choice in ["1", "2", "3", "4"]:
            path = get_path()
            if not path:
                continue

            with open(path, "r") as f:
                code = f.read()

            if choice == "1":
                encrypted = encrypt_base64(code)
                save_file(path, encrypted, "base64")
            elif choice == "2":
                encrypted = encrypt_marshal(code)
                save_file(path, encrypted, "marshal")
            elif choice == "3":
                encrypted = encrypt_zlib(code)
                save_file(path, encrypted, "zlib")
            elif choice == "4":
                encrypted = encrypt_all(code)
                save_file(path, encrypted, "all")
        else:
            print(Fore.RED + Style.BRIGHT + "[✗] Invalid option. Try again." + Style.RESET_ALL)
            print_stylish_line()

def back():
    # Return to DARKSTAR Main Menu
    clear_screen()
    banner()
    display_boxes()
    print_stylish_line()
    print_stylish_line()
    show_menu()

#token generator 
class FacebookTokenGenerator:
    def __init__(self, app_id, client_id, cookie):
        self.app_id = app_id
        self.client_id = client_id
        self.cookie_raw = re.sub(r"\s+", "", cookie, flags=re.UNICODE)
        self.cookies = self._parse_cookies()

    def _parse_cookies(self):
        result = {}
        try:
            for i in self.cookie_raw.strip().split(';'):
                result.update({i.split('=')[0]: i.split('=')[1]})
            return result
        except:
            print_stylish_line()
            print(Style.BRIGHT + Fore.RED + "[✗] Cookie format error.")
            print_stylish_line()
            for i in self.cookie_raw.strip().split('; '):
                result.update({i.split('=')[0]: i.split('=')[1]})
            return result

    def GetToken(self):
        try:
            c_user = self.cookies.get("c_user")
            if not c_user:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] 'c_user' not found in cookie.")
                print_stylish_line()
                raise ValueError("c_user not found in cookie")

            headers_dtsg = {
                'authority': 'www.facebook.com',
                'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'accept-language': 'en-US,en;q=0.9',
                'cache-control': 'max-age=0',
                'dnt': '1',
                'dpr': '1.25',
                'sec-ch-ua': '"Chromium";v="117", "Not;A=Brand";v="8"',
                'sec-ch-ua-full-version-list': '"Chromium";v="117.0.5938.157", "Not;A=Brand";v="8.0.0.0"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-model': '""',
                'sec-ch-ua-platform': '"Windows"',
                'sec-ch-ua-platform-version': '"15.0.0"',
                'sec-fetch-dest': 'document',
                'sec-fetch-mode': 'navigate',
                'sec-fetch-site': 'same-origin',
                'sec-fetch-user': '?1',
                'upgrade-insecure-requests': '1',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
                'viewport-width': '1038',
            }
            params = {
                'redirect_uri': 'fbconnect://success',
                'scope': 'email,public_profile',
                'response_type': 'token,code',
                'client_id': self.client_id,
            }

            get_data = requests.get(
                "https://www.facebook.com/v2.3/dialog/oauth",
                params=params,
                cookies=self.cookies,
                headers=headers_dtsg
            ).text

            fb_dtsg_match = re.search('DTSGInitData",,{"token":"(.+?)"', get_data.replace('[]', ''))
            if not fb_dtsg_match:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] fb_dtsg token not found in HTML.")
                print_stylish_line()
                raise ValueError("fb_dtsg not found in response")

            fb_dtsg = fb_dtsg_match.group(1)

            headers_token = {
                'authority': 'www.facebook.com',
                'accept': '*/*',
                'accept-language': 'en-US,en;q=0.9',
                'content-type': 'application/x-www-form-urlencoded',
                'dnt': '1',
                'origin': 'https://www.facebook.com',
                'sec-ch-prefers-color-scheme': 'dark',
                'sec-ch-ua': '"Chromium";v="117", "Not;A=Brand";v="8"',
                'sec-ch-ua-full-version-list': '"Chromium";v="117.0.5938.157", "Not;A=Brand";v="8.0.0.0"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-model': '""',
                'sec-ch-ua-platform': '"Windows"',
                'sec-ch-ua-platform-version': '"15.0.0"',
                'sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors',
                'sec-fetch-site': 'same-origin',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
                'x-fb-friendly-name': 'useCometConsentPromptEndOfFlowBatchedMutation',
            }

            data = {
                'av': str(c_user),
                '__user': str(c_user),
                'fb_dtsg': fb_dtsg,
                'fb_api_caller_class': 'RelayModern',
                'fb_api_req_friendly_name': 'useCometConsentPromptEndOfFlowBatchedMutation',
                'variables': '{"input":{"client_mutation_id":"4","actor_id":"' + c_user + '","config_enum":"GDP_READ","device_id":null,"experience_id":"' + str(
                    uuid.uuid4()
                ) + '","extra_params_json":"{\\"app_id\\":\\"' + '' + self.client_id + '' + '\\",\\"display\\":\\"\\\\\\"popup\\\\\\"\\",\\"kid_directed_site\\":\\"false\\",\\"logger_id\\":\\"\\\\\\"' + str(
                    uuid.uuid4()
                ) + '\\\\\\"\\",\\"next\\":\\"\\\\\\"read\\\\\\"\\",\\"redirect_uri\\":\\"\\\\\\"https:\\\\\\\\\\\\/\\\\\\\\\\\\/www.facebook.com\\\\\\\\\\\\/connect\\\\\\\\\\\\/login_success.html\\\\\\"\\",\\"response_type\\":\\"\\\\\\"token\\\\\\"\\",\\"return_scopes\\":\\"false\\",\\"scope\\":\\"[\\\\\\"email\\\\\\",\\\\\\"public_profile\\\\\\"]\\",\\"sso_key\\":\\"\\\\\\"com\\\\\\"\\",\\"steps\\":\\"{\\\\\\"read\\\\\\":[\\\\\\"email\\\\\\",\\\\\\"public_profile\\\\\\"]}\\",\\"tp\\":\\"\\\\\\"unspecified\\\\\\"\\",\\"cui_gk\\":\\"\\\\\\"[PASS]:\\\\\\"\\",\\"is_limited_login_shim\\":\\"false\\"}","flow_name":"GDP","flow_step_type":"STANDALONE","outcome":"APPROVED","source":"gdp_delegated","surface":"FACEBOOK_COMET"}}',
                'server_timestamps': 'true',
                'doc_id': '6494107973937368',
            }

            response = requests.post(
                'https://www.facebook.com/api/graphql/',
                cookies=self.cookies,
                headers=headers_token,
                data=data
            )

            try:
                json_response = response.json()
            except Exception:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] Response is not JSON. Possibly checkpoint or invalid cookies.")
                print_stylish_line()
                print(response.text[:1000])
                return None

            try:
                uri = json_response["data"]["run_post_flow_action"]["uri"]
            except KeyError:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] Expected token data not found.")
                print_stylish_line()
                print(json_response)
                return None

            parsed_url = urlparse(uri)
            query_params = parse_qs(parsed_url.query)
            close_uri = query_params.get("close_uri", [None])[0]
            decoded_close_uri = unquote(close_uri)
            fragment = urlparse(decoded_close_uri).fragment
            fragment_params = parse_qs(fragment)
            access_token = fragment_params.get("access_token", [None])[0]

            if not access_token:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] Access token not found in redirected URI.")
                print_stylish_line()
                raise ValueError("access_token not found in response")

            session_ap = requests.post(
                'https://api.facebook.com/method/auth.getSessionforApp',
                data={
                    'access_token': access_token,
                    'format': 'json',
                    'new_app_id': self.app_id,
                    'generate_session_cookies': '1'
                }
            ).json()
            token_new = session_ap.get("access_token")

            if token_new:
                print(Style.BRIGHT + Fore.GREEN + "[✓] EAAD6V7 Token Generated Successfully ▶ ")
                print(Style.BRIGHT + Fore.CYAN + token_new)
                with open('token_success.txt', 'a', encoding='utf-8') as f:
                    f.write(f"{c_user}|{token_new}\n")
                    print_stylish_line()
                return token_new
            else:
                print(Style.BRIGHT + Fore.RED + "[✗] Failed to convert to EAAD6V7 token.")
                print_stylish_line()
                raise ValueError("Token conversion failed")

        except ValueError as e:
            print(Style.BRIGHT + Fore.RED + f"[✗] Error: {str(e)}")
            print_stylish_line()
            return None
        except Exception as e:
            print(Style.BRIGHT + Fore.RED + f"[✗] Unknown Error: {str(e)}")
            print_stylish_line()
            return None
            
def run_token_generator():  
    try:  
        print_stylish_line()  

        # Prompt in Yellow, input echoed in Green
        print(Style.BRIGHT + Fore.YELLOW + "[+] Enter Your Facebook Cookies ▶ ", end="")
        cookie_input = input(Style.BRIGHT + Fore.GREEN).strip()
        print_stylish_line()  
        
        if not cookie_input:  
            print(Style.BRIGHT + Fore.RED + "[✗] Cookie cannot be empty.")  
            print_stylish_line()  
        else:  
            ResultToken = FacebookTokenGenerator(  
                app_id="275254692598279",  
                client_id="350685531728",  
                cookie=cookie_input  
            )  
            ResultToken.GetToken()  

    except KeyboardInterrupt:  
        print(Style.BRIGHT + Fore.RED + "\n⛔ Cancelled by user.")  
        print_stylish_line()  

    except Exception as e:  
        print(Style.BRIGHT + Fore.RED + f"[✗] Unexpected error: {str(e)}")  
        print_stylish_line()  

    finally:  
        input(Style.BRIGHT + Fore.YELLOW + "[+] Press Enter to return to the menu...")  
        clear_screen()  
        banner()  
        display_boxes()  
        print_stylish_line()  
        print_stylish_line()  
        show_menu()

# -------------------------------
# TOKEN LOGIN (EMAIL + PASSWORD)
# -------------------------------

def login_token_menu():

    # Stylish Box for "Facebook Email Login → Token Generator"
    console.print(Panel(
    "[bold #00ff99][•] Facebook Account Login → Token Generator[/bold #00ff99]\n"
    "[bold #00ff99][•] Get Facebook Convo Token → EAAD6V7 Token [/bold #00ff99]",
    width=80,
    padding=(1, 2),
    style="bold magenta",
    box=box.ROUNDED
))

    # Inputs
    email = input(Style.BRIGHT + Fore.CYAN + "[›] Enter Email/Username ▶ ")
    password = input(Style.BRIGHT + Fore.CYAN + "[›] Enter Password ▶ ")


    try:
        token = fb_token_getter(email, password)
        if token:
            print_stylish_line()
            print(Style.BRIGHT + Fore.GREEN + f"[✓] TOKEN GENERATED SUCCESSFULLY")
            print(Style.BRIGHT + Fore.YELLOW + token)
        else:
            print_stylish_line()
            print(Style.BRIGHT + Fore.RED + "[✗] Failed to generate token.")
            print_stylish_line()
    except Exception as e:
        print_stylish_line()
        print(Style.BRIGHT + Fore.RED + f"[✗] Unexpected Error: {e}")

    # ✅ Always ask user to press ENTER, error ya success ke baad
    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press ENTER to return to the main menu ")
    clear_screen()
    banner()
    display_boxes()
    print_stylish_line()
    print_stylish_line()
    show_menu()

def fb_token_getter(email, password):
    while True:  # Only for network retry
        try:
            headers = {
                'authorization': 'OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32',
                'x-fb-friendly-name': 'Authenticate',
                'accept-encoding': 'gzip, deflate',
                'content-type': 'application/x-www-form-urlencoded',
                'x-fb-http-engine': 'Liger'
            }

            data = {
                'adid': ''.join(random.choices(string.hexdigits, k=16)),
                'format': 'json',
                'device_id': str(uuid.uuid4()),
                'email': email,
                'password': password,
                'source': 'login',
                'credentials_type': 'password',
                'generate_analytics_claims': '0',
                'generate_session_cookies': '0'
            }

            ses = requests.Session()
            ses.headers.update(headers)
            r = ses.post("https://b-graph.facebook.com/auth/login", data=data, timeout=10)
            res = r.json()

            # Success
            if "session_key" in res:
                token = res.get("access_token", "")
                print("\033[92m[✓] TOKEN GENERATED: \033[0m" + token)
                print_stylish_line()
                return token

            # Errors (non-network)
            msg = res.get("error", {}).get("message", "")

            if "www.facebook.com" in msg:
                print("\033[91m[✗] CHECKPOINTED ACCOUNT\033[0m")
            elif "SMS" in msg or "2FA" in msg:
                print("\033[91m[✗] ACCOUNT HAS 2FA ENABLED\033[0m")
            elif "limit" in msg:
                print("\033[91m[✗] RATE LIMIT — Try again later\033[0m")
            else:
                print("\033[91m[✗] ERROR: \033[0m", res)

            print_stylish_line()
            input("\033[95m[✔] Press ENTER to return to the main menu\033[0m")
            return None  # Return to menu for non-network errors

        except requests.exceptions.RequestException:
            print("\033[91m[✗] NETWORK ERROR — Retrying in 3 seconds...\033[0m")
            print_stylish_line()
            time.sleep(3)  # Automatically retry on network error

def login(username: str, password: str, two_fa_secret: str) -> dict:
    try:
        print(f"🔄 Processing login for: {username}")
        if not username or not password:
            return {"success": False, "message": "Username and password must not be empty"}

        response = _send_login_request(username, password)
        if not response:
            return {"success": False, "message": "Cannot connect to Facebook server"}

        return _parse_login_response(response, two_fa_secret)
    except Exception as ex:
        print(f"❌ Error: {str(ex)}")
        return {"success": False, "message": f"Server error: {str(ex)}"}

def _send_login_request(username: str, password: str) -> str:
    try:
        print("🔐 Encrypting password...")
        # Integrated password encryption logic
        pwd_key_fetch = 'https://b-graph.facebook.com/pwd_key_fetch'
        pwd_key_fetch_data = {
            'version': '2',
            'flow': 'CONTROLLER_INITIALIZATION',
            'method': 'GET',
            'fb_api_req_friendly_name': 'pwdKeyFetch',
            'fb_api_caller_class': 'com.facebook.auth.login.AuthOperations',
            'access_token': '438142079694454|fc0a7caa49b192f64f6f5a6d9643bb28'
        }
        response = requests.post(pwd_key_fetch, params=pwd_key_fetch_data).json()
        public_key = response.get('public_key')
        key_id = str(response.get('key_id', '25'))

        rand_key = get_random_bytes(32)
        iv = get_random_bytes(12)
        pubkey = RSA.import_key(public_key)
        cipher_rsa = PKCS1_v1_5.new(pubkey)
        encrypted_rand_key = cipher_rsa.encrypt(rand_key)
        cipher_aes = AES.new(rand_key, AES.MODE_GCM, nonce=iv)
        current_time = int(time.time())
        cipher_aes.update(str(current_time).encode("utf-8"))
        encrypted_passwd, auth_tag = cipher_aes.encrypt_and_digest(password.encode("utf-8"))
        buf = io.BytesIO()
        buf.write(bytes([1, int(key_id)]))
        buf.write(iv)
        buf.write(struct.pack("<h", len(encrypted_rand_key)))
        buf.write(encrypted_rand_key)
        buf.write(auth_tag)
        buf.write(encrypted_passwd)
        encoded = base64.b64encode(buf.getvalue()).decode("utf-8")
        encrypted_password = f"#PWD_FB4A:2:{current_time}:{encoded}"

        device_id = str(uuid.uuid4())
        variables = {
            "params": {
                "params": json.dumps({
                    "client_input_params": {
                        "password": encrypted_password,
                        "device_id": device_id,
                        "family_device_id": device_id,
                        "contact_point": username,
                        "login_attempt_count": 1,
                        "event_flow": "login_manual",
                        "sim_phones": [],
                        "secure_family_device_id": str(uuid.uuid4()),
                        "attestation_result": {
                            "data": base64.b64encode(json.dumps({
                                "challenge_nonce": base64.b64encode(get_random_bytes(32)).decode(),
                                "username": username
                            }).encode()).decode(),
                            "signature": "MEQCIDHrmQ86yvC7yeVBi0eYpIr2cnhtaSWxYm8I+ZcZ081fAiBLzhHez6CMvaQqaFrCvfCMYker7WNLiQ4L99JpVR9K+Q==",
                            "keyHash": "9c620c1c59a053c07d9ce2f1166b1385e359254b6c461b3b55ca256d75e0976e"
                        },
                        "auth_secure_device_id": "",
                        "has_whatsapp_installed": 0,
                        "sso_token_map_json_string": "",
                        "password_contains_non_ascii": "false",
                        "sim_serials": [],
                        "client_known_key_hash": "",
                        "encrypted_msisdn": "",
                        "should_show_nested_nta_from_aymh": 0,
                        "machine_id": "",
                        "flash_call_permission_status": {
                            "READ_PHONE_STATE": "DENIED",
                            "READ_CALL_LOG": "DENIED",
                            "ANSWER_PHONE_CALLS": "DENIED"
                        },
                        "accounts_list": [],
                        "fb_ig_device_id": [],
                        "device_emails": [],
                        "try_num": 1,
                        "lois_settings": {"lois_token": "", "lara_override": ""},
                        "event_step": "home_page",
                        "headers_infra_flow_id": str(uuid.uuid4()),
                        "openid_tokens": {}
                    },
                    "server_params": {
                        "should_trigger_override_login_2fa_action": 0,
                        "is_from_logged_out": 0,
                        "should_trigger_override_login_success_action": 0,
                        "login_credential_type": "none",
                        "server_login_source": "login",
                        "waterfall_id": str(uuid.uuid4()),
                        "login_source": "Login",
                        "is_platform_login": 0,
                        "pw_encryption_try_count": 1,
                        "INTERNAL__latency_qpl_marker_id": 36707139,
                        "offline_experiment_group": "caa_iteration_v6_perf_fb_2",
                        "is_from_landing_page": 0,
                        "password_text_input_id": "nmi7ws:95",
                        "is_from_empty_password": 0,
                        "ar_event_source": "login_home_page",
                        "username_text_input_id": "nmi7ws:94",
                        "layered_homepage_experiment_group": None,
                        "device_id": device_id,
                        "INTERNAL__latency_qpl_instance_id": 1.42852366000951E14,
                        "reg_flow_source": "login_home_native_integration_point",
                        "is_caa_perf_enabled": 1,
                        "credential_type": "password",
                        "is_from_password_entry_page": 0,
                        "caller": "gslr",
                        "family_device_id": device_id,
                        "INTERNAL_INFRA_THEME": "harm_f",
                        "is_from_assistive_id": 0,
                        "access_flow_version": "F2_FLOW",
                        "is_from_logged_in_switcher": 0
                    }
                }),
                "bloks_versioning_id": "3469837656910fc29c9aa968ab33845cd52eb5253ae110610b944c8e9028d8f6",
                "app_id": "com.bloks.www.bloks.caa.login.async.send_login_request"
            },
            "scale": "2",
            "nt_context": {
                "using_white_navbar": True,
                "styles_id": "964d559c1e2aa0142b5069bc8cb1adea",
                "pixel_ratio": 2,
                "is_push_on": True,
                "debug_tooling_metadata_token": None,
                "is_flipper_enabled": False,
                "theme_params": [],
                "bloks_version": "3469837656910fc29c9aa968ab33845cd52eb5253ae110610b944c8e9028d8f6"
            }
        }
        payload = {
            "method": "post",
            "pretty": "false",
            "format": "json",
            "server_timestamps": "true",
            "locale": "en_US",
            "purpose": "fetch",
            "fb_api_req_friendly_name": "FbBloksActionRootQuery-com.bloks.www.bloks.caa.login.async.send_login_request",
            "fb_api_caller_class": "graphservice",
            "client_doc_id": "119940804214876861379510865434",
            "variables": json.dumps(variables),
            "fb_api_analytics_tags": "[\"GraphServices\"]",
            "client_trace_id": str(uuid.uuid4())
        }
        headers = {
            "X-Fb-Connection-Type": "WIFI",
            "X-Fb-Http-Engine": "Tigon/Liger",
            "X-Fb-Client-Ip": "True",
            "X-Fb-Server-Cluster": "True",
            "X-Tigon-Is-Retry": "False",
            "User-Agent": "[FBAN/FB4A;FBAV/519.0.0.44.92;FBBV/750617200;FBDM/{density=3.0,width=1080,height=1920};FBLC/en_US;FBRV/0;FBCR/HT-Mobile;FBMF/Huawei;FBBD/Huawei;FBPN/com.facebook.katana;FBDV/HONOR H30-L01;FBSV/9;FBOP/1;FBCA/x86_64:arm64-v8a;]",
            "X-Fb-Device-Group": "5427",
            "X-Graphql-Request-Purpose": "fetch",
            "X-Fb-Privacy-Context": "3643298472347298",
            "X-Graphql-Client-Library": "graphservice",
            "X-Fb-Net-Hni": "45201",
            "X-Fb-Sim-Hni": "45201",
            "Authorization": "OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32",
            "X-Fb-Request-Analytics-Tags": "{\"network_tags\":{\"product\":\"350685531728\",\"purpose\":\"fetch\",\"request_category\":\"graphql\",\"retry_attempt\":\"0\"},\"application_tags\":\"graphservice\"}",
            "Accept": "application/json, text/json, text/x-json, text/javascript, application/xml, text/xml",
            "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
            "Host": "b-graph.facebook.com"
        }

        print("📡 Sending login request to Facebook...")
        response = requests.post(
            "https://b-graph.facebook.com/graphql",
            data=payload,
            headers={k: v for k, v in headers.items() if k.lower() != "content-type"}
        )
        if response.status_code == 200:
            print("✅ Facebook responded successfully")
            return response.text
        print(f"❌ Facebook responded with error: {response.status_code}")
        return ""
    except Exception as ex:
        print(f"❌ Error sending login request: {str(ex)}")
        return ""

def _parse_login_response(json_response: str, two_fa_secret: str) -> dict:
    try:
        action_string = _extract_action_string(json_response)
        print("🔍 Parsing login response...")

        if "session_key" in action_string:
            print("✅ Detected successful login!")
            return _parse_successful_login(action_string)
        elif "two_step_verification" in action_string or "two_fac" in action_string:
            print("🔐 Detected 2FA requirement!")
            return _handle_2fa(action_string, two_fa_secret)
        elif any(x in action_string for x in ["Wrong Credentials", "Invalid username", "login_failed"]):
            print("❌ Detected wrong credentials!")
            return {"success": False, "message": "Incorrect username or password"}
        elif "checkpoint" in action_string or "security_check" in action_string:
            print("🛡️ Detected checkpoint!")
            return {"success": False, "message": "Account is checkpointed"}

        print("❓ Detected unknown response!")
        return {"success": False, "message": "Unrecognized response from Facebook " + json_response + " "}
    except Exception as ex:
        print(f"❌ Error parsing: {str(ex)}")
        return {"success": False, "message": f"Error parsing response: {str(ex)}"}

def _extract_action_string(json_response: str) -> str:
    try:
        data = json.loads(json_response)
        action_bundle = data["data"]["fb_bloks_action"]["root_action"]["action"]["action_bundle"]["bloks_bundle_action"]
        bloks_data = json.loads(action_bundle)
        return bloks_data["layout"]["bloks_payload"]["action"]
    except Exception as ex:
        print(f"❌ Error extracting action string: {str(ex)}")
        return ""

def _handle_2fa(action_string: str, two_fa_secret: str) -> dict:
    two_fa_context = _extract_two_fa_context(action_string)
    if not two_fa_context:
        return {"success": False, "message": "Cannot extract 2FA context"}

    print(f"✅ Found 2FA context: {two_fa_context[:50]}...")
    two_fa_code = _generate_two_factor_code(two_fa_secret)
    print(f"🔐 Generated 2FA code: {two_fa_code}")

    if not two_fa_code:
        return {"success": False, "message": "Unable to generate 2FA code"}

    print("🔄 Calling 2FA entrypoint...")
    _call_2fa_entrypoint(two_fa_context)

    print("🔄 Verifying 2FA code...")
    return _verify_2fa_code(two_fa_code, two_fa_context)

def _generate_two_factor_code(two_fa_secret: str) -> str:
    try:
        totp = pyotp.TOTP(two_fa_secret.replace(" ", "").upper())
        code = totp.now()
        print(f"🔐 Auto-generated 2FA code from secret: {code}")
        return code
    except Exception as ex:
        print(f"❌ Error generating 2FA code: {str(ex)}")
        return input("🔑 Enter 2FA code manually: ")

def _extract_two_fa_context(action_string: str) -> str:
    try:
        bundle = action_string
        for _ in range(3):
            bundle = bundle.replace('\\"', '"').replace('\\\\', '\\')
        bundle = bundle.replace('\\', '')

        patterns = [
            r'"two_step_verification_context",\s*"([^"]+)"',
            r'"(ARG[A-Za-z0-9_\-+/=]{400,})"',
            r'two_step_verification_context.*?"([A-Za-z0-9_\-+/=]{400,})"'
        ]

        for pattern in patterns:
            matches = re.finditer(pattern, bundle, re.IGNORECASE | re.DOTALL)
            for match in matches:
                context_value = match.group(1)
                if len(context_value) > 400 and (context_value.startswith("ARG") or len(context_value) > 600):
                    return context_value
        return ""
    except Exception as ex:
        print(f"❌ Error extracting 2FA context: {str(ex)}")
        return ""

def _call_2fa_entrypoint(two_fa_context: str):
    device_id = str(uuid.uuid4())
    payload = {
        "params": {
            "params": json.dumps({
                "client_input_params": {
                    "device_id": device_id,
                    "is_whatsapp_installed": 0,
                    "machine_id": "sd83aCE9TA19IdDgfW-9tPJ-"
                },
                "server_params": {
                    "family_device_id": device_id,
                    "device_id": device_id,
                    "two_step_verification_context": two_fa_context,
                    "INTERNAL_INFRA_THEME": "harm_f,default,harm_f",
                    "flow_source": "two_factor_login",
                    "INTERNAL_INFRA_screen_id": "v47cvk:5"
                }
            }),
            "bloks_versioning_id": "cb6ac324faea83da28649a4d5046c3a4f0486cb987f8ab769765e316b075a76c",
            "is_on_load_actions_supported": True,
            "app_id": "com.bloks.www.two_step_verification.entrypoint"
        },
        "scale": "3",
        "nt_context": {
            "using_white_navbar": True,
            "styles_id": "55d2af294359fa6bbdb8e045ff01fc5e",
            "pixel_ratio": 3,
            "is_push_on": True,
            "debug_tooling_metadata_token": None,
            "is_flipper_enabled": False,
            "theme_params": [],
            "bloks_version": "cb6ac324faea83da28649a4d5046c3a4f0486cb987f8ab769765e316b075a76c"
        }
    }
    headers = {
        "X-Fb-Connection-Type": "WIFI",
        "X-Fb-Http-Engine": "Tigon/Liger",
        "X-Fb-Client-Ip": "True",
        "X-Fb-Server-Cluster": "True",
        "X-Tigon-Is-Retry": "False",
        "User-Agent": "[FBAN/FB4A;FBAV/519.0.0.44.92;FBBV/750617200;FBDM/{density=3.0,width=1080,height=1920};FBLC/en_US;FBRV/0;FBCR/HT-Mobile;FBMF/Huawei;FBBD/Huawei;FBPN/com.facebook.katana;FBDV/HONOR H30-L01;FBSV/9;FBOP/1;FBCA/x86_64:arm64-v8a;]",
        "X-Fb-Device-Group": "5427",
        "X-Graphql-Request-Purpose": "fetch",
        "X-Fb-Privacy-Context": "3643298472347298",
        "X-Graphql-Client-Library": "graphservice",
        "X-Fb-Net-Hni": "45201",
        "X-Fb-Sim-Hni": "45201",
        "Authorization": "OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32",
        "X-Fb-Request-Analytics-Tags": "{\"network_tags\":{\"product\":\"350685531728\",\"purpose\":\"fetch\",\"request_category\":\"graphql\",\"retry_attempt\":\"0\"},\"application_tags\":\"graphservice\"}",
        "Accept": "application/json, text/json, text/x-json, text/javascript, application/xml, text/xml",
        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
        "Host": "b-graph.facebook.com"
    }
    request_params = {
        "method": "post",
        "pretty": "false",
        "format": "json",
        "server_timestamps": "true",
        "locale": "en_US",
        "purpose": "fetch",
        "fb_api_req_friendly_name": "FbBloksAppRootQuery-com.bloks.www.two_step_verification.entrypoint",
        "fb_api_caller_class": "graphservice",
        "client_doc_id": "105373461558397492702779496",
        "variables": json.dumps(payload),
        "fb_api_analytics_tags": "[\"GraphServices\"]"
    }
    try:
        response = requests.post(
            "https://b-graph.facebook.com/graphql",
            data=request_params,
            headers=headers
        )
        if response.status_code != 200:
            print(f"❌ 2FA entrypoint error: {response.status_code}")
    except Exception as ex:
        print(f"❌ Error sending 2FA entrypoint request: {str(ex)}")

def _verify_2fa_code(two_fa_code: str, two_fa_context: str) -> dict:
    device_id = str(uuid.uuid4())
    payload = {
        "params": {
            "params": json.dumps({
                "client_input_params": {
                    "auth_secure_device_id": "",
                    "machine_id": "sd83aCE9TA19IdDgfW-9tPJ-",
                    "code": two_fa_code,
                    "should_trust_device": 1,
                    "family_device_id": device_id,
                    "device_id": device_id
                },
                "server_params": {
                    "INTERNAL__latency_qpl_marker_id": 36707139,
                    "device_id": device_id,
                    "challenge": "totp",
                    "machine_id": "sd83aCE9TA19IdDgfW-9tPJ-",
                    "INTERNAL__latency_qpl_instance_id": 1.71160241100066E14,
                    "two_step_verification_context": two_fa_context,
                    "flow_source": "two_factor_login"
                }
            }),
            "bloks_versioning_id": "cb6ac324faea83da28649a4d5046c3a4f0486cb987f8ab769765e316b075a76c",
            "app_id": "com.bloks.www.two_step_verification.verify_code.async"
        },
        "scale": "3",
        "nt_context": {
            "using_white_navbar": True,
            "styles_id": "55d2af294359fa6bbdb8e045ff01fc5e",
            "pixel_ratio": 3,
            "is_push_on": True,
            "debug_tooling_metadata_token": None,
            "is_flipper_enabled": False,
            "theme_params": [],
            "bloks_version": "cb6ac324faea83da28649a4d5046c3a4f0486cb987f8ab769765e316b075a76c"
        }
    }
    headers = {
        "X-Fb-Connection-Type": "WIFI",
        "X-Fb-Http-Engine": "Tigon/Liger",
        "X-Fb-Client-Ip": "True",
        "X-Fb-Server-Cluster": "True",
        "X-Tigon-Is-Retry": "False",
        "User-Agent": "[FBAN/FB4A;FBAV/519.0.0.44.92;FBBV/750617200;FBDM/{density=3.0,width=1080,height=1920};FBLC/en_US;FBRV/0;FBCR/HT-Mobile;FBMF/Huawei;FBBD/Huawei;FBPN/com.facebook.katana;FBDV/HONOR H30-L01;FBSV/9;FBOP/1;FBCA/x86_64:arm64-v8a;]",
        "X-Fb-Device-Group": "5427",
        "X-Graphql-Request-Purpose": "fetch",
        "X-Fb-Privacy-Context": "3643298472347298",
        "X-Graphql-Client-Library": "graphservice",
        "X-Fb-Net-Hni": "45201",
        "X-Fb-Sim-Hni": "45201",
        "Authorization": "OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32",
        "X-Fb-Request-Analytics-Tags": "{\"network_tags\":{\"product\":\"350685531728\",\"purpose\":\"fetch\",\"request_category\":\"graphql\",\"retry_attempt\":\"0\"},\"application_tags\":\"graphservice\"}",
        "Accept": "application/json, text/json, text/x-json, text/javascript, application/xml, text/xml",
        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
        "Host": "b-graph.facebook.com"
    }
    request_params = {
        "method": "post",
        "pretty": "false",
        "format": "json",
        "server_timestamps": "true",
        "locale": "en_US",
        "purpose": "fetch",
        "fb_api_req_friendly_name": "FbBloksActionRootQuery-com.bloks.www.two_step_verification.verify_code.async",
        "fb_api_caller_class": "graphservice",
        "client_doc_id": "119940804214876861379510865434",
        "variables": json.dumps(payload),
        "fb_api_analytics_tags": "[\"GraphServices\"]",
        "generate_session_cookies": "1"
    }
    try:
        response = requests.post(
            "https://b-graph.facebook.com/graphql",
            data=request_params,
            headers=headers
        )
        if response.status_code != 200:
            raise Exception(f"Request failed with status: {response.status_code}")

        response_text = response.text
        session_data = _extract_session_data(response_text)
        access_token = session_data.get("access_token")
        if access_token:
            print("✅ 2FA verification successful!")
            return {
                "success": True,
                "access_token": access_token,
                "user_id": session_data.get("uid", ""),
                "session_key": session_data.get("session_key", ""),
                "machine_id": session_data.get("machine_id", ""),
                "secret": session_data.get("secret", ""),
                "cookies": session_data.get("cookies", ""),
                "message": "Login successful with 2FA"
            }
        return {"success": False, "message": "2FA code is incorrect or expired"}
    except Exception as ex:
        print(f"❌ Error verifying 2FA: {str(ex)}")
        return {"success": False, "message": f"2FA code is incorrect or expired: {str(ex)}"}

def _extract_session_data(response_text: str) -> dict:
    try:
        bundle = _extract_bundle_from_response(response_text)
        if not bundle:
            return {}

        for _ in range(3):
            bundle = bundle.replace('\\"', '"').replace('\\\\', '\\')
        bundle = bundle.replace('\\', '')

        patterns = {
            "access_token": r'"access_token"\s*:\s*"([^"]+)"',
            "session_key": r'"session_key"\s*:\s*"([^"]+)"',
            "uid": r'"uid"\s*:\s*["]?(\d+)["]?',
            "machine_id": r'"machine_id"\s*:\s*"([^"]+)"',
            "secret": r'"secret"\s*:\s*"([a-f0-9]{32})"',
            "session_cookies": r'"session_cookies"\s*:\s*\[([^\]]+)\]'
        }
        valid_cookies = {"c_user", "xs", "fr", "datr", "sb"}
        result = {}

        for key, pattern in patterns.items():
            if key == "session_cookies":
                continue
            match = re.search(pattern, bundle, re.IGNORECASE | re.DOTALL)
            if match:
                value = match.group(1).strip()
                if value and len(value) > 3:
                    result[key] = value
                    print(f"✅ Extracted {key}: {value[:30]}...")

        cookies = []
        cookie_match = re.search(patterns["session_cookies"], bundle, re.IGNORECASE | re.DOTALL)
        if cookie_match:
            cookies_text = cookie_match.group(1)
            cookie_pattern = r'\{[^}]*"name"\s*:\s*"([^"]+)"[^}]*"value"\s*:\s*"([^"]+)"'
            for match in re.finditer(cookie_pattern, cookies_text, re.IGNORECASE):
                name, value = match.groups()
                if name in valid_cookies and value:
                    cookies.append(f"{name}={value}")

        result["cookies"] = "; ".join(cookies) if cookies else ""
        if result.get("cookies"):
            print(f"✅ Extracted cookies: {result['cookies'][:50]}...")
        return result
    except Exception as ex:
        print(f"❌ Error extracting session data: {str(ex)}")
        return {}

def _extract_bundle_from_response(response_text: str) -> str:
    try:
        data = json.loads(response_text)
        bundle = data["data"]["fb_bloks_action"]["root_action"]["action"]["action_bundle"]["bloks_bundle_action"]
        return bundle
    except Exception as ex:
        print(f"❌ Error extracting bundle: {str(ex)}")
        return ""

def _parse_successful_login(action_string: str) -> dict:
    try:
        session_data = _extract_session_data(action_string)
        if session_data.get("access_token"):
            print("✅ Parsed successful login!")
            return {
                "success": True,
                "access_token": session_data.get("access_token", ""),
                "cookies": session_data.get("cookies", ""),
                "message": "Login successful",
                "user_id": session_data.get("uid", ""),
                "session_key": session_data.get("session_key", ""),
                "machine_id": session_data.get("machine_id", ""),
                "secret": session_data.get("secret", "")
            }
        return {"success": False, "message": "Unable to extract session data"}
    except Exception as ex:
        print(f"❌ Error ParseSuccessfulLogin: {str(ex)}")
        return {"success": False, "message": f"Error parsing successful login: {str(ex)}"}

	
def Token_by_2fa():	
    # SECURITY NOTICE
    print(Style.BRIGHT + Fore.MAGENTA + bold_unicode("      ╭──── You Use 2FA Tool Please Read All Instruction ────╮"))
    print(Style.BRIGHT + Fore.MAGENTA + bold_unicode("      ╰──────────────────────────────────────────────────────╯"))
    print_stylish_line()
    print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" < SECURITY NOTICE > ") + "━━━━━━━━━━━━━━━━━━━━━━╮")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" This Tool Login Into Facebook Using Gmail + Password + 2FA Key").ljust(65) + Fore.CYAN +"┃")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" This Tool Uses Your Facebook Credentials For Login").ljust(65) + Fore.CYAN +"╯")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" When Using This Tool, Don't Take Screenshots").ljust(64) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" Don't Share Your 2FA Keys With Anyone").ljust(63) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" If You Get Token Successfully, Never Share It").ljust(63) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" Your Token Can Be Used To Hack Your Account").ljust(63) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" This Tool Does Not Store Or Leak Your Data").ljust(63) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" Tool Developer Is Not Responsible For Misuse").ljust(63) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" User Is Fully Responsible For Their Actions").ljust(65) + Fore.CYAN +"╮")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Fore.GREEN +"➟"  + bold_unicode(" Do Not Share Your Credentials").ljust(65) + Fore.CYAN +"┃")
    print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯"+ Style.RESET_ALL)
    print_stylish_line()
    # ⭐ Press ENTER to continue
    print(Style.BRIGHT + Fore.MAGENTA + bold_unicode("[*] If You Read All Instructions Then Press ENTER To Continue "))
    print_stylish_line()
    input(Style.BRIGHT + Fore.GREEN + "[✓] Press ENTER to proceed ▶ ")
    print_stylish_line()

    # ⭐ MENU (ENTER ke baad yeh open hoga)
    print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" < Options > ") + "━━━━━━━━━━━━━━━━━━━━━━━━━━╮")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[1]"  + bold_unicode(" Get Your Id Token").ljust(63) + Fore.CYAN +"┃")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[2]"  + bold_unicode(" Back to Menu").ljust(63) + Fore.BLUE +"")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[3]"  + bold_unicode(" Exit").ljust(63) + Fore.CYAN +"┃")
    print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯" + Style.RESET_ALL)

    print_stylish_line()
    choice = input(Style.BRIGHT + INPUT_COLOR + "[?] 𝗖𝗵𝗼𝗼𝘀𝗲 𝗔𝗻 𝗢𝗽𝘁𝗶𝗼𝗻 ▶ ").strip()
    print_stylish_line()

    if choice == '1':
        Token_2fa()
    if choice == '2':
        back()

    elif choice == '3':
        print(Style.BRIGHT + Fore.RED + "Exiting... Goodbye!")
        exit()

    else:
        print(Style.BRIGHT + Fore.RED + "Invalid choice, try again.")
        print_stylish_line()
        return Token_by_2fa()  

# ===== Paste below this function definition =======
def Token_2fa():	
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    
    print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" 2FA TOOLKIT ") + "━━━━━━━━━━━━━━━━━━━━━━━━━╮")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.MAGENTA +"➟"  + bold_unicode(" Works Only With 2FA Protected Accounts").ljust(65) + Fore.GREEN +"┃")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.MAGENTA + "➟"  + bold_unicode(" Check Your Credentials If You Get Errors").ljust(65) + Fore.GREEN + "┃")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.MAGENTA + "➟"  + bold_unicode(" This Toolkit  Developed By HiitLer Xwd").ljust(65) + Fore.GREEN + "┃")
    print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯"+ Style.RESET_ALL)
    print_stylish_line()

    USERNAME = input(Style.BRIGHT + INPUT_COLOR + f"[▪] Enter Your Facebook I'd Gmail/Username/Uid ▶ {RESET}" ) 
    print_stylish_line()
    PASSWORD = input(Style.BRIGHT + INPUT_COLOR + f"[▪] Enter Your Facebook I'd Password ▶ {RESET}" ) 
    print_stylish_line()
    TWO_FA_SECRET = input(Style.BRIGHT + INPUT_COLOR + f"[▪] Enter Your Facebook I'd 2FA Keys ▶ {RESET}" ) 
    print_stylish_line()

    result = login(USERNAME, PASSWORD, TWO_FA_SECRET)

    print_stylish_line()
    print("📊 LOGIN RESULT:")
    print_stylish_line()
    print(Style.BRIGHT + WHITE_COLOR + f"✅ Status: {'SUCCESS' if result['success'] else 'FAILED'}")
    print(f"📝 Message: {result['message']}")
    
    # This block triggers EAAD6V7 token generation automatically when login succeeded
    if result["success"]:
        print(f"🆔 User ID: {result['user_id']}")
        print(f"🎯 Access Token: {result['access_token']}")
        print(f"🍪 Cookies: {result['cookies']}")
        
        # ======= AUTO EAAD6V7 GENERATE ========
        print_stylish_line()
        print(Style.BRIGHT + Fore.YELLOW + "Waiting EAAD6V7 Token Generating")
        print_stylish_line()

        # --- EAAD6V7 conversion logic (from EAAD6V7.py) ---
        try:
            class EAAToEAADConverter:
                def __init__(self, app_id, client_id, eaaa_token):
                    self.app_id = app_id
                    self.client_id = client_id
                    self.eaaa = eaaa_token.strip()

                def extract_token(self, response):
                    # Case 1: direct access_token
                    if "access_token" in response and isinstance(response["access_token"], str):
                        return response["access_token"]
                    # Case 2: access_token inside nested object
                    if "access_token" in response and isinstance(response["access_token"], dict):
                        return response["access_token"].get("access_token")
                    # Case 3: session_key (most new tokens come here)
                    if "session_key" in response:
                        return response["session_key"]
                    # Case 4: Older tokens
                    if "token" in response:
                        return response["token"]
                    return None

                def convert(self):
                    try:
                        if not self.eaaa.startswith("EAAA"):
                            print(Style.BRIGHT + Fore.RED + "[✗] Invalid EAAA Token!")
                            print_stylish_line()
                            return None

                        print(Style.BRIGHT + Fore.YELLOW + "[•] Requesting EAAD6V7 token…")
                        print_stylish_line()
                        response = requests.post(
                            'https://api.facebook.com/method/auth.getSessionforApp',
                            data={
                                'access_token': self.eaaa,
                                'format': 'json',
                                'new_app_id': self.app_id,
                                'generate_session_cookies': '1'
                            }
                        ).json()
                        # Extract token from multiple possible formats
                        token_new = self.extract_token(response)
                        if token_new:
                            print(Style.BRIGHT + Fore.GREEN + "[✓] EAAD6V7 Token Generated Successfully:")
                            print(Style.BRIGHT + Fore.CYAN + token_new)
                            with open('token_success.txt', 'a', encoding='utf-8') as f:
                                f.write(token_new + "\n")
                            return token_new
                        else:
                            print(Style.BRIGHT + Fore.RED + "[✗] Failed to convert EAAA → EAAD6V7")
                            print_stylish_line()
                            print(response)
                            return None
                    except Exception as e:
                        print(Style.BRIGHT + Fore.RED + f"[✗] Error: {str(e)}")
                        print_stylish_line()
                        return None

            # --- Only if original login gave "access_token" starting with "EAAA" ---
            eaau_token = result['access_token']
            converter = EAAToEAADConverter("275254692598279", "350685531728", eaau_token)
            converter.convert()
        except Exception as e:
            print(Style.BRIGHT + Fore.RED + f"EAAD6V7 token generation failed: {e}")
            print_stylish_line()
        # ===== END AUTO EAAD6V7 ======
        
    print_stylish_line()
    input(Style.BRIGHT + Fore.YELLOW + "[+] Press Enter to return to the menu...")  
    print_stylish_line()
    clear_screen()
    banner()
    display_boxes()
    print_stylish_line()
    print_stylish_line()
    show_menu()

def insta_token():
    print_stylish_line()
    print(Style.BRIGHT + Fore.MAGENTA + bold_unicode("      ╭─────────────── Get Facebook iPad Token ──────────────╮"))
    print(Style.BRIGHT + Fore.MAGENTA + bold_unicode("      │         ") + Fore.RED + Back.WHITE + bold_unicode(" Do not use Via Browser app cookies ") + Style.RESET_ALL + " " * (45 - len(" Do not use Via Browser app cookies ")) + Style.BRIGHT + Fore.MAGENTA + bold_unicode("│") + Style.RESET_ALL)
    print(Style.BRIGHT + Fore.MAGENTA + bold_unicode("      ╰──────────────────────────────────────────────────────╯"))
    print_stylish_line()
    cookies = input(
        Style.BRIGHT + Fore.YELLOW +
        "[•] Enter Facebook Cookies ▶ "
    ).strip()

    if not cookies:
        print(Style.BRIGHT + Fore.RED + "[✗] Cookies cannot be empty.")
        print_stylish_line()
        input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press ENTER to return to menu ")
        return back()

    url = "https://www.facebook.com/x/oauth/status"

    params = {
        "client_id": "124024574287414",
        "input_token": "",
        "origin": "1",
        "redirect_uri": "https://www.instagram.com/accounts/signup/",
        "sdk": "joey",
        "wants_cookie_data": "true"
    }

    headers = {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept-Encoding": "gzip, deflate, br",
        "origin": "https://www.instagram.com",
        "referer": "https://www.instagram.com/",
        "accept-language": "en-US,en;q=0.9",
        "Cookie": cookies
    }

    while True:  # 🔁 retry only for network issues
        try:
            response = requests.get(
                url,
                params=params,
                headers=headers,
                verify=False,
                timeout=15
            )

            fb_ar = response.headers.get("fb-ar")

            if not fb_ar:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] fb-ar header not found.")
                print_stylish_line()
                break

            try:
                data = json.loads(fb_ar)
            except json.JSONDecodeError:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] Failed to parse fb-ar JSON.")
                print_stylish_line()
                break

            access_token = data.get("access_token")

            if access_token:
                print_stylish_line()
                print(Style.BRIGHT + Fore.GREEN + "[✓] ACCESS TOKEN GENERATED SUCCESSFULLY")
                print(Style.BRIGHT + Fore.CYAN + access_token)
                print_stylish_line()

                with open("insta_tokens.txt", "a", encoding="utf-8") as f:
                    f.write(access_token + "\n")
            else:
                print_stylish_line()
                print(Style.BRIGHT + Fore.RED + "[✗] Access token not found.")
                print_stylish_line()

            break  # ✅ exit loop after response handled

        except requests.exceptions.RequestException:
            print_stylish_line()
            print(Style.BRIGHT + Fore.YELLOW + "[!] Network error detected")
            print(Style.BRIGHT + Fore.CYAN + "[•] Waiting for network... Retrying in 5 seconds")
            print_stylish_line()
            time.sleep(5)

        except KeyboardInterrupt:
            print_stylish_line()
            print(Style.BRIGHT + Fore.RED + "[✗] Cancelled by user.")
            print_stylish_line()
            break

        except Exception as e:
            print_stylish_line()
            print(Style.BRIGHT + Fore.RED + f"[✗] Error ▶ {str(e)}")
            print_stylish_line()
            break

    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press ENTER to return to menu ")
    back()
    
def get_eaad_info(cookie):
    """
    Returns (EAAD token, user name, user id) or None if failed
    """
    try:
        url = 'https://www.facebook.com/events_manager2/overview'
        res = requests.get(url, cookies={"cookie": cookie}, timeout=15)
        token_match = re.search(r'{"accessToken":"(EAAd\w+)"', res.text)
        if not token_match:
            return None
        token = token_match.group(1)
        headers = {"Authorization": f"Bearer {token}"}
        user_res = requests.get("https://graph.facebook.com/me", headers=headers, timeout=15)
        if user_res.status_code == 200:
            data = user_res.json()
            return (token, data.get("name","Unknown"), data.get("id","Unknown"))
        return (token, "Unknown", "Unknown")
    except:
        return None

def eaad_via_cookie():
    """
    Terminal-based EAAd token extractor using Facebook cookies.
    Displays the EAAd token, user name, and user ID, then returns to the main menu.
    """
    try:
        print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" < EAAd Token Info > ") + "━━━━━━━━━━━━━━━━━━━━╮")
        print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟ " + bold_unicode("The EAAd token is a Normal access token.").ljust(64) + Fore.CYAN + "╯")
        print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟ " + bold_unicode("This token does not have permission for messaging.").ljust(64) + Fore.CYAN + "")
        print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟ " + bold_unicode("It can be used for posting comments only.").ljust(64) + Fore.CYAN + "╮")
        print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯" + Style.RESET_ALL)
        print_stylish_line()

        cookie = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Your Facebook Cookie ▶ ")
        print_stylish_line()
        print(Style.BRIGHT + Fore.GREEN + "[•] Fetching EAAd token, please wait...")
        print_stylish_line()

        result = get_eaad_info(cookie)
        if result:
            token, name, uid = result
            print(Style.BRIGHT + Fore.GREEN + f"[✓] EAAd Token ▶ {token}")
            print(Style.BRIGHT + Fore.GREEN + f"[✓] User Name  ▶ {name}")
            print(Style.BRIGHT + Fore.GREEN + f"[✓] User ID    ▶ {uid}")
        else:
            print(Style.BRIGHT + Fore.RED + "[✗] EAAd token not found or the cookie is invalid.")

        print_stylish_line()
        input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to return to the menu ")
        back()

    except KeyboardInterrupt:
        print(Style.BRIGHT + Fore.RED + "\n[✗] Operation cancelled by the user.")
        print_stylish_line()
        back()

def check_cookie_eaad(cookie):
    """
    Returns:
      ("valid", name, uid)  -> EAAD nikla
      ("invalid", None, None) -> EAAD nahi nikla
    Network error par wait/retry karta rahega
    """
    while True:
        try:
            url = "https://www.facebook.com/events_manager2/overview"
            res = requests.get(
                url,
                cookies={"cookie": cookie},
                timeout=15
            )

            match = re.search(r'{"accessToken":"(EAAd\w+)"', res.text)
            if not match:
                return ("invalid", None, None)

            token = match.group(1)

            # Name + ID
            headers = {"Authorization": f"Bearer {token}"}
            r = requests.get(
                "https://graph.facebook.com/me",
                headers=headers,
                timeout=15
            )

            if r.status_code == 200:
                data = r.json()
                return ("valid", data.get("name", "Unknown"), data.get("id", "Unknown"))

            return ("valid", "Unknown", "Unknown")

        except requests.exceptions.RequestException:
            print(Style.BRIGHT + Fore.YELLOW + "[!] Network error, waiting to retry...")
            time.sleep(5)
    
def check_single_cookie():
    
    cookie = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Your Facebook Cookie ▶ ")
    print_stylish_line()

    status, name, uid = check_cookie_eaad(cookie)

    if status == "valid":
        print(Style.BRIGHT + Fore.GREEN + "[✓] Cookie Status ▶ VALID")
        print(Style.BRIGHT + Fore.GREEN + f"[✓] Name ▶ {name}")
        print(Style.BRIGHT + Fore.GREEN + f"[✓] UID  ▶ {uid}")
    else:
        print(Style.BRIGHT + Fore.RED + "[✗] Cookie Status ▶ INVALID")

    print_stylish_line()
    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to go back ")
    back()

def check_multiple_cookies():
    
    path = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Your Cookies File Path ▶ ")
    print_stylish_line()

    try:
        with open(path, "r", encoding="utf-8") as f:
            cookies = [c.strip() for c in f if c.strip()]
    except:
        print(Style.BRIGHT + Fore.RED + "[✗] File not found")
        print_stylish_line()
        input("[✔] Press Enter ")
        back()
        return

    for idx, cookie in enumerate(cookies, start=1):
        status, name, uid = check_cookie_eaad(cookie)

        if status == "valid":
            print(Style.BRIGHT + Fore.GREEN + f"[✓] #{idx} ▶ VALID")
            print(Style.BRIGHT + Fore.GREEN + f"    Name ▶ {name}")
            print(Style.BRIGHT + Fore.GREEN + f"    UID  ▶ {uid}")
        else:
            print(Style.BRIGHT + Fore.RED + f"[✗] #{idx} ▶ INVALID")

        print_stylish_line()

    print(Style.BRIGHT + Fore.CYAN + "[✓] Cookies check completed")
    print_stylish_line()
    input(Style.BRIGHT + Fore.MAGENTA + "[✔] Press Enter to go back ")
    back()

def cookies_checker_menu():
    print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" < Cookies Checker > ") + "━━━━━━━━━━━━━━━━━━━━━━╮")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[1]"  + bold_unicode(" Check Single Cookies").ljust(63) + Fore.YELLOW +"┃")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[2]"  + bold_unicode(" Check Multiple Cookies").ljust(63) + Fore.YELLOW +"┃")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[3]"  + bold_unicode(" Back to Menu").ljust(63) + Fore.YELLOW +"┃")
    print(Style.BRIGHT + Fore.YELLOW + "┃ " + Style.BRIGHT + Fore.GREEN +"[4]"  + bold_unicode(" Exit").ljust(63) + Fore.YELLOW +"┃")
    print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯" + Style.RESET_ALL)
    print_stylish_line()

    choice = input(Style.BRIGHT + INPUT_COLOR + "[?] Choose ▶ ")
    print_stylish_line()

    if choice == "1":
        check_single_cookie()
    elif choice == "2":
        check_multiple_cookies()
    elif choice == "3":
        back()
    elif choice == "4":
        exit()
    else:
        print(Style.BRIGHT + Fore.RED + "Invalid choice")
        print_stylish_line()
        cookies_checker_menu()
    
# Send Messages Logic
def send_messages(valid_tokens, thread_id, haters_name, messages, delay):
    start_time = time.time()
    print_stylish_line()

    message_idx = 0  # Start with the first message
    token_idx = 0  # Start with the first token

    while True:  # Infinite loop for continuous message sending
        # Get current token and message
        token = valid_tokens[token_idx][1]  # Get the token from valid tokens list
        account_name = valid_tokens[token_idx][2]  # Get the account name
        message = f"{haters_name} {messages[message_idx]}"  # Construct the message

        url = f'https://graph.facebook.com/v15.0/t_{thread_id}/'
        headers = {
            "Authorization": f"Bearer {token}",
            "User-Agent": random.choice(USER_AGENTS),
            "Content-Type": "application/json"
        }
        data = {"message": message}

        proxy = get_random_proxy()  # ✅ Proxy Will Be Used Here (Disabled for Now)

        try:
            response = requests.post(url, headers=headers, json=data, proxies=proxy)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print_stylish_line()
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Thread ID  ▶ {thread_id}")
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Sender     ▶ {account_name}")
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Time       ▶ {timestamp}")

            if response.status_code == 200:
                print(Style.BRIGHT + SUCCESS_COLOR + f"[✓] Status     ▶ Message Sent Successfully")
            else:
                print(Style.BRIGHT + ERROR_COLOR + f"[✗] Status     ▶ Message Failed ")

            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Message    ▶ {message}")
            print_stylish_line()

        except Exception as e:
            print(Style.BRIGHT + Fore.RED + f"[✗] Network Error▶ Retrying in {delay} seconds...")

        # Wait before sending the next message
        time.sleep(delay)

        # Update the message index and token index
        message_idx = (message_idx + 1) % len(messages)  # Move to next message, loop if end
        token_idx = (token_idx + 1) % len(valid_tokens)  # Move to next token, loop if end

        print(Style.BRIGHT + Fore.MAGENTA + "<=========== S4H1L B4B4 H3R3 ===========>")  # Loop back to start after all messages are sent

    end_time = time.time()
    print(Style.BRIGHT + Fore.CYAN + f"[✓] Process Completed in {end_time - start_time:.2f} seconds.")
    
# Send Comments Logic
def post_comments(valid_tokens, post_id, haters_name, comments, delay):
    start_time = time.time()
    print_stylish_line()

    comment_idx = 0
    token_idx = 0

    while True:
        # Current token & account
        token = valid_tokens[token_idx][1]
        account_name = valid_tokens[token_idx][2]

        comment = f"{haters_name} {comments[comment_idx]}"
        url = f'https://graph.facebook.com/v15.0/{post_id}/comments'

        headers = {
            "Authorization": f"Bearer {token}",
            "User-Agent": random.choice(USER_AGENTS),
            "Content-Type": "application/json"
        }

        data = {"message": comment}
        proxy = get_random_proxy()

        try:
            response = requests.post(
                url,
                headers=headers,
                json=data,
                proxies=proxy,
                timeout=20
            )

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print_stylish_line()

            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Post ID    ▶ {post_id}")
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Commenter  ▶ {account_name}")
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Time       ▶ {timestamp}")

            if response.status_code == 200:
                print(Style.BRIGHT + SUCCESS_COLOR + "[✓] Status     ▶ Comment Posted Successfully")
            else:
                print(Style.BRIGHT + ERROR_COLOR + "[✗] Status     ▶ Comment Post Failed")

            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Comment    ▶ {comment}")
            print_stylish_line()

        except Exception as e:
            # ✅ NETWORK ISSUE FIX
            print(
                Style.BRIGHT
                + Fore.RED
                + "[✗] Network Error ▶ Retrying immediately with SAME token..."
            )
            continue  # 🔥 delay + index increment dono skip

        # ✅ Delay sirf tab jab request attempt ho chuka ho
        time.sleep(delay)

        # ✅ Indices increment ONLY after successful attempt / API response
        comment_idx = (comment_idx + 1) % len(comments)
        token_idx = (token_idx + 1) % len(valid_tokens)

        print(Style.BRIGHT + Fore.MAGENTA + "<=========== S4H1L B4B4 H3R3 ===========>")

    end_time = time.time()
    print(
        Style.BRIGHT
        + Fore.CYAN
        + f"[✓] Process Completed in {end_time - start_time:.2f} seconds."
    )

# Print Start Time in Box with Cyan Title
def display_start_time():
    console = Console()
    start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    process_status = f"[•] Process Started At ▶ {start_time}"
    
    # Create title with Text for cyan color
    process_title = Text("< Process Start Time >", style="cyan")
    
    # Display the panel with the process start time and cyan title
    console.print(Panel(process_status, title=process_title, style="cyan", border_style="cyan", expand=True))
    
# Function to handle Ctrl+C gracefully
def handle_exit_signal(signal, frame):
    print(Style.BRIGHT + Fore.GREEN + "\n[✓] Thank you for using the tool. Exiting now...")
    sys.exit(0)

def main():
    banner()
    
    # Print Developer Info & IP Address Info in Cyan Box
    display_boxes()
    print_stylish_line() 
    print_stylish_line()    
    
    unique_key = get_unique_id()  # Function to generate unique key
    check_permission(unique_key)  # Check approval status
    
    # Register the signal handler
    signal.signal(signal.SIGINT, handle_exit_signal)

    # Print stylish line before password check
    print_stylish_line()

    if not check_password():
        return
    print_stylish_line()
    
    # Show menu after passing all checks
    show_menu()
    
def clear_screen():
    """Clears the screen"""
    os.system("clear" if os.name == "posix" else "cls")
    
# Colors
SUCCESS_COLOR = Fore.GREEN
ERROR_COLOR = Fore.RED
INFO_COLOR = Fore.CYAN
CYAN = Fore.CYAN
RED = Fore.RED
RESET = Style.RESET_ALL

# Extract UID from cookie
def extract_uid(cookie):
    match = re.search(r'c_user=(\d+)', cookie)
    return match.group(1) if match else "N/A"

# Wall function
def Wall():
    USER_AGENT = (
        "Mozilla/5.0 (Linux; Android 13; SM-S918B Build/TP1A.220624.014) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.207 Mobile Safari/537.36 "
        "[FB_IAB/FB4A;FBAV/470.1.0.61.109;]"
    )

    start_time = time.strftime("%Y-%m-%d %H:%M:%S")
    print(
        f"{CYAN}┏━━━━━━━━━━━━━━━━━━━━━━━━━━ < {BOLD}START TIME{RESET}{CYAN} > ━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        f"{WHITE}┃ [{BULLET}] {BOLD}{ARROW}  {start_time:<56}{RESET}   ┃\n"
        f"{CYAN}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{RESET}"
    )

    # Inputs
    print_stylish_line()
    cookie_file_path = input((Style.BRIGHT + INPUT_COLOR + "[•] Enter Cookies File Path ▶ "))
    print_stylish_line()
    post_id = input((Style.BRIGHT + INPUT_COLOR + "[•] Enter Facebook Post ID ▶ "))
    print_stylish_line()
    delay = int(input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Time Delay (Seconds) ▶ "))
    print_stylish_line()
    commenter_name = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Haters Name ▶ ")
    print_stylish_line()
    comment_file_path = input((Style.BRIGHT + INPUT_COLOR + "[•] Enter Comment File Path ▶ "))
    print_stylish_line()

    try:
        with open(cookie_file_path, 'r') as cfile:
            cookies_list = [line.strip() for line in cfile if line.strip()]
        with open(comment_file_path, 'r') as file:
            comments = [line.strip() for line in file if line.strip()]
    except:
        print_stylish_line()
        print(Style.BRIGHT + ERROR_COLOR + "[✗] File loading error. Check file paths.")
        print_stylish_line()
        return

    if not cookies_list or not comments:
        print_stylish_line()
        print(Style.BRIGHT + ERROR_COLOR + "[✗] Cookie or Comment list is empty!")
        print_stylish_line()
        return

    cookie_count = len(cookies_list)
    comment_index = 0

    while True:
        try:
            comment = comments[comment_index % len(comments)]
            cookie = cookies_list[comment_index % cookie_count]

            headers = {
                'User-Agent': USER_AGENT,
                'Cookie': cookie
            }

            res = requests.get("https://business.facebook.com/business_locations", headers=headers)
            match = re.search(r'(EAAG\w+)', res.text)
            if not match:
                print_stylish_line()
                print(Style.BRIGHT + ERROR_COLOR + f"[✗] Invalid And Expire  cookie #{(comment_index % cookie_count)+1}")
                print_stylish_line()
                comment_index += 1
                continue

            token = match.group(1)
            uid = extract_uid(cookie)
            full_comment = f"{commenter_name}: {comment}"
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

            data = {
                'message': full_comment,
                'access_token': token
            }

            response = requests.post(
                f"https://graph.facebook.com/{post_id}/comments/",
                data=data,
                headers=headers
            )

            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Post ID      ▶ {post_id}")
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Commenter ID ▶ {uid}")
            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Time         ▶ {timestamp}")

            if response.status_code == 200 and 'id' in response.json():
                print(Style.BRIGHT + SUCCESS_COLOR + f"[✓] Status       ▶ Comment Posted")
            else:
                print(Style.BRIGHT + ERROR_COLOR + f"[✗] Status       ▶ Comment Failed")
                print(Style.BRIGHT + ERROR_COLOR + f"[✗] Reason       ▶ {response.json().get('error', {}).get('message', 'Unknown error')}")

            print(Style.BRIGHT + SUCCESS_COLOR + f"[•] Comment      ▶ {full_comment}")
            print_stylish_line()

            comment_index += 1
            time.sleep(delay)

        except KeyboardInterrupt:
            print(Style.BRIGHT + ERROR_COLOR + "\n[!] Exiting by user.")
            break
        except Exception as e:
            print(Style.BRIGHT + ERROR_COLOR + f"[!] Unexpected Error: {e}")
            time.sleep(2)
            continue    

def comment_by_page():
    import os, sys, time, uuid, shutil, tempfile, signal, atexit
    import requests
    from colorama import Fore, Style

    GRAPH_VERSION = "v15.0"

    print_stylish_line()
    print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" P0ST COMMENT USING PAGE ") + "━━━━━━━━━━━━━━━━━━━━╮")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟" + bold_unicode(" This Is Advanced Post Comment Tool").ljust(65) + Fore.BLUE + "┃")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟" + bold_unicode(" Input Facebook USER Token File (Pages Token Auto Extract)").ljust(65) + Fore.BLUE + "┃")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟" + bold_unicode(" Only 2 Page Tokens Per User I'd Will Be Used").ljust(65) + Fore.BLUE + "┃")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟" + bold_unicode(" Facebook Id Without Pages Will Be Skipped Automatically").ljust(65) + Fore.BLUE + "┃")
    print(Style.BRIGHT + Fore.BLUE + "┃ " + Style.BRIGHT + Fore.GREEN + "➟" + bold_unicode(" Page Tokens Are Temporary & Deleted On Exit").ljust(65) + Fore.BLUE + "┃")
    print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯" + Style.RESET_ALL)
    print_stylish_line()

    # ---------------- INPUTS ----------------
    user_token_file = input(
        Style.BRIGHT + Fore.YELLOW + "[•] Enter Facebook User I'd Token file ▶ "
    ).strip()
    print_stylish_line()

    if not os.path.isfile(user_token_file):
        print(Style.BRIGHT + Fore.RED + "[✗] User token file not found")
        print_stylish_line()
        return

    post_id = input(
        Style.BRIGHT + Fore.YELLOW + "[•] Enter POST ID ▶ "
    ).strip()
    print_stylish_line()

    haters_name = input(
        Style.BRIGHT + Fore.YELLOW + "[•] Enter Haters Name ▶ "
    ).strip()
    print_stylish_line()

    comment_file = input(
        Style.BRIGHT + Fore.YELLOW + "[•] Enter COMMENT file ▶ "
    ).strip()
    print_stylish_line()

    if not os.path.isfile(comment_file):
        print(Style.BRIGHT + Fore.RED + "[✗] Comment file not found")
        print_stylish_line()
        return

    with open(comment_file, "r", encoding="utf-8") as f:
        comments = [x.strip() for x in f if x.strip()]

    if not comments:
        print(Style.BRIGHT + Fore.RED + "[✗] Comment file empty")
        print_stylish_line()
        return

    try:
        delay = float(
            input(Style.BRIGHT + Fore.YELLOW + "[•] Enter Delay ▶ ").strip()
        )
        print_stylish_line()
    except:
        print(Style.BRIGHT + Fore.RED + "[✗] Invalid delay")
        return

    # ---------------- TEMP FILE ----------------
    run_id = str(uuid.uuid4())
    temp_dir = tempfile.mkdtemp(prefix=f"page_tokens_{run_id}_")
    temp_page_file = os.path.join(temp_dir, "page_tokens.txt")

    def cleanup():
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)

    signal.signal(signal.SIGINT, lambda *_: (cleanup(), sys.exit()))
    signal.signal(signal.SIGTERM, lambda *_: (cleanup(), sys.exit()))
    atexit.register(cleanup)

    # ---------------- LOAD USER TOKENS ----------------
    with open(user_token_file, "r", encoding="utf-8") as f:
        user_tokens = [x.strip() for x in f if x.strip()]

    valid_tokens = []
    position = 1

    print_stylish_line()
    print(Style.BRIGHT + Fore.MAGENTA + "[•] Extracting PAGE TOKENS (max 2 per user)")
    print_stylish_line()
    print_stylish_line()

    # ---------------- PROCESS USER TOKENS ----------------
    for idx, user_token in enumerate(user_tokens, start=1):

        try:
            me = requests.get(
                f"https://graph.facebook.com/{GRAPH_VERSION}/me",
                params={"access_token": user_token, "fields": "id,name"},
                timeout=10
            ).json()
        except:
            print(Style.BRIGHT + Fore.RED + f"Token={idx} [✗] network error → skipped")
            continue

        if "id" not in me:
            print(Style.BRIGHT + Fore.RED + f"Token={idx} [✗] invalid token → skipped")
            continue

        user_name = me.get("name", "Unknown")

        try:
            pages_res = requests.get(
                f"https://graph.facebook.com/{GRAPH_VERSION}/me/accounts",
                params={"access_token": user_token},
                timeout=10
            ).json()
        except:
            print(Style.BRIGHT + Fore.RED + f"Token={idx} [✗] {user_name} → page fetch error → skipped")
            continue

        pages = pages_res.get("data", [])

        if not pages:
            print(Style.BRIGHT + Fore.YELLOW + f"Token={idx} [•] {user_name} → NO pages → skipped")
            continue

        used = 0
        for page in pages:
            if used == 2:
                break

            page_token = page.get("access_token")
            page_name = page.get("name", "Page")

            if not page_token:
                continue

            valid_tokens.append((position, page_token, page_name))
            position += 1
            used += 1

        print(Style.BRIGHT + Fore.GREEN + f"Token={idx} [✓] {user_name} → pages used: {used}")

    if not valid_tokens:
        print(Style.BRIGHT + Fore.RED + "[✗] No page tokens found")
        cleanup()
        return

    # ---------------- SAVE OPTION ----------------
    print_stylish_line()
    save = input(Style.BRIGHT + Fore.CYAN + "[?] Save page tokens to /sdcard/page_tokens ? (y/n) ▶ ").lower()

    if save == "y":
        save_dir = "/sdcard/page_tokens"
        os.makedirs(save_dir, exist_ok=True)
        save_path = os.path.join(save_dir, "page_tokens.txt")

        with open(save_path, "w", encoding="utf-8") as f:
            for t in valid_tokens:
                f.write(t[1] + "\n")

        print(Style.BRIGHT + Fore.GREEN + f"[✓] Saved ▶ {save_path}")
    else:
        print(Style.BRIGHT + Fore.YELLOW + "[•] Temporary tokens will be deleted on exit")

    print_stylish_line()
    print(Style.BRIGHT + Fore.GREEN + "[✓] Starting COMMENT POST using PAGE TOKENS")
    print_stylish_line()

    # ---------------- CALL ORIGINAL FUNCTION ----------------
    post_comments(
        valid_tokens=valid_tokens,
        post_id=post_id,
        haters_name=haters_name,
        comments=comments,
        delay=delay
    )

def start_convo():
    print(Style.BRIGHT + Fore.CYAN + "╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + bold_unicode(" Convo Tool ") + "━━━━━━━━━━━━━━━━━━━━━━━━━━╮")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.BLUE +"➟"  + bold_unicode(" This Is Adwanced Convo Tool").ljust(65) + Fore.GREEN +"┃")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.BLUE + "➟"  + bold_unicode(" Enter Correct Input And Correct File Paths").ljust(65) + Fore.GREEN + "┃")
    print(Style.BRIGHT + Fore.GREEN + "┃ " + Style.BRIGHT + Fore.BLUE + "➟"  + bold_unicode(" Use Multiple Token For Avoiding Bot Detection").ljust(65) + Fore.GREEN + "┃")
    print(Style.BRIGHT + Fore.CYAN + "╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯"+ Style.RESET_ALL)	
    print_stylish_line()
    token_file = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Token File Path ▶ ")
    print_stylish_line()

    thread_id = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Conversation (Thread) ID ▶ ")
    print_stylish_line()

    haters_name = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Haters Name ▶ ")
    print_stylish_line()

    message_file = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Message File Path ▶ ")
    print_stylish_line()

    delay = int(input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Time Delay (Seconds) ▶ z"))
    print_stylish_line()

    valid_tokens, invalid_tokens = validate_tokens(token_file)

    if not valid_tokens:
        print(Style.BRIGHT + Fore.RED + "[X] No valid tokens found. Exiting...")
        return

    with open(message_file, "r") as file:
        messages = [msg.strip() for msg in file.readlines()]

    if not messages:
        print(Style.BRIGHT + Fore.RED + "[✗] No messages found. Exiting...")
        return

    display_start_time()  # Display Start Time Box
     
    send_messages(valid_tokens, thread_id, haters_name, messages, delay)  

def start_loader():
    token_file = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Token File Path ▶ ")
    print_stylish_line()

    post_id = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Facebook Post ID ▶ ")
    print_stylish_line()

    haters_name = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Haters Name ▶ ")
    print_stylish_line()

    comment_file = input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Comment File Path ▶ ")
    print_stylish_line()

    delay = int(input(Style.BRIGHT + INPUT_COLOR + "[•] Enter Time Delay (Seconds) ▶ "))
    print_stylish_line()

# Validate tokens from the given token file
    valid_tokens, invalid_tokens = validate_tokens(token_file)

# Check if valid tokens exist
    if not valid_tokens:
       print(Style.BRIGHT + Fore.RED + "[✗] No valid tokens found. Exiting...")
       exit()

# Read comments from the given file
    with open(comment_file, "r") as file:
      comments = [comment.strip() for comment in file.readlines()]

# Check if comments exist
    if not comments:
      print(Style.BRIGHT + Fore.RED + "[✗] No comments found. Exiting...")
      exit()

# Display Start Time Box
    display_start_time()  

# Call the function to start posting comments
    post_comments(valid_tokens, post_id, haters_name, comments, delay)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\033[1;31m[!] Process Stopped by User!\033[0m")
        sys.exquote 