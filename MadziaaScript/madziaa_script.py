#!/usr/bin/env python3
import sys
import subprocess
import os
import socket
import platform
import hashlib
import base64
import requests
import dns.resolver
import whois

# ======== AUTO-INSTALACJA BIBLIOTEK ======== #
wymagane_paczki = [
    "requests",
    "dnspython",
    "python-whois"
]

for paczka in wymagane_paczki:
    try:
        __import__(paczka.replace('-', '_').replace('python_', ''))
    except ImportError:
        print(f"[!] Brakuje: {paczka} – instaluję...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", paczka])

# ======== ASCII LOGO ======== #
def banner():
    print(""" 
.----.   @   @
/ .-"-.`.  /v/
| | '\ \ \_/ )
,--| |--|  / /
'--' '--' ( (
           \_)
MadziaaScript v2.0 – tylko do EDU/testów!
""")

# ======== POMOC ======== #
def pomoc():
    print("""
DOSTĘPNE KOMENDY:

  pomoc                         - pokazuje tą listę
  info                          - info o systemie
  czysc                         - czyści ekran
  wyjdz                         - wychodzi z programu

  skanuj <ip>                   - skan popularnych portów
  ping <ip>                     - pingowanie hosta
  whois <domena>                - dane WHOIS
  dns <domena>                  - rekordy DNS
  ip <domena>                   - znajdź adres IP domeny
  headers <url>                 - nagłówki HTTP
  http <url>                    - pobierz kod HTTP strony
  robots <url>                  - sprawdź robots.txt
  hash <typ> <tekst>            - generuj hash (md5, sha1, sha256)
  base64_encode <tekst>         - koduj base64
  base64_decode <tekst>         - dekoduj base64
""")

# ======== FUNKCJE SYSTEMOWE ======== #
def czysc():
    os.system("cls" if os.name == "nt" else "clear")

def info():
    print(f"""
[+] System:        {platform.system()}
[+] Wersja:        {platform.version()}
[+] Architektura:  {platform.machine()}
[+] Hostname:      {platform.node()}
[+] Python:        {platform.python_version()}
""")

# ======== FUNKCJE SIECIOWE ======== #
def skanuj(ip):
    print(f"[+] Skanowanie portów na {ip}...")
    ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3389]
    for port in ports:
        try:
            s = socket.socket()
            s.settimeout(0.5)
            if s.connect_ex((ip, port)) == 0:
                print(f"    [OTWARTY] Port {port}")
            s.close()
        except:
            pass

def ping(ip):
    print(f"[+] Pingowanie {ip}...")
    count = "4"
    cmd = ["ping", "-c", count, ip] if os.name != "nt" else ["ping", "-n", count, ip]
    subprocess.call(cmd)

def whois_lookup(domain):
    try:
        info = whois.whois(domain)
        print(info)
    except Exception as e:
        print(f"[BŁĄD WHOIS] {e}")

def dns_lookup(domain):
    try:
        for qtype in ['A', 'MX', 'TXT']:
            print(f"\n[+] Rekordy {qtype}:")
            answers = dns.resolver.resolve(domain, qtype)
            for rdata in answers:
                print(f"  {rdata}")
    except Exception as e:
        print(f"[BŁĄD DNS] {e}")

def ip_lookup(domain):
    try:
        ip = socket.gethostbyname(domain)
        print(f"[+] IP dla {domain}: {ip}")
    except Exception as e:
        print(f"[BŁĄD] {e}")

def headers(url):
    try:
        r = requests.get(url)
        for k, v in r.headers.items():
            print(f"{k}: {v}")
    except:
        print("[BŁĄD] Nie można pobrać nagłówków.")

def http_status(url):
    try:
        r = requests.get(url)
        print(f"[+] Status: {r.status_code}")
    except Exception as e:
        print(f"[BŁĄD] {e}")

def robots(url):
    if not url.endswith("/"):
        url += "/"
    robots_url = url + "robots.txt"
    try:
        r = requests.get(robots_url)
        if r.status_code == 200:
            print(r.text)
        else:
            print(f"[!] Brak robots.txt ({r.status_code})")
    except Exception as e:
        print(f"[BŁĄD] {e}")

# ======== HASHOWANIE I KODOWANIE ======== #
def hash_gen(typ, tekst):
    tekst = tekst.encode()
    if typ == "md5":
        print(hashlib.md5(tekst).hexdigest())
    elif typ == "sha1":
        print(hashlib.sha1(tekst).hexdigest())
    elif typ == "sha256":
        print(hashlib.sha256(tekst).hexdigest())
    else:
        print("[BŁĄD] Nieznany typ hasha (md5, sha1, sha256)")

def base64_encode(tekst):
    print(base64.b64encode(tekst.encode()).decode())

def base64_decode(tekst):
    try:
        print(base64.b64decode(tekst.encode()).decode())
    except:
        print("[BŁĄD] Nieprawidłowy tekst base64")

# ======== GŁÓWNA PĘTLA ======== #
def main():
    banner()
    pomoc()
    while True:
        try:
            cmd = input("\n[madziaa@narzedzie]$ ").strip()
            if not cmd:
                continue
            args = cmd.split()
            polecenie = args[0].lower()

            if polecenie == "pomoc":
                pomoc()
            elif polecenie == "info":
                info()
            elif polecenie == "czysc":
                czysc()
            elif polecenie == "wyjdz":
                print("[*] Do zobaczenia!")
                break
            elif polecenie == "skanuj" and len(args) == 2:
                skanuj(args[1])
            elif polecenie == "ping" and len(args) == 2:
                ping(args[1])
            elif polecenie == "whois" and len(args) == 2:
                whois_lookup(args[1])
            elif polecenie == "dns" and len(args) == 2:
                dns_lookup(args[1])
            elif polecenie == "ip" and len(args) == 2:
                ip_lookup(args[1])
            elif polecenie == "headers" and len(args) == 2:
                headers(args[1])
            elif polecenie == "http" and len(args) == 2:
                http_status(args[1])
            elif polecenie == "robots" and len(args) == 2:
                robots(args[1])
            elif polecenie == "hash" and len(args) == 3:
                hash_gen(args[1], args[2])
            elif polecenie == "base64_encode" and len(args) == 2:
                base64_encode(args[1])
            elif polecenie == "base64_decode" and len(args) == 2:
                base64_decode(args[1])
            else:
                print("[!] Nieznane polecenie. Wpisz 'pomoc'.")
        except KeyboardInterrupt:
            print("\n[*] Zamykanie...")
            break

if __name__ == "__main__":
    main()
