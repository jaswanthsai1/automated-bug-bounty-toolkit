import os
import subprocess

def ensure_output_dir(domain):
    path = os.path.join("output", domain)
    os.makedirs(path, exist_ok=True)

def run_subfinder(domain):
    print(f"[Recon] Running subfinder on {domain}")
    output_file = f"output/{domain}/subfinder.txt"
    try:
        subprocess.run(["subfinder", "-d", domain, "-o", output_file])
    except KeyboardInterrupt:
        print("[!] Subfinder scan interrupted by user")
    return output_file

def run_amass(domain):
    print(f"[Recon] Running amass on {domain}")
    output_file = f"output/{domain}/amass.txt"
    try:
        subprocess.run(["amass", "enum", "-d", domain, "-o", output_file])
    except KeyboardInterrupt:
        print("[!] Amass scan interrupted by user")
    return output_file

def probe_alive(file):
    print(f"[Recon] Probing alive hosts from {file}")
    alive_file = file.replace(".txt", "_alive.txt")
    try:
        subprocess.run(["httprobe", "<", file, ">", alive_file], shell=True)
    except KeyboardInterrupt:
        print("[!] httprobe scan interrupted by user")
    return alive_file

def check_takeover(file):
    print(f"[Recon] Checking for subdomain takeover in {file}")
    try:
        with open(file) as f:
            for line in f:
                host = line.strip()
                # Add your takeover check logic here
                print(f"[Takeover] Checking {host} ...")
    except KeyboardInterrupt:
        print("[!] Subdomain takeover check interrupted by user")
