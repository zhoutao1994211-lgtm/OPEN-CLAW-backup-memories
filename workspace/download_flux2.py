import requests
import os
import sys

url = "https://huggingface.co/Comfy-Org/flux1-schnell/resolve/main/flux1-schnell-fp8.safetensors"
proxies = {
    "http": "http://127.0.0.1:10808",
    "https": "http://127.0.0.1:10808"
}

local_path = r"C:\Users\Administrator\ComfyUI\models\checkpoints\flux1-schnell-fp8.safetensors"

# Check if file exists and get its size for resume
existing_size = 0
if os.path.exists(local_path):
    existing_size = os.path.getsize(local_path)
    print(f"Resuming from {existing_size:,} bytes ({existing_size/1e9:.2f} GB)", flush=True)

headers = {}
if existing_size > 0:
    headers["Range"] = f"bytes={existing_size}-"

print(f"Downloading to: {local_path}", flush=True)
print(f"File size: 17.24 GB", flush=True)

try:
    response = requests.get(url, headers=headers, proxies=proxies, stream=True, timeout=30, verify=False)
    
    if response.status_code == 302:
        # Redirect - follow it
        redirect_url = response.headers.get("Location")
        print(f"Following redirect to: {redirect_url[:80]}...", flush=True)
        response = requests.get(redirect_url, headers=headers, proxies=proxies, stream=True, timeout=30, verify=False)
    
    print(f"Status: {response.status_code}", flush=True)
    
    if response.status_code not in (200, 206):
        print(f"ERROR: Unexpected status code {response.status_code}", flush=True)
        print(response.text[:500], flush=True)
        sys.exit(1)
    
    total_size = int(response.headers.get("Content-Length", 0)) + existing_size
    print(f"Content-Length: {total_size:,} bytes ({total_size/1e9:.2f} GB)", flush=True)
    
    mode = "ab" if existing_size > 0 else "wb"
    with open(local_path, mode) as f:
        downloaded = existing_size
        chunk_size = 1024 * 1024  # 1MB chunks
        for chunk in response.iter_content(chunk_size=chunk_size):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                if downloaded % (100 * 1024 * 1024) < chunk_size:  # Print every 100MB
                    pct = (downloaded / total_size * 100) if total_size > 0 else 0
                    print(f"Downloaded: {downloaded/1e9:.2f} GB ({pct:.1f}%)", flush=True)
    
    final_size = os.path.getsize(local_path)
    print(f"SUCCESS! Final size: {final_size/1e9:.2f} GB", flush=True)
    
except Exception as e:
    print(f"ERROR: {str(e)}", flush=True)
    import traceback
    traceback.print_exc()
    sys.exit(1)
