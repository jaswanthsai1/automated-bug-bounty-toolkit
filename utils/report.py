import os

def generate_report(domain, hosts=[], make_pdf=False):
    md_file = os.path.join("output", domain, "report.md")
    os.makedirs(os.path.dirname(md_file), exist_ok=True)
    with open(md_file, "w") as f:
        f.write(f"# Scan Report for {domain}\n\n")
        for host in hosts:
            f.write(f"## Host: {host}\n")
            # Subdomain scan results
            for scan_file in ["subfinder.txt", "amass.txt"]:
                path = os.path.join("output", domain, scan_file)
                if os.path.exists(path):
                    f.write(f"### {scan_file}\n")
                    with open(path, "r") as ff:
                        f.write(ff.read() + "\n")
            # Takeover results
            takeover_file = os.path.join("output", domain, "takeover.txt")
            if os.path.exists(takeover_file):
                f.write("### Subdomain Takeover\n")
                with open(takeover_file, "r") as tf:
                    f.write(tf.read() + "\n")
        f.write("\n---\n")
    print(f"[Report] Markdown report generated: {md_file}")
