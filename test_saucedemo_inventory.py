# test_saucedemo_inventory.py

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com"
STANDARD_USER = "standard_user"
STANDARD_PASSWORD = "secret_sauce"


@pytest.fixture
def browser():
    """Simple fixture: open Chrome before each test, close after."""
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def login_as_standard_user(driver):
    """Helper: log in as standard_user and land on inventory page."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "user-name").send_keys(STANDARD_USER)
    driver.find_element(By.ID, "password").send_keys(STANDARD_PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    # Wait until inventory page is loaded
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "inventory_container"))
    )


# 1) Add to cart & verify cart count
def test_add_single_item_shows_cart_badge(browser):
    driver = browser
    login_as_standard_user(driver)

    # Add "Sauce Labs Backpack" to cart
    add_btn = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    add_btn.click()

    # Verify cart badge shows "1"
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "1"


# 2) Add and remove item updates cart badge
def test_add_and_remove_items_updates_cart_badge(browser):
    driver = browser
    login_as_standard_user(driver)

    # Add two items
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()

    # Badge should be "2"
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "2"

    # Remove one item
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    # Badge should now be "1"
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "1"

    # Remove the second item
    driver.find_element(By.ID, "remove-sauce-labs-bike-light").click()

    # When cart is empty, the badge disappears
    badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    assert len(badges) == 0


# 3) Verify inventory sorting by price (Low → High)
def test_sort_inventory_by_price_low_to_high(browser):
    driver = browser
    login_as_standard_user(driver)

    # Select "Price (low to high)" from sort dropdown
    sort_select = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_select.select_by_value("lohi")

    # Grab all prices
    price_elements = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    prices = [float(p.text.replace("$", "")) for p in price_elements]

    # Verify prices are sorted ascending
    assert prices == sorted(prices), f"Prices not sorted low→high: {prices}"


# 4) Checkout flow: add item, go through checkout and verify completion
def test_checkout_single_item_success(browser):
    driver = browser
    login_as_standard_user(driver)

    # Add one item
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Go to cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Verify item is in the cart
    cart_item_name = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Sauce Labs Backpack" in cart_item_name

    # Start checkout
    driver.find_element(By.ID, "checkout").click()

    # Fill in checkout info
    driver.find_element(By.ID, "first-name").send_keys("Metze")
    driver.find_element(By.ID, "last-name").send_keys("QA")
    driver.find_element(By.ID, "postal-code").send_keys("1234")

    driver.find_element(By.ID, "continue").click()

    # On overview page, verify item still present
    overview_item_name = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Sauce Labs Backpack" in overview_item_name

    # Finish order
    driver.find_element(By.ID, "finish").click()

    # Verify thank-you message
    complete_header = driver.find_element(By.CLASS_NAME, "complete-header")
    assert "Thank you for your order" in complete_header.text


# 5) Validate product details page (name/price match from inventory)
def test_product_details_match_inventory(browser):
    driver = browser
    login_as_standard_user(driver)

    # Work with the first product on the inventory page
    first_item = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]

    name_on_list = first_item.find_element(By.CLASS_NAME, "inventory_item_name").text
    price_on_list = first_item.find_element(By.CLASS_NAME, "inventory_item_price").text

    # Click the title to open details page
    first_item.find_element(By.CLASS_NAME, "inventory_item_name").click()

    # Now on product details page
    detail_name = driver.find_element(By.CLASS_NAME, "inventory_details_name").text
    detail_price = driver.find_element(By.CLASS_NAME, "inventory_details_price").text

    assert detail_name == name_on_list
    assert detail_price == price_on_list
