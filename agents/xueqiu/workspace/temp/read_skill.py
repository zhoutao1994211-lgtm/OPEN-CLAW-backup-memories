import subprocess
result = subprocess.run(
    ["openclaw", "skills", "install", "pdf-smart-tool-cn", "--source", 
     r"C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\temp\pdf-smart-tool-extracted\pdf-smart-tool-cn-1.1.0"],
    capture_output=True, text=True, shell=True
)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)
