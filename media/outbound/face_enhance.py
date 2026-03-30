import sys, json, time, requests, base64
from urllib.parse import urlparse
sys.path.insert(0, r'C:\Users\Administrator\.agents\skills\jimeng-api-image-gen\scripts')
from volcengine_signer import VolcengineSigner

AK = 'AKLTN2JmMTRiMmM5NTA1NDg3NTkxNjNhMzI0OWExYjkxOWY'
SK = 'TmpFeE1qY3paV00wWm1JNU5EWXdZamt6TnpReE5qQTFNRGsyWlRoak9UTQ=='

img_path = r'C:\Users\Administrator\.openclaw\media\inbound\22f47e02-415c-4da1-83bc-540959886f92.jpg'
with open(img_path, 'rb') as f:
    img_b64 = base64.b64encode(f.read()).decode()

pu = urlparse('https://visual.volcengineapi.com')
headers = {'Content-Type': 'application/json', 'Host': pu.netloc}

prompt = (
    'Professional portrait headshot, same person with identical facial features and五官, '
    'enhance face details: sharpen facial features, clear skin texture, crisp eyebrows, '
    'clear eyes through glasses, sharp nose definition, clear lip line, preserve original '
    'facial structure and face shape exactly the same, preserve original hair style and '
    'clothing, preserve background solid green color, high detail professional photography, '
    'ultra sharp face, 4K'
)

body = {
    'req_key': 'jimeng_t2i_v40',
    'prompt': prompt,
    'scale': 0.6,
    'size': 4194304,
    'force_single': True,
    'image_urls': [f'data:image/jpeg;base64,{img_b64}'],
}
body_bytes = json.dumps(body).encode('utf-8')
signed = VolcengineSigner.sign_request(
    'POST', pu.path or '/', headers, body_bytes, AK, SK, 'cv', 'cn-north-1',
    {'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}
)
resp = requests.post('https://visual.volcengineapi.com', params={'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}, data=body_bytes, headers=signed, timeout=120)
result = resp.json()
task_id_data = result.get('data')
print(f'Full result: {json.dumps(result, ensure_ascii=False)}')
task_id = task_id_data.get('task_id') if task_id_data else None

if not task_id:
    print('Failed:', json.dumps(result, ensure_ascii=False))
    sys.exit(1)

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
    resp2 = requests.post('https://visual.volcengineapi.com', params={'Action': 'CVSync2AsyncGetResult', 'Version': '2022-08-31'}, data=body2_bytes, headers=signed2, timeout=60)
    r2 = resp2.json()
    status = r2.get('data', {}).get('status', '')
    print(f'Poll {i+1}: {status}')
    if status == 'done':
        urls = r2.get('data', {}).get('image_urls', [])
        if urls:
            img_resp = requests.get(urls[0], timeout=60)
            out_path = r'C:\Users\Administrator\.openclaw\media\outbound\portrait_face_enhanced.png'
            with open(out_path, 'wb') as f:
                f.write(img_resp.content)
            print(f'SAVED: {len(img_resp.content)} bytes')
        break
    elif status == 'failed':
        print('FAILED:', json.dumps(r2, ensure_ascii=False))
        break
