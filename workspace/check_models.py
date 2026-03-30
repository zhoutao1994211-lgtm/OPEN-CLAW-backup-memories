import json, os
path = os.path.expanduser(r'~/.openclaw/openclaw.json')
with open(path, 'r', encoding='utf-8') as f:
    cfg = json.load(f)
agents_cfg = cfg.get('agents', {})
print('agents.defaults keys:', list(agents_cfg.get('defaults', {}).keys()))
print('agents.defaults.model:', agents_cfg.get('defaults', {}).get('model'))
print('agents.defaults.models:', agents_cfg.get('defaults', {}).get('models'))
print()
# Also check bindings
bindings = cfg.get('bindings', [])
print('Bindings count:', len(bindings))
