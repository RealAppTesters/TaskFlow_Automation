# test_saucedemo_login_ddt.py

import csv
import os
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"
CSV_FILE = os.path.join(os.path.dirname(__file__), "saucedemo_login_data.csv")


def load_login_data(csv_path):
    """
    Read CSV and return list of (username, password, expected_result, expected_message)
    """
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(
                (
                    row["username"],
                    row["password"],
                    row["expected_result"],
                    row["expected_message"],
                )
            )
    return rows


# Load data once when the module is imported
LOGIN_DATA = load_login_data(CSV_FILE)


@pytest.fixture
def browser():
    """
    Simple browser fixture: open Chrome before each test, close after.
    Uses Selenium Manager to find chromedriver.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.mark.parametrize(
    "username,password,expected_result,expected_message",
    LOGIN_DATA
)
def test_saucedemo_login_ddt(browser, username, password, expected_result, expected_message):
    driver = browser
    driver.get(BASE_URL)

    # Locate fields
    user_input = driver.find_element(By.ID, "user-name")
    pass_input = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-button")

    # Clear + type (empty strings are fine)
    user_input.clear()
    user_input.send_keys(username)

    pass_input.clear()
    pass_input.send_keys(password)

    login_button.click()

    wait = WebDriverWait(driver, 10)

    if expected_result == "success":
        # For success, we expect to be on the inventory page
        # URL should contain 'inventory' and page should have inventory container
        wait.until(
            EC.presence_of_element_located((By.ID, "inventory_container"))
        )

        current_url = driver.current_url
        assert "inventory" in current_url, (
            f"Expected to be on inventory page, but URL is {current_url}"
        )

    else:
        # For errors, we expect an error container with data-test="error"
        error_elem = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
        error_text = error_elem.text

        # We only check that the expected message is a substring
        # (because SauceDemo messages may contain extra info)
        assert expected_message in error_text, (
            f"Expected error message to contain: '{expected_message}', "
            f"but got: '{error_text}'"
        )

        # Also ensure we are still on the login page (not inventory)
        current_url = driver.current_url
        assert "inventory" not in current_url, (
            f"Expected to stay on login page, but URL is {current_url}"
        )
