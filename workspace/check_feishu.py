import json, os
path = os.path.expanduser(r'~/.openclaw/openclaw.json')
with open(path, 'r', encoding='utf-8') as f:
    cfg = json.load(f)
accounts = cfg.get('channels', {}).get('feishu', {}).get('accounts', {})
for k, v in accounts.items():
    enabled = v.get('enabled', True)
    app_id = v.get('appId', 'N/A')
    print(k, ': enabled=', enabled, ', appId=', app_id)
