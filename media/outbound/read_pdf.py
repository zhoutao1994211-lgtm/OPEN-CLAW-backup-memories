import fitz, os

inbound = r'C:\Users\Administrator\.openclaw\media\inbound'
out = r'C:\Users\Administrator\.openclaw\media\outbound\pdf_list.txt'
open(out, 'w').close()

pdfs = [f for f in os.listdir(inbound) if f.endswith('.pdf')]
for p in pdfs:
    full = os.path.join(inbound, p)
    size = os.path.getsize(full)
    with open(out, 'a', encoding='utf-8') as f:
        f.write(f'Size: {size/1024/1024:.1f}MB - {p}\n')
    if size > 1_000_000:  # > 1MB, likely the real PDF
        try:
            doc = fitz.open(full)
            with open(out, 'a', encoding='utf-8') as f:
                f.write(f'  Pages: {doc.page_count}\n')
            for i in range(min(3, doc.page_count)):
                page = doc[i]
                text = page.get_text()
                with open(out, 'a', encoding='utf-8') as f:
                    f.write(f'  Page {i} text: {text[:300] if text else "(no text)"}\n')
            # Render first page as image
            page = doc[0]
            mat = fitz.Matrix(2, 2)  # 2x zoom
            pix = page.get_pixmap(matrix=mat)
            img_path = r'C:\Users\Administrator\.openclaw\media\outbound\pdf_page1.png'
            pix.save(img_path)
            with open(out, 'a', encoding='utf-8') as f:
                f.write(f'  Saved preview: {img_path}\n')
            doc.close()
        except Exception as e:
            with open(out, 'a', encoding='utf-8') as f:
                f.write(f'  Error: {e}\n')
