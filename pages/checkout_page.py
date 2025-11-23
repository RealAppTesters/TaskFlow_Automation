# pages/checkout_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Step 1: Your Information

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        self.wait.until(
            EC.presence_of_element_located((By.ID, "first-name"))
        )
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)

    def continue_to_overview(self):
        self.driver.find_element(By.ID, "continue").click()
        # Wait for overview container
        self.wait.until(
            EC.presence_of_element_located((By.ID, "checkout_summary_container"))
        )

    # Overview page

    def get_overview_item_name(self) -> str:
        return self.driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    def finish_order(self):
        self.driver.find_element(By.ID, "finish").click()
        self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "complete-header"))
        )

    def get_complete_header(self) -> str:
        return self.driver.find_element(By.CLASS_NAME, "complete-header").text
