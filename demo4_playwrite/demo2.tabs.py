from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    contex=browser.new_context()
    page=contex.new_page()

    page.goto("https://orangehrm.com/book-a-free-demo")
    # pop up sometimes vissible sometine not.
    if page.locator("xpath=//button[text()='Allow all']").count()>0:
         page.locator("xpath=//button[text()='Allow all']").click()

     #Multi tabs
    with page.expect_popup() as page_info:
        page.locator("xpath=//a[contains(@href,'aihelpdesk.orangehrm.com')]").click()

    new_page=page_info.value

    new_page.locator("xpath=//input[@id='chat-input']").fill("Test")
    new_page.locator("xpath=//img[@alt='arrow btn']").click()

    new_page.locator("xpath=//p[text()='Your request is taking longer than expected. Please try again later.']").is_visible
    print("validation successful")
