import os
skill_dirs = [
    r"C:\Users\Administrator\AppData\Roaming\npm\node_modules\openclaw\dist\extensions\feishu\skills",
    r"C:\Users\Administrator\.agents\skills",
    r"C:\Users\Administrator\.openclaw\skills",
]
for d in skill_dirs:
    if os.path.exists(d):
        print(f"\n{d}:")
        for item in os.listdir(d):
            print(f"  {item}")
    else:
        print(f"\n{d}: NOT FOUND")
