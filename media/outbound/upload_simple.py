import urllib.request, urllib.parse, ssl
import json

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

img_path = r'C:\Users\Administrator\.openclaw\media\inbound\22f47e02-415c-4da1-83bc-540959886f92.jpg'
with open(img_path, 'rb') as f:
    img_data = f.read()

b64_data = urllib.parse.quote(img_data)

hosts = [
    ('litterbox.catbox.moe', '/resources/intern.php'),
]

for host, path in hosts:
    try:
        import http.client
        conn = http.client.HTTPSConnection(host, timeout=20, context=ctx)
        boundary = '----WebKitFormBoundary'
        body = f'--{boundary}\r\nContent-Disposition: form-data; name="reqtype"\r\n\r\nfileupload\r\n--{boundary}\r\nContent-Disposition: form-data; name="time\"\r\n\r\n72h\r\n--{boundary}\r\nContent-Disposition: form-data; name="fileToUpload\"; filename=\"portrait.jpg\"\r\nContent-Type: image/jpeg\r\n\r\n'.encode() + img_data + f'\r\n--{boundary}--'.encode()
        
        headers = {'Content-Type': f'multipart/form-data; boundary={boundary}'}
        conn.request('POST', path, body=body, headers=headers)
        resp = conn.getresponse()
        result = resp.read().decode('utf-8', errors='replace')
        print(f'{host}: {resp.status} {result[:200]}')
        conn.close()
    except Exception as e:
        print(f'{host}: err {str(e)[:100]}')
