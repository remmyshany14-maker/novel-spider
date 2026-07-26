from playwright.sync_api import sync_playwright


url = "https://www.biquge.tw/book/9665401/"


with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=True
    )

    page = browser.new_page()

    page.goto(
        url,
        wait_until="networkidle"
    )

    print("网页标题：")
    print(page.title())

    print("网页内容前500字：")
    print(page.content()[:500])

    browser.close()
