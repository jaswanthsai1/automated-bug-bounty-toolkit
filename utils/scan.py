import subprocess

def run_nmap(host, domain):
    print(f"[Scan] Running nmap on {host}")
    try:
        subprocess.run(["nmap", "-sV", host])
    except KeyboardInterrupt:
        print("[!] Nmap scan interrupted by user")

def run_whatweb(host, domain):
    print(f"[Scan] Running whatweb on {host}")
    try:
        subprocess.run(["whatweb", host])
    except KeyboardInterrupt:
        print("[!] WhatWeb scan interrupted by user")

def run_nuclei(host, domain):
    print(f"[Scan] Running nuclei on {host}")
    try:
        subprocess.run(["nuclei", "-u", host])
    except KeyboardInterrupt:
        print("[!] Nuclei scan interrupted by user")

def run_ffuf(host, wordlist, domain):
    print(f"[Scan] Running ffuf on {host} with wordlist {wordlist}")
    try:
        subprocess.run(["ffuf", "-u", f"http://{host}/FUZZ", "-w", wordlist])
    except KeyboardInterrupt:
        print("[!] Ffuf scan interrupted by user")
