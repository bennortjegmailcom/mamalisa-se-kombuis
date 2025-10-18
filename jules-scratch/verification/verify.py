from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(f'file:///app/index.html')
    page.screenshot(path='jules-scratch/verification/verification.png')
    browser.close()