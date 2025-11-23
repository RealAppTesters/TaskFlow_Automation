import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

def test_google_search(browser):
    browser.get("https://www.google.com")

    search_box = browser.find_element(By.NAME, "q")
    search_box.send_keys("RealAppTesters")
    search_box.submit()

    time.sleep(2)

    assert "RealAppTesters" in browser.title
