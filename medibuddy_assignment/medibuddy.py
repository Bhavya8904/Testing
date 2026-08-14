from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    contex=browser.new_context()
    page=contex.new_page()

    page.goto("https://www.medibuddy.in/")

    page.locator("xpath=//a[text()='Login']").click()
    page.locator("xpath=//div[text()='I have a Corporate Account']").click()
    page.locator("xpath=//input[@id='corpphone']").fill("1234589764")
    page.locator("xpath=//button[@type='submit']").click()


    time.sleep(5)