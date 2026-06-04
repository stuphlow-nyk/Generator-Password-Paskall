import socket
import os

# Color codes
green = '\033[32m'
rst = '\033[0m'
ppl = '\033[7m'
org = '\033[33m'
blue = '\033[1;34m'
bright_green = '\033[1;32m'
red = '\033[1;31m'

# Clear terminal screen
os.system("clear" if os.name == "posix" else "cls")

print(f"{bright_green}={rst}" * 60)
print(f"{ppl}NSLOOKUP EDITED NEW VERSION 0.5{rst}")
print(f"{bright_green}          Version 0.5{rst}")
print(f"{bright_green}        GitHub: stuphlow{rst}")
print(f"{bright_green}   By: Guilherme Pinto Pedoca{rst}\n")

# User input
url = input("\nEnter the domain (e.g., target.com): ")

print(f"\n{blue}[+] Querying DNS servers for: {url}...{rst}")

try:
    ff = socket.gethostbyname(url)
    hosp = socket.getfqdn(url)

    print(f"\n{blue}  -- TARGET FOUND --{rst}")
    print(f"{blue}[OK] DOMAIN: {bright_green}{url}{rst}")
    print(f"{blue}[OK] HOSTED AT: {bright_green}{hosp}{rst}")
    print(f"{blue}[OK] IP ADDRESS: {bright_green}{ff}{rst}")

except socket.gaierror:
    print(f"{red}[!] Error: Could not resolve the domain.\n[!] Please check your connection or syntax.{rst}")

print(f"{bright_green}={rst}" * 60)
