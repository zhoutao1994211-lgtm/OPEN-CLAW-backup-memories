import zipfile
import os

src = r"C:\Users\Administrator\.openclaw\media\inbound\pdf-smart-tool-cn-1.1.0---0656d7eb-9178-487f-8d6a-cf29f3568891.zip"
dst = r"C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\temp\pdf-smart-tool-extracted"

os.makedirs(dst, exist_ok=True)

with zipfile.ZipFile(src, 'r') as z:
    z.extractall(dst)

# Find inner zip and extract again
for root, dirs, files in os.walk(dst):
    for f in files:
        if f.endswith('.zip'):
            inner_path = os.path.join(root, f)
            print(f"Found inner zip: {inner_path}")
            with zipfile.ZipFile(inner_path, 'r') as z:
                z.extractall(dst)
            print("Inner zip extracted")

# List final contents
for root, dirs, files in os.walk(dst):
    level = root.replace(dst, '').count(os.sep)
    indent = ' ' * 2 * level
    print(f'{indent}{os.path.basename(root)}/')
    subindent = ' ' * 2 * (level + 1)
    for file in files:
        print(f'{subindent}{file}')
