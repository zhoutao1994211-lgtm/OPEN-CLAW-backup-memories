import sys, json, time, requests
from urllib.parse import urlparse
sys.path.insert(0, r'C:\Users\Administrator\.agents\skills\jimeng-api-image-gen\scripts')
from volcengine_signer import VolcengineSigner

AK = 'AKLTN2JmMTRiMmM5NTA1NDg3NTkxNjNhMzI0OWExYjkxOWY'
SK = 'TmpFeE1qY3paV00wWm1JNU5EWXdZamt6TnpReE5qQTFNRGsyWlRoak9UTQ=='

prompt = (
    "Professional portrait photo of an East Asian woman wearing a white blazer over white V-neck blouse, "
    "black shoulder-length wavy hair with gold-rimmed round glasses, standing against a solid lime green background, "
    "sharp detailed face, perfectly clear skin texture, crisp eyebrows, clear bright eyes behind glasses, "
    "sharp nose definition, natural makeup with coral lipstick, every facial feature in perfect focus and clarity, "
    "ultra detailed photography, photorealistic, 4K resolution"
)

pu = urlparse('https://visual.volcengineapi.com')
headers = {'Content-Type': 'application/json', 'Host': pu.netloc}
body = {
    'req_key': 'jimeng_t2i_v40',
    'prompt': prompt,
    'scale': 0.5,
    'size': 4194304,
    'force_single': True,
}
body_bytes = json.dumps(body).encode('utf-8')
signed = VolcengineSigner.sign_request(
    'POST', pu.path or '/', headers, body_bytes, AK, SK, 'cv', 'cn-north-1',
    {'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}
)
resp = requests.post('https://visual.volcengineapi.com', params={'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}, data=body_bytes, headers=signed, timeout=120)
result = resp.json()
task_id = result.get('data', {}).get('task_id')
print('Task ID:', task_id)

for i in range(60):
    time.sleep(4)
    body2 = {
        'req_key': 'jimeng_t2i_v40',
        'task_id': task_id,
        'req_json': json.dumps({'return_url': True}),
    }
    body2_bytes = json.dumps(body2).encode('utf-8')
    signed2 = VolcengineSigner.sign_request(
        'POST', pu.path or '/', headers, body2_bytes, AK, SK, 'cv', 'cn-north-1',
        {'Action': 'CVSync2AsyncGetResult', 'Version': '2022-08-31'}
    )
    resp2 = requests.post('https://visual.volcengineapi.com', params={'Action': 'CVSync2AsyncGetResult', 'Version': '2022-08-31'}, data=body2_bytes, headers=signed2, timeout=120)
    r2 = resp2.json()
    status = r2.get('data', {}).get('status', '')
    print(f'Poll {i+1}:', status)
    if status == 'done':
        urls = r2.get('data', {}).get('image_urls', [])
        if urls:
            img_resp = requests.get(urls[0], timeout=60)
            with open(r'C:\Users\Administrator\.openclaw\media\outbound\portrait_fixed.png', 'wb') as f:
                f.write(img_resp.content)
            print('SAVED:', len(img_resp.content), 'bytes')
        break
    elif status == 'failed':
        print('FAILED:', json.dumps(r2, ensure_ascii=False))
        break
