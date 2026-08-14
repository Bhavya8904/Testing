from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    contex=browser.new_context()
    page=contex.new_page()

    page.goto("https://orangehrm.com/book-a-free-demo")

    page.locator("xpath=//button[text()='Allow all']").click()

    page.locator("xpath=//input[@id='Form_getForm_FullName']").fill("user1")
    page.locator("xpath=//input[@id='Form_getForm_Email']").fill("user123@gmail.com")
    page.locator("xpath=//input[@id='Form_getForm_Contact']").fill("456789")
    page.locator("xpath=//select[@id='Form_getForm_Country']").select_option(label="India")
    page.locator("xpath=//input[@id='Form_getForm_CompanyName']").fill("Delloite")

    page.locator("xpath=//input[@name='JobTitle']").fill("Associate")
    page.locator("xpath=//select[@id='Form_getForm_NoOfEmployees']").select_option(value=">1,000")

    page.locator("xpath=//input[@name='action_submitForm']").click()



    









    



