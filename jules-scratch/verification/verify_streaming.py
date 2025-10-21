from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("http://localhost:3000")

    # Click the "Start Streaming" button
    start_streaming_button = page.get_by_role("button", name="Start Streaming")
    start_streaming_button.click()

    # Wait for the data to appear
    page.wait_for_selector("pre:has-text('smart_brain')")

    # Take a screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
