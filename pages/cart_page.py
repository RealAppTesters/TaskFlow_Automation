# pages/cart_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Ensure cart page is loaded
        self.wait.until(
            EC.presence_of_element_located((By.ID, "cart_contents_container"))
        )

    def get_first_item_name(self) -> str:
        """Return the name of the first item shown in the cart."""
        return self.driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    def go_to_checkout(self):
        """Click the Checkout button and return a CheckoutPage."""
        self.driver.find_element(By.ID, "checkout").click()
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)
