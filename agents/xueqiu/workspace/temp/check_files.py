import os

base = r"C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\temp\pdf-smart-tool-extracted"
print(f"Exists: {os.path.exists(base)}")
if os.path.exists(base):
    for root, dirs, files in os.walk(base):
        for f in files:
            print(os.path.join(root, f))
