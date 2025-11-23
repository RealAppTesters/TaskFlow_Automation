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
    """
    Simple fixture: open Chrome before each test, close after.
    Uses a small implicit wait + explicit waits where needed.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(3)
    yield driver
    driver.quit()


def login_as_standard_user(driver):
    """Log in as standard_user and wait for inventory page."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "user-name").clear()
    driver.find_element(By.ID, "user-name").send_keys(STANDARD_USER)

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(STANDARD_PASSWORD)

    driver.find_element(By.ID, "login-button").click()

    # Wait until inventory page is loaded (Products title)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
    )


def get_cart_badge_count(driver, timeout=5):
    """
    Helper: return the cart badge count as int.
    If the badge is not present (empty cart), return 0.
    """
    try:
        badge = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
        )
        return int(badge.text.strip())
    except Exception:
        # No badge (empty cart)
        return 0


# 1) Add to cart & verify cart count
def test_add_single_item_shows_cart_badge(browser):
    driver = browser
    login_as_standard_user(driver)

    # Add "Sauce Labs Backpack" to cart
    add_btn = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    add_btn.click()

    # Wait for badge to appear and assert it shows "1"
    count = get_cart_badge_count(driver, timeout=10)
    assert count == 1, f"Expected cart badge to be 1, got {count}"


# 2) Add and remove item updates cart badge
def test_add_and_remove_items_updates_cart_badge(browser):
    driver = browser
    login_as_standard_user(driver)

    # Add two items
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()

    # Badge should be 2
    count = get_cart_badge_count(driver, timeout=10)
    assert count == 2, f"Expected badge 2, got {count}"

    # Remove one item
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    count = get_cart_badge_count(driver, timeout=10)
    assert count == 1, f"Expected badge 1 after removing one item, got {count}"

    # Remove the second item – cart should be empty (no badge)
    driver.find_element(By.ID, "remove-sauce-labs-bike-light").click()
    count = get_cart_badge_count(driver, timeout=5)
    assert count == 0, f"Expected no badge after removing all items, got {count}"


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

    # Wait for cart page title "Your Cart"
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.CLASS_NAME, "title"), "Your Cart")
    )

    # Verify item is in the cart
    cart_item_name = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Sauce Labs Backpack" in cart_item_name

    # Start checkout
    # IMPORTANT: use data-test attribute (this is how SauceDemo exposes it)
    checkout_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-test='checkout']"))
    )
    checkout_button.click()

    # Fill in checkout info (Checkout: Your Information)
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.CLASS_NAME, "title"), "Checkout: Your Information")
    )

    driver.find_element(By.ID, "first-name").send_keys("Metze")
    driver.find_element(By.ID, "last-name").send_keys("QA")
    driver.find_element(By.ID, "postal-code").send_keys("1234")

    driver.find_element(By.ID, "continue").click()

    # On overview page, verify item still present
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.CLASS_NAME, "title"), "Checkout: Overview")
    )

    overview_item_name = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Sauce Labs Backpack" in overview_item_name

    # Finish order
    driver.find_element(By.ID, "finish").click()

    # Verify thank-you message
    complete_header = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    )
    assert "Thank you for your order" in complete_header.text


# 5) Validate product details page (name/price match from inventory)
def test_product_details_match_inventory(browser):
    driver = browser
    login_as_standard_user(driver)

    wait = WebDriverWait(driver, 10)

    # Work with the first product on the inventory page
    first_item = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]

    name_on_list = first_item.find_element(By.CLASS_NAME, "inventory_item_name").text
    price_on_list = first_item.find_element(By.CLASS_NAME, "inventory_item_price").text

    # Click the title to open details page
    first_item.find_element(By.CLASS_NAME, "inventory_item_name").click()

    # Wait for product details page to load
    detail_name_el = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_details_name"))
    )
    detail_price_el = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_details_price"))
    )

    detail_name = detail_name_el.text
    detail_price = detail_price_el.text

    assert detail_name == name_on_list
    assert detail_price == price_on_list

