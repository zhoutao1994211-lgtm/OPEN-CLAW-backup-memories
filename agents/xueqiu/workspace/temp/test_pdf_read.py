import sys
import subprocess

# Check available PDF libraries
libs = ['fitz', 'pypdf', 'PyPDF2', 'pdfminer']
for lib in libs:
    try:
        __import__(lib)
        print(f'{lib}: ✅')
    except ImportError:
        print(f'{lib}: ❌')

# Try to read the PDF
try:
    import fitz  # PyMuPDF
    doc = fitz.open(r"C:\Users\Administrator\.openclaw\media\inbound\OpenClaw橙皮书-从入门到精通-v1.4.0---36550878-a63e-4371-bc1f-f3a34171353c.pdf")
    print(f"\nPDF pages: {len(doc)}")
    # Read first page text
    page = doc[0]
    text = page.get_text()
    print(f"First 500 chars:\n{text[:500]}")
    doc.close()
except Exception as e:
    print(f"Error: {e}")
