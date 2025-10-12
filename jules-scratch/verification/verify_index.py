from playwright.sync_api import sync_playwright, Page, expect
import os

def verify_changes(page: Page):
    """
    This test verifies that the changes to index.html are correct.
    """
    # 1. Arrange: Go to the index.html page.
    file_path = os.path.abspath("index.html")
    page.goto(f"file://{file_path}")

    # 2. Assert: Check for the new heading.
    heading = page.get_by_role("heading", name="Welcome to my portfolio")
    expect(heading).to_be_visible()

    # 3. Assert: Check for the verification number.
    verification_text = page.get_by_text("Verification Number: 84421009")
    expect(verification_text).to_be_visible()

    # 4. Screenshot: Capture the final result for visual verification.
    page.screenshot(path="jules-scratch/verification/verification.png")

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        verify_changes(page)
        browser.close()

if __name__ == "__main__":
    run()