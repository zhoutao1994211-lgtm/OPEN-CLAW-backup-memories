import os

inbound = r"C:\Users\Administrator\.openclaw\media\inbound"
if os.path.exists(inbound):
    files = os.listdir(inbound)
    print(f"Files in inbound ({len(files)}):")
    for f in files:
        fp = os.path.join(inbound, f)
        size = os.path.getsize(fp) if os.path.isfile(fp) else "DIR"
        print(f"  {f}: {size}")
else:
    print("Inbound dir not found")
