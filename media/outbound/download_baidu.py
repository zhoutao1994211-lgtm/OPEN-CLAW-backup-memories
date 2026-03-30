import requests, re, json

share_url = "https://pan.baidu.com/s/1s-cofggSs-OoGG0K3otOiQ"
resp = requests.get(share_url, timeout=30, allow_redirects=True)
print("Status:", resp.status_code)
print("Final URL:", resp.url)
print("Cookies:", list(resp.cookies.keys()))

# Try to find the pan域的 PCS download link in the page
text = resp.text
# Look for download link patterns
links = re.findall(r'"link"\s*:\s*"([^"]+)"', text)
print("Link patterns found:", links[:5])

# Try to find d.pcs.baidu.com links
pcs_links = re.findall(r'https?://d\.pcs\.baidu\.com[^"\\s]+', text)
print("PCS links:", pcs_links[:5])

# Try shortURL
short = re.findall(r'"shorturl"\s*:\s*"([^"]+)"', text)
print("ShortURL:", short[:3])

# Save a snippet of the page for inspection
with open(r"C:\Users\Administrator\.openclaw\media\outbound\baidu_page.txt", "w", encoding="utf-8") as f:
    f.write(text[:5000])
print("Page saved to baidu_page.txt")
