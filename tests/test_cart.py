import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

PASSWORD = "secret_sauce"
PRODUK = "sauce-labs-backpack"


@pytest.fixture
def logged_in(browser, base_url):
    """Login sebagai standard_user, browser baru tiap test (keranjang kosong)."""
    browser.get(base_url)
    wait = WebDriverWait(browser, 15)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
    browser.find_element(By.ID, "user-name").send_keys("standard_user")
    browser.find_element(By.ID, "password").send_keys(PASSWORD)
    browser.find_element(By.ID, "login-button").click()
    wait.until(EC.url_contains("inventory.html"))
    return browser


def test_tc05_tambah_produk(logged_in, screenshot):
    browser = logged_in
    wait = WebDriverWait(browser, 10)

    browser.find_element(By.CSS_SELECTOR, f"[data-test='add-to-cart-{PRODUK}']").click()

    badge = wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "shopping_cart_badge")))
    screenshot("TC05-tambah-produk")
    assert badge.text == "1"

    # Pastikan produk benar-benar ada di halaman keranjang
    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("cart.html"))
    items = browser.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items) == 1


def test_tc06_hapus_produk(logged_in, screenshot):
    browser = logged_in
    wait = WebDriverWait(browser, 10)

    browser.find_element(By.CSS_SELECTOR, f"[data-test='add-to-cart-{PRODUK}']").click()
    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("cart.html"))

    browser.find_element(By.CSS_SELECTOR, f"[data-test='remove-{PRODUK}']").click()

    wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "cart_item")))
    screenshot("TC06-hapus-produk")
    assert len(browser.find_elements(By.CLASS_NAME, "cart_item")) == 0
    assert len(browser.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 0