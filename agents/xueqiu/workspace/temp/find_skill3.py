import os
for root, dirs, files in os.walk(r"C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\temp\pdf-smart-tool-extracted"):
    for f in files:
        print(os.path.join(root, f))
