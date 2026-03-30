import json
with open(r'C:\Users\Administrator\.openclaw\openclaw.json', encoding='utf-8') as f:
    config = json.load(f)
print(list(config.keys()))
