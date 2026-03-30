import json, os
path = os.path.expanduser(r'~/.openclaw/openclaw.json')
with open(path, 'r', encoding='utf-8') as f:
    cfg = json.load(f)
agents = cfg.get('agents', {}).get('list', [])
for a in agents:
    print(a.get('id'), ': model=', a.get('model'), ', defaults.model=', a.get('defaults', {}).get('model'))
