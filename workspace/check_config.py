import json

with open(r'C:\Users\Administrator\.openclaw\openclaw.json', 'r', encoding='utf-8') as f:
    content = f.read()

cfg = json.loads(content)

feishu = cfg.get('channels', {}).get('feishu', {})
print('feishu groupPolicy:', feishu.get('groupPolicy'))
print('groupAllowFrom:', feishu.get('groupAllowFrom'))
print('groups:', feishu.get('groups'))
print()
print('agents with groupChat:')
for a in cfg['agents']['list']:
    if 'groupChat' in a:
        print('  ' + a['id'] + ': ' + json.dumps(a['groupChat'], ensure_ascii=False))
