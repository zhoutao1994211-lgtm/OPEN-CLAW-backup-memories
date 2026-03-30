import requests, json
from urllib.parse import urlparse
import sys
sys.path.insert(0, r'C:\Users\Administrator\.agents\skills\jimeng-api-image-gen\scripts')
from volcengine_signer import VolcengineSigner

img_key = 'img_v3_02103_71f1cd3f-72be-4aec-a49c-962b58dfa5bg'

pu = urlparse('https://visual.volcengineapi.com')
body = {
    'req_key': 'image_gen_smart_editor',
    'prompt': 'professional portrait photo, sharp detailed face, high resolution, clean green background, studio lighting',
    'image_urls': [f'https://open.feishu.cn/open-apis/im/v1/images/{img_key}'],
    'scale': 0.5,
    'size': 4194304
}
body_bytes = json.dumps(body).encode('utf-8')
signed = VolcengineSigner.sign_request(
    'POST', pu.path or '/',
    {'Content-Type': 'application/json', 'Host': pu.netloc},
    body_bytes,
    'AKLTN2JmMTRiMmM5NTA1NDg3NTkxNjNhMzI0OWE5YjkxOWY',
    'TmpFeE1qY3paV00wWm1JNU5EWXdZamt6TnpReE5qQTFNRGsyWlRoak9UTQ==',
    'cv', 'cn-north-1',
    {'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'}
)
resp = requests.post('https://visual.volcengineapi.com',
    params={'Action': 'CVSync2AsyncSubmitTask', 'Version': '2022-08-31'},
    data=body_bytes, headers=signed, timeout=30)
result = resp.json()
with open(r'C:\Users\Administrator\.openclaw\media\outbound\submit_resp.txt', 'w', encoding='utf-8') as out:
    out.write(json.dumps(result, ensure_ascii=False))
print('Done')
