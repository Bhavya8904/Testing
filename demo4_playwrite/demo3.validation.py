from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    contex=browser.new_context()
    page=contex.new_page()

    page.goto("https://www.citigroup.com/global/about-us/global-presence/india")
    
    if page.locator("xpath=//button[@aria-label='Close']").count()>0:
         page.locator("xpath=//button[@aria-label='Close']").click()

    page.locator("//div[text()='Banking with Citi']").click()

    with page.expect_popup() as page_info:
         page.locator("")
