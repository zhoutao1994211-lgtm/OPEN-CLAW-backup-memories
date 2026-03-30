import os
import urllib.request

# Use China proxy
os.environ["HTTP_PROXY"] = "http://127.0.0.1:10808"
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:10808"

from huggingface_hub import hf_hub_download

local_dir = r"C:\Users\Administrator\ComfyUI\models\checkpoints"
filename = "flux1-schnell-fp8.safetensors"
target = os.path.join(local_dir, filename)

if os.path.exists(target):
    size_gb = os.path.getsize(target) / 1e9
    print(f"File already exists: {target} ({size_gb:.2f} GB)", flush=True)
else:
    print(f"Downloading {filename} (17.24 GB) via proxy...", flush=True)
    print(f"Target: {target}", flush=True)

try:
    path = hf_hub_download(
        repo_id="Comfy-Org/flux1-schnell",
        filename=filename,
        local_dir=local_dir,
        local_dir_use_symlinks=False,
    )
    final_size = os.path.getsize(path) / 1e9
    print(f"SUCCESS! File: {path} ({final_size:.2f} GB)", flush=True)
except Exception as e:
    print(f"ERROR: {str(e)}", flush=True)
    import sys
    sys.exit(1)
