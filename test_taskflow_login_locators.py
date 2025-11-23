# test_taskflow_login_locators.py

import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

# For now we use a public demo app so the script is 100% real & runnable.
# When you have your own TaskFlow app, replace this with your URL.
TASKFLOW_URL = "https://www.saucedemo.com/"


@pytest.fixture(scope="module")
def browser():
    """
    Opens a Chrome browser for this test module and closes it at the end.
    """
    print("\n[SETUP] Starting Chrome WebDriver...")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    print("[TEARDOWN] Closing Chrome WebDriver...")
    driver.quit()


def test_taskflow_style_login_with_multiple_locators(browser):
    """
    Demo test that:
    - opens the login page
    - locates elements using ID, NAME, CLASS, CSS, and XPATH
    - performs a real login
    - verifies we land on the products/dashboard page
    """

    print(f"[STEP] Navigating to URL: {TASKFLOW_URL}")
    browser.get(TASKFLOW_URL)

    # ---------- LOCATE USERNAME FIELD ----------
    # 1) By ID  (preferred)
    username_by_id = browser.find_element(By.ID, "user-name")

    # 2) By CSS selector (id selector)
    username_by_css = browser.find_element(By.CSS_SELECTOR, "input#user-name")

    # 3) By XPath (attribute)
    username_by_xpath = browser.find_element(By.XPATH, "//input[@id='user-name']")

    # Sanity check: all three should be the same element (same id attribute)
    assert username_by_id.get_attribute("id") == "user-name"
    assert username_by_css.get_attribute("id") == "user-name"
    assert username_by_xpath.get_attribute("id") == "user-name"

    # ---------- LOCATE PASSWORD FIELD ----------
    # 1) By NAME (this demo uses 'password' as the name)
    password_by_name = browser.find_element(By.NAME, "password")

    # 2) By CSS selector (attribute selector)
    password_by_css = browser.find_element(By.CSS_SELECTOR, "input[name='password']")

    # 3) By XPath (using both type and name)
    password_by_xpath = browser.find_element(
        By.XPATH, "//input[@type='password' and @name='password']"
    )

    assert password_by_name.get_attribute("type") == "password"
    assert password_by_css.get_attribute("name") == "password"
    assert password_by_xpath.get_attribute("name") == "password"

    # ---------- LOCATE LOGIN BUTTON ----------
    # 1) By ID
    login_btn_by_id = browser.find_element(By.ID, "login-button")

    # 2) By CLASS NAME (one of its classes)
    #    Note: this may not be unique, but here it's fine because only one button
    #    uses this combination in the login area.
    login_btn_by_class = browser.find_element(By.CLASS_NAME, "submit-button")

    # 3) By CSS selector (multiple classes)
    login_btn_by_css = browser.find_element(
        By.CSS_SELECTOR, "input.submit-button.btn_action"
    )

    # 4) By XPath (using attribute + type)
    login_btn_by_xpath = browser.find_element(
        By.XPATH, "//input[@id='login-button' and @type='submit']"
    )

    assert login_btn_by_id.get_attribute("id") == "login-button"
    assert login_btn_by_class.get_attribute("id") == "login-button"
    assert login_btn_by_css.get_attribute("id") == "login-button"
    assert login_btn_by_xpath.get_attribute("id") == "login-button"

    # ---------- PERFORM A REAL LOGIN ----------
    print("[STEP] Typing valid credentials and clicking Login...")
    username_by_id.clear()
    username_by_id.send_keys("standard_user")

    password_by_name.clear()
    password_by_name.send_keys("secret_sauce")

    login_btn_by_id.click()

    # Tiny wait just so you can see it visually
    time.sleep(2)

    # ---------- VERIFY WE ARE ON THE DASHBOARD ----------
    # For this demo app, successful login goes to /inventory.html
    current_url = browser.current_url
    print(f"[INFO] Current URL after login: {current_url}")
    assert "inventory" in current_url, "Expected to be on the inventory/dashboard page"

    # Example of locating an element on the dashboard using CSS and XPath:
    # Find the page title "Products"
    title_css = browser.find_element(By.CSS_SELECTOR, ".title")
    title_xpath = browser.find_element(By.XPATH, "//span[@class='title']")

    assert title_css.text == "Products"
    assert title_xpath.text == "Products"

    print("[RESULT] Login and locator demo passed successfully.")
