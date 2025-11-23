# test_saucedemo_login.py

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def browser():
    """
    Opens Chrome before each test and closes it afterwards.
    Uses Selenium Manager to find the correct ChromeDriver.
    """
    driver = webdriver.Chrome()  # no Service(), Selenium 4 will manage the driver
    driver.maximize_window()
    driver.implicitly_wait(5)  # small global implicit wait
    yield driver
    driver.quit()


def test_login_success_standard_user(browser):
    """
    Happy path:
    - Go to saucedemo
    - Login with standard_user / secret_sauce
    - Verify we land on the Products page
    """
    browser.get("https://www.saucedemo.com/")

    wait = WebDriverWait(browser, 10)

    # --- Locators: using ID ---
    username = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )
    password = browser.find_element(By.ID, "password")
    login_button = browser.find_element(By.ID, "login-button")

    username.send_keys("standard_user")
    password.send_keys("secret_sauce")
    login_button.click()

    # --- Verify successful login ---
    # CSS locator: span.title
    products_title = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "span.title"))
    )
    assert products_title.text == "Products"

    # URL check
    assert "inventory.html" in browser.current_url


def test_login_locked_out_user_shows_error(browser):
    """
    Negative test:
    - Login with locked_out_user / secret_sauce
    - Verify we see the Epic sadface error message
    """
    browser.get("https://www.saucedemo.com/")

    wait = WebDriverWait(browser, 10)

    # --- Locators: using CSS + data-test attributes ---
    username = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[data-test='username']")
        )
    )
    password = browser.find_element(
        By.CSS_SELECTOR, "input[data-test='password']"
    )

    # XPath locator for login button (just to show variety)
    login_button = browser.find_element(
        By.XPATH, "//input[@data-test='login-button']"
    )

    username.send_keys("locked_out_user")
    password.send_keys("secret_sauce")
    login_button.click()

    # Error message has data-test="error"
    error_box = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )

    # Basic assertion on message
    assert "Epic sadface" in error_box.text
    # We should still be on the login page
    assert "saucedemo.com" in browser.current_url
