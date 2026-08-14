from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    contex=browser.new_context()
    page=contex.new_page()

    page.goto("https://demo.openemr.io/b/openemr/interface/login/login.php?site=default")
    page.locator("//input[@name='authUser']").fill("user1")
    page.locator("//input[@name='clearPass']").fill("gggg")
    page.locator("//select[@name='languageChoice']").select_option("india")
    
