# pages/inventory_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ---------- Cart helpers ----------

    def add_to_cart(self, item_slug: str):
        """
        item_slug is the part AFTER 'add-to-cart-'
        e.g. 'sauce-labs-backpack'
        """
        add_id = f"add-to-cart-{item_slug}"
        self.driver.find_element(By.ID, add_id).click()

    def remove_from_cart(self, item_slug: str):
        """
        item_slug is the part AFTER 'remove-'
        e.g. 'sauce-labs-backpack'
        """
        remove_id = f"remove-{item_slug}"
        self.driver.find_element(By.ID, remove_id).click()

    def get_cart_count(self) -> int:
        """
        Return cart badge count as int.
        If no badge is present (empty cart), return 0.
        """
        badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        if not badges:
            return 0
        return int(badges[0].text)

    def open_cart(self):
        """Click the cart icon and return a CartPage instance."""
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    # ---------- Sorting ----------

    def sort_by_price_low_to_high(self):
        """Select 'Price (low to high)' in the sort dropdown."""
        sort_select = Select(
            self.driver.find_element(By.CLASS_NAME, "product_sort_container")
        )
        sort_select.select_by_value("lohi")

    def get_all_prices(self):
        """Return all product prices as a list of floats."""
        price_elements = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        return [float(p.text.replace("$", "")) for p in price_elements]

    # ---------- Product list & details ----------

    def get_first_item_name_and_price(self):
        """Return (name, price) tuple for the first inventory item."""
        self.wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )
        first_item = self.driver.find_elements(By.CLASS_NAME, "inventory_item")[0]

        name_text = first_item.find_element(By.CLASS_NAME, "inventory_item_name").text
        price_text = first_item.find_element(By.CLASS_NAME, "inventory_item_price").text
        return name_text, price_text

    def open_first_item_details(self):
        """Click the first product's title to open its details page."""
        first_item = self.driver.find_elements(By.CLASS_NAME, "inventory_item")[0]
        first_item.find_element(By.CLASS_NAME, "inventory_item_name").click()

    def get_detail_name(self):
        """Get product name on the details page."""
        return self.driver.find_element(By.CLASS_NAME, "inventory_details_name").text

    def get_detail_price(self):
        """Get product price on the details page."""
        return self.driver.find_element(By.CLASS_NAME, "inventory_details_price").text
