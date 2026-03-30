import trafilatura

url = 'https://www.youtube.com/watch?v=L5PlrRKUUqk'
downloaded = trafilatura.fetch_url(url)
result = trafilatura.extract(downloaded)
print(result[:3000] if result else "No content extracted")
