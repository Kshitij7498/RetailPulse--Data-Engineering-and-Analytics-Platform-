"""Optional Playwright browser automation example against the practice site."""
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://books.toscrape.com/", wait_until="domcontentloaded", timeout=30000)
        titles = page.locator("article.product_pod h3 a").evaluate_all(
            "(els) => els.map(e => e.getAttribute('title'))"
        )
        print("Sample titles:", titles[:5])
        browser.close()

if __name__ == "__main__":
    main()
