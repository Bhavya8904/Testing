from playwright.sync_api import sync_playwright
import time



with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context(viewport={"width": 1536, "height": 816})
    page = context.new_page()

    page.goto("https://www.ilovepdf.com/pdf_to_word")

    # option 1 -checking with Xpath //input[@type='file']- common xpath to upload and use set input
    page.locator("xpath=//input[@type='file']").set_input_files(r"C:\Playwright\Training_Playwright.pdf")

    time.sleep(15)
    browser.close()