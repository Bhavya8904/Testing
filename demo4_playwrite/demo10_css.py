from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://www.salesforce.com/in/sales/free-trial/ee/")

    page.locator("css=input[name='firstName']").fill("John")
    page.locator("css=input[name='lastName']").fill("wick")
    page.locator("css=input[name='jobTitle']").fill("Employee")
    page.locator("css=select[order='4']").select_option("1-5 employees")
    page.locator("css=input[aria-label='Phone Number']").fill("6767895431")
    page.locator("css=div[class='checkbox--faux']").click()



    

    time.sleep(5)
    browser.close()