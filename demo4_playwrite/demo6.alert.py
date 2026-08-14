from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://www.nasscom.in/nasscom-membership")

    # click on caculate fees

    time.sleep(5)
    browser.close()