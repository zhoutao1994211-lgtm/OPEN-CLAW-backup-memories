import requests
import os
import sys
import time

url = "https://huggingface.co/Comfy-Org/flux1-schnell/resolve/main/flux1-schnell-fp8.safetensors"
proxies = {
    "http": "http://127.0.0.1:10808",
    "https": "http://127.0.0.1:10808"
}

local_path = r"C:\Users\Administrator\ComfyUI\models\checkpoints\flux1-schnell-fp8.safetensors"
CHUNK_SIZE = 10 * 1024 * 1024  # 10MB
EXPECTED_SIZE = 17236328572  # 17.24 GB

# Check existing
existing_size = 0
if os.path.exists(local_path):
    existing_size = os.path.getsize(local_path)
    print(f"Existing file: {existing_size/1e9:.2f} GB", flush=True)

if existing_size >= EXPECTED_SIZE * 0.99:
    print(f"File already complete! ({existing_size/1e9:.2f} GB)", flush=True)
else:
    print(f"Downloading: {local_path}", flush=True)
    print(f"Target: 17.24 GB | Existing: {existing_size/1e9:.2f} GB", flush=True)
    
    headers = {}
    start_pos = existing_size
    
    with requests.get(url, headers=headers, proxies=proxies, stream=True, timeout=30, verify=False) as r:
        if r.status_code == 302:
            url = r.headers.get("Location")
            print(f"Redirect to: {url[:60]}...", flush=True)
            r = requests.get(url, headers=headers, proxies=proxies, stream=True, timeout=30, verify=False)
        
        total_size = int(r.headers.get("Content-Length", 0)) + existing_size
        print(f"Content-Length: {total_size/1e9:.2f} GB", flush=True)
        
        mode = "ab" if existing_size > 0 else "wb"
        downloaded = existing_size
        retries = 3
        
        with open(local_path, mode) as f:
            for chunk in r.iter_content(chunk_size=CHUNK_SIZE):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    pct = downloaded / total_size * 100 if total_size > 0 else 0
                    if downloaded % (100 * 1024 * 1024) < CHUNK_SIZE:
                        print(f"  {downloaded/1e9:.2f} GB / {total_size/1e9:.2f} GB ({pct:.1f}%)", flush=True)
    
    final = os.path.getsize(local_path)
    print(f"Done: {final/1e9:.2f} GB", flush=True)
