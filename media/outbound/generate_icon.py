#!/usr/bin/env python3
"""Direct Jimeng API call with base64 image support"""
import base64
import json
import os
import sys
import time
import requests
from pathlib import Path

script_dir = Path(__file__).parent
sys.path.insert(0, str(script_dir))

from volcengine_signer import VolcengineSigner

ACCESS_KEY = "AKLTN2JmMTRiMmM5NTA1NDg3NTkxNjNhMzI0OWExYjkxOWY"
SECRET_KEY = "TmpFeE1qY3paV00wWm1JNU5EWXdZamt6TnpReE5qQTFNRGsyWlRoak9UTQ=="
BASE_URL = "https://visual.volcengineapi.com"
REGION = "cn-north-1"
SERVICE = "cv"
API_VERSION = "2022-08-31"
REQ_KEY = "jimeng_t2i_v40"

def make_signed_request(method, path, headers, body, access_key, secret_key):
    query_params = {"Action": "CVSync2AsyncSubmitTask", "Version": API_VERSION}
    body_bytes = json.dumps(body).encode("utf-8")
    
    signed_headers = VolcengineSigner.sign_request(
        method=method,
        url=path,
        headers=headers,
        body=body_bytes,
        access_key=access_key,
        secret_key=secret_key,
        service=SERVICE,
        region=REGION,
        query_params=query_params,
    )
    return signed_headers, query_params

def submit_task(prompt, image_base64=None, size="2K"):
    from urllib.parse import urlparse
    
    parsed_url = urlparse(BASE_URL)
    path = parsed_url.path or "/"
    
    headers = {
        "Content-Type": "application/json",
        "Host": parsed_url.netloc,
    }
    
    body = {
        "req_key": REQ_KEY,
        "prompt": prompt,
        "scale": 0.5,
    }
    
    size_map = {"1K": 1048576, "2K": 4194304, "4K": 16777216}
    if size in size_map:
        body["size"] = size_map[size]
    
    if image_base64:
        body["image_urls"] = [f"data:image/jpeg;base64,{image_base64}"]
    
    body_bytes = json.dumps(body).encode("utf-8")
    
    signed_headers = VolcengineSigner.sign_request(
        method="POST",
        url=path,
        headers=headers,
        body=body_bytes,
        access_key=ACCESS_KEY,
        secret_key=SECRET_KEY,
        service=SERVICE,
        region=REGION,
        query_params={"Action": "CVSync2AsyncSubmitTask", "Version": API_VERSION},
    )
    
    resp = requests.post(
        BASE_URL,
        params={"Action": "CVSync2AsyncSubmitTask", "Version": API_VERSION},
        data=body_bytes,
        headers=signed_headers,
        timeout=120,
    )
    result = resp.json()
    print(f"Submit response: {json.dumps(result, ensure_ascii=False)}", file=sys.stderr)
    
    if result.get("code") != 10000:
        return None, result.get("message", str(result))
    
    task_id = result.get("data", {}).get("task_id")
    return task_id, None

def query_task(task_id):
    from urllib.parse import urlparse
    
    parsed_url = urlparse(BASE_URL)
    path = parsed_url.path or "/"
    
    headers = {
        "Content-Type": "application/json",
        "Host": parsed_url.netloc,
    }
    
    body = {
        "req_key": REQ_KEY,
        "task_id": task_id,
        "req_json": json.dumps({"return_url": True}),
    }
    
    body_bytes = json.dumps(body).encode("utf-8")
    
    signed_headers = VolcengineSigner.sign_request(
        method="POST",
        url=path,
        headers=headers,
        body=body_bytes,
        access_key=ACCESS_KEY,
        secret_key=SECRET_KEY,
        service=SERVICE,
        region=REGION,
        query_params={"Action": "CVSync2AsyncGetResult", "Version": API_VERSION},
    )
    
    resp = requests.post(
        BASE_URL,
        params={"Action": "CVSync2AsyncGetResult", "Version": API_VERSION},
        data=body_bytes,
        headers=signed_headers,
        timeout=120,
    )
    return resp.json()

def main():
    img_path = r"C:\Users\Administrator\.openclaw\media\inbound\dd1a71e2-8679-4328-9bdc-7976fe632b44.jpg"
    with open(img_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode()
    print(f"Image base64 length: {len(img_b64)}", file=sys.stderr)
    
    prompt = "3D app icon, rounded square shape, orange gradient background, glass-like translucent outer shell, white V-shape symbol centered replacing AI letters, 3D matte white finish with soft drop shadows and floating effect, clean minimal design, premium glass morphism style, high detail, 4K"
    
    task_id, err = submit_task(prompt, img_b64, size="2K")
    if err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Task ID: {task_id}", file=sys.stderr)
    
    for i in range(60):
        result = query_task(task_id)
        status = result.get("data", {}).get("status", "")
        print(f"Status: {status} (attempt {i+1})", file=sys.stderr)
        
        if status == "done":
            urls = result.get("data", {}).get("image_urls", [])
            print(json.dumps({"success": True, "images": urls}))
            return
        elif status == "failed":
            print(f"Failed: {json.dumps(result, ensure_ascii=False)}", file=sys.stderr)
            sys.exit(1)
        
        time.sleep(3)
    
    print("Timeout", file=sys.stderr)
    sys.exit(1)

if __name__ == "__main__":
    main()
