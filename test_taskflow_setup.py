import pytest
from selenium import webdriver
import time

TASKFLOW_URL = "https://www.google.com"

@pytest.fixture(scope="module")
def browser():
    print("\nSetting up Chrome WebDriver...")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    yield driver
    print("Closing Chrome WebDriver...")
    driver.quit()

def test_browser_launch_and_navigate_taskflow(browser):
    print(f"Navigating to URL: {TASKFLOW_URL}")
    browser.get(TASKFLOW_URL)
    time.sleep(3)

    # Correct, simple assertion
    assert "google" in browser.title.lower(), \
        f"Page title did not contain Google. Actual: {browser.title}"

    print("Successfully launched browser and navigated.")
