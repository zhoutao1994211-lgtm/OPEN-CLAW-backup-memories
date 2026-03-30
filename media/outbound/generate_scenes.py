import sys, json, time, requests
from urllib.parse import urlparse
sys.path.insert(0, r'C:\Users\Administrator\.agents\skills\jimeng-api-image-gen\scripts')
from volcengine_signer import VolcengineSigner

AK = 'AKLTN2JmMTRiMmM5NTA1NDg3NTkxNjNhMzI0OWExYjkxOWY'
SK = 'TmpFeE1qY3paV00wWm1JNU5EWXdZamt6TnpReE5qQTFNRGsyWlRoak9UTQ=='

scenes = [
    {
        'name': 'office_lounge',
        'prompt': 'Hyperrealistic 3D render, modern Google-style open office lounge, colorful concentric circle wall mural on main wall with overlapping circles in vibrant purple royal blue golden yellow and bright orange with white glowing centers, abstract geometric art, ultra detailed photorealistic, bright airy interior with floor-to-ceiling windows, natural daylight, casual modern furniture bean bags standing desks, young creative team, vibrant workplace, 4K'
    },
    {
        'name': 'corridor',
        'prompt': 'Hyperrealistic 3D render, modern tech company office corridor, colorful abstract wall mural covering entire wall with overlapping concentric circles in purple blue yellow orange with white centers, Google-inspired playful aesthetic, bright white office interior, floor-to-ceiling windows, minimalist furniture, photorealistic, 4K'
    },
    {
        'name': 'meeting_room',
        'prompt': 'Hyperrealistic 3D render, modern Google-style meeting room, vibrant wall mural with overlapping concentric circles in purple violet navy cyan yellow gold orange, white glowing centers, abstract geometric art on all walls, glass walls modern chairs, bright creative workspace, photorealistic ultra detailed, 4K'
    },
    {
        'name': 'pantry',
        'prompt': 'Hyperrealistic 3D render, modern tech company pantry break room, colorful concentric circle wall art graphic in purple blue cyan yellow orange overlapping rings, Google-inspired vibrant aesthetic, modern kitchen counter bar stools string lights plants, bright interior natural daylight, photorealistic, 4K'
    },
]

pu = urlparse('https://visual.volcengineapi.com')
headers_base = {'Content-Type': 'application/json', 'Host': pu.netloc}

def submit_and_poll(scene):
    prompt = scene['prompt']
    body = {
        'req_key': 'jimeng_t2i_v40',
        'prompt': prompt,
        'scale': 0.5,
        'size': 4194304,
        'force_single': True,
    }
    body_bytes = json.dumps(body).encode('utf-8')
    signed = VolcengineSigner.sign_request(
        'POST', pu.path or '/', headers_base, body_bytes, AK, SK, 'cv', 'cn-north-1',
        {'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}
    )
    resp = requests.post('https://visual.volcengineapi.com', params={'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}, data=body_bytes, headers=signed, timeout=60)
    result = resp.json()
    task_id = result.get('data', {}).get('task_id')
    if not task_id:
        print(f"  Submit failed for {scene['name']}: {json.dumps(result, ensure_ascii=False)}", flush=True)
        return None

    print(f"  {scene['name']}: task_id={task_id}", flush=True)

    for i in range(60):
        time.sleep(4)
        body2 = {
            'req_key': 'jimeng_t2i_v40',
            'task_id': task_id,
            'req_json': json.dumps({'return_url': True}),
        }
        body2_bytes = json.dumps(body2).encode('utf-8')
        signed2 = VolcengineSigner.sign_request(
            'POST', pu.path or '/', headers_base, body2_bytes, AK, SK, 'cv', 'cn-north-1',
            {'Action': 'CVSync2AsyncGetResult', 'Version': '2022-08-31'}
        )
        resp2 = requests.post('https://visual.volcengineapi.com', params={'Action': 'CVSync2AsyncGetResult', 'Version': '2022-08-31'}, data=body2_bytes, headers=signed2, timeout=60)
        r2 = resp2.json()
        status = r2.get('data', {}).get('status', '')
        print(f"    poll {i+1}: {status}", flush=True)
        if status == 'done':
            urls = r2.get('data', {}).get('image_urls', [])
            if urls:
                return urls[0]
        elif status == 'failed':
            print(f"    FAILED: {json.dumps(r2, ensure_ascii=False)}", flush=True)
            return None
    return None

out_dir = r'C:\Users\Administrator\.openclaw\media\outbound\office_scenes'
import os
os.makedirs(out_dir, exist_ok=True)

for scene in scenes:
    out_path = os.path.join(out_dir, f"{scene['name']}.png")
    if os.path.exists(out_path) and os.path.getsize(out_path) > 50000:
        print(f"{scene['name']}: already done, skipping", flush=True)
        continue

    print(f"Generating {scene['name']}...", flush=True)
    url = submit_and_poll(scene)
    if url:
        img_resp = requests.get(url, timeout=60)
        with open(out_path, 'wb') as f:
            f.write(img_resp.content)
        print(f"  SAVED {scene['name']}: {len(img_resp.content)} bytes", flush=True)
    else:
        print(f"  FAILED: {scene['name']}", flush=True)

print("Done!")
