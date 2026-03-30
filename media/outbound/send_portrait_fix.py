import requests, json

token_resp = requests.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', 
    json={'app_id': 'cli_a935c31997785ccb', 'app_secret': 'eNZ0Say2Z90hNpBWtGEfoHcbU8mHwCPa'}, timeout=10)
token = token_resp.json().get('tenant_access_token')

img_path = r'C:\Users\Administrator\.openclaw\media\outbound\portrait_fixed.png'
with open(img_path, 'rb') as f:
    img_data = f.read()

r = requests.post(
    'https://open.feishu.cn/open-apis/im/v1/images',
    headers={'Authorization': f'Bearer {token}'},
    data={'image_type': 'message'},
    files={'image': ('portrait_fixed.png', img_data, 'image/png')},
    timeout=30
)
result = r.json()
image_key = result.get('data', {}).get('image_key')
print('Image key:', image_key)

user_id = 'ou_89dbd6700a49a1a703282517c2d595ef'
r2 = requests.post(
    'https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id',
    headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'},
    json={
        'receive_id': user_id,
        'msg_type': 'image',
        'content': json.dumps({'image_key': image_key})
    },
    timeout=15
)
resp = r2.json()
msg_id = resp.get('data', {}).get('message_id', 'FAILED')
print('Sent, msg_id:', msg_id)
