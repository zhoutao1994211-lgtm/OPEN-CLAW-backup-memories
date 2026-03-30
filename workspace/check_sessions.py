import os, json

base = r'C:\Users\Administrator\.openclaw\agents'
for name in os.listdir(base):
    sessions_dir = os.path.join(base, name, 'sessions')
    if os.path.isdir(sessions_dir):
        files = [f for f in os.listdir(sessions_dir) if f.endswith('.jsonl')]
        if files:
            latest = max(files, key=lambda f: os.path.getmtime(os.path.join(sessions_dir, f)))
            full = os.path.join(sessions_dir, latest)
            size = os.path.getsize(full)
            mtime = os.path.getmtime(full)
            import datetime
            dt = datetime.datetime.fromtimestamp(mtime).strftime('%m-%d %H:%M:%S')
            print(f'{name}: {dt} {size:>10} bytes {latest[:8]}...')
        else:
            print(f'{name}: no sessions')
