import os

def ensure_output_dir(domain):
    path = os.path.join("output", domain)
    os.makedirs(path, exist_ok=True)
    return path
