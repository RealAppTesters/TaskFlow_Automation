import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


# --------------------------
# FIXTURE: Setup & Teardown
# --------------------------
@pytest.fixture(scope="module")
def driver():
    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service)
    browser.maximize_window()
    browser.implicitly_wait(5)
    yield browser
    browser.quit()


# --------------------------
# TEST: Successful login
# --------------------------
def test_taskflow_successful_login(driver):
    TASKFLOW_LOGIN_URL = "https://www.saucedemo.com/"   # <-- replace with your TaskFlow login URL
    driver.get(TASKFLOW_LOGIN_URL)

    wait = WebDriverWait(driver, 10)

    # --------------------------
    # Locate username (ID)
    # --------------------------
    username = wait.until(EC.presence_of_element_located(
        (By.ID, "user-name")  # <-- change to your TaskFlow username field ID
    ))
    username.send_keys("standard_user")  # <-- your valid username

    # --------------------------
    # Locate password (CSS)
    # --------------------------
    password = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "input[type='password']")  # generic CSS works anywhere
    ))
    password.send_keys("secret_sauce")  # <-- your valid password

    # --------------------------
    # Locate login button (XPath)
    # --------------------------
    login_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//input[@id='login-button']")  # <-- change to your TaskFlow ID
    ))
    login_btn.click()

    # --------------------------
    # VERIFY LOGIN SUCCESS
    # --------------------------
    dashboard_title = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, ".title")
    ))

    assert dashboard_title.is_displayed()
    assert dashboard_title.text == "Products"   # change to your dashboard header text

    print("🎉 Login test PASSED — TaskFlow is working!")


