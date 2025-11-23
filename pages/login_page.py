# pages/login_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        """Open the SauceDemo login page."""
        self.driver.get(self.URL)
        return self

    def login_as(self, username: str, password: str):
        """
        Enter username & password, click login,
        and return an InventoryPage instance.
        """
        # Wait for username field to appear
        self.wait.until(EC.presence_of_element_located((By.ID, "user-name")))

        self.driver.find_element(By.ID, "user-name").clear()
        self.driver.find_element(By.ID, "user-name").send_keys(username)

        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys(password)

        self.driver.find_element(By.ID, "login-button").click()

        # Wait for inventory page to load
        self.wait.until(
            EC.presence_of_element_located((By.ID, "inventory_container"))
        )

        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)
