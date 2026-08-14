from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=False)
    contex=browser.new_context()
    page=contex.new_page()

    page.goto("https://app.thetestingacademy.com/playwright/frames/")

    page.locator("//input[@name='vehicleName']").fill(TATA)