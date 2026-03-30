import sys
sys.path.insert(0, r'C:\Users\Administrator\.agents\skills\jimeng-api-image-gen\scripts')

import requests, base64, json
from urllib.parse import urlparse
from volcengine_signer import VolcengineSigner

img_path = r'C:\Users\Administrator\.openclaw\media\inbound\22f47e02-415c-4da1-83bc-540959886f92.jpg'
with open(img_path, 'rb') as f:
    img_data = f.read()
b64 = base64.b64encode(img_data).decode()

AK = 'AKLTN2JmMTRiMmM5NTA1NDg3NTkxNjNhMzI0OWExYjkxOWY'
SK = 'TmpFeE1qY3paV00wWm1JNU5EWXdZamt6TnpReE5qQTFNRGsyWlRoak9UTQ=='

pu = urlparse('https://visual.volcengineapi.com')
headers = {'Content-Type': 'application/json', 'Host': pu.netloc}

body = json.dumps({
    'req_key': 'image_gen_smart_editor',
    'prompt': 'enhance face details, higher resolution, sharper facial features',
    'image_urls': [f'data:image/jpeg;base64,{b64}'],
    'scale': 0.6,
    'size': 4194304
}).encode('utf-8')

signed = VolcengineSigner.sign_request(
    'POST', pu.path or '/', headers, body, AK, SK, 'cv', 'cn-north-1',
    {'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}
)
resp = requests.post('https://visual.volcengineapi.com',
    params={'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'},
    data=body, headers=signed, timeout=30)

with open(r'C:\Users\Administrator\.openclaw\media\outbound\img2img_resp.txt', 'w', encoding='utf-8') as out:
    out.write(f'Status: {resp.status_code}\n')
    out.write(resp.text)
