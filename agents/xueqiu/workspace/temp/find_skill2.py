import os
import subprocess
result = subprocess.run(["openclaw", "skills", "list"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
