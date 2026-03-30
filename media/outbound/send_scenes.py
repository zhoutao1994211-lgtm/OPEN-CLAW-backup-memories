import requests, json, os

token_resp = requests.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', 
    json={'app_id': 'cli_a935c31997785ccb', 'app_secret': 'eNZ0Say2Z90hNpBWtGEfoHcbU8mHwCPa'}, timeout=10)
token = token_resp.json().get('tenant_access_token')
print('Token OK')

scene_files = [
    ('office_lounge', r'C:\Users\Administrator\.openclaw\media\outbound\office_scenes\office_lounge.png'),
    ('corridor', r'C:\Users\Administrator\.openclaw\media\outbound\office_scenes\corridor.png'),
    ('meeting_room', r'C:\Users\Administrator\.openclaw\media\outbound\office_scenes\meeting_room.png'),
    ('pantry', r'C:\Users\Administrator\.openclaw\media\outbound\office_scenes\pantry.png'),
]

user_id = 'ou_89dbd6700a49a1a703282517c2d595ef'

for name, filepath in scene_files:
    with open(filepath, 'rb') as f:
        img_data = f.read()
    r = requests.post(
        'https://open.feishu.cn/open-apis/im/v1/images',
        headers={'Authorization': f'Bearer {token}'},
        data={'image_type': 'message'},
        files={'image': (f'{name}.png', img_data, 'image/png')},
        timeout=30
    )
    result = r.json()
    image_key = result.get('data', {}).get('image_key')
    print(f'{name}: image_key={image_key}')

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
    print(f'{name}: sent, msg_id={msg_id}')
