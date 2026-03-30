import fitz, os

pdf_path = None
inbound = r'C:\Users\Administrator\.openclaw\media\inbound'
for f in os.listdir(inbound):
    if 'cb69c775' in f and f.endswith('.pdf'):
        pdf_path = os.path.join(inbound, f)
        break

if not pdf_path:
    print('PDF not found')
    exit()

doc = fitz.open(pdf_path)
print(f'Total pages: {doc.page_count}')

# Render first 6 pages as images for analysis
out_dir = r'C:\Users\Administrator\.openclaw\media\outbound\pdf_pages'
os.makedirs(out_dir, exist_ok=True)

for i in range(min(6, doc.page_count)):
    page = doc[i]
    # Get page dimensions
    rect = page.rect
    print(f'Page {i}: {rect.width:.0f} x {rect.height:.0f} pts')
    
    # Render at 2x for good quality
    mat = fitz.Matrix(2, 2)
    pix = page.get_pixmap(matrix=mat)
    img_path = os.path.join(out_dir, f'page_{i+1}.png')
    pix.save(img_path)
    print(f'  Saved: {img_path}')

doc.close()
print('Done')
