from playwright.sync_api import sync_playwright

url = 'https://www.youtube.com/watch?v=L5PlrRKUUqk'

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(url, wait_until='networkidle', timeout=60000)
    page.wait_for_timeout(3000)

    title = page.title()

    description = page.evaluate('''() => {
        const selector = '#description-inline-expander';
        const el = document.querySelector(selector);
        return el ? el.innerText : '';
    }''')

    print(f"Title: {title}")
    print(f"Description: {description[:3000]}")

    browser.close()
