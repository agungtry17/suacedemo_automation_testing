import pytest
from selenium.common.exceptions import TimeoutException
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


def tambah_dan_buka_checkout(browser):
    """Tambah 1 produk, buka keranjang, klik Checkout."""
    wait = WebDriverWait(browser, 10)
    browser.find_element(By.CSS_SELECTOR, f"[data-test='add-to-cart-{PRODUK}']").click()
    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("cart.html"))
    browser.find_element(By.CSS_SELECTOR, "[data-test='checkout']").click()
    wait.until(EC.url_contains("checkout-step-one.html"))


def isi_form(browser, nama_depan, nama_belakang, kode_pos):
    browser.find_element(By.ID, "first-name").send_keys(nama_depan)
    browser.find_element(By.ID, "last-name").send_keys(nama_belakang)
    browser.find_element(By.ID, "postal-code").send_keys(kode_pos)
    browser.find_element(By.ID, "continue").click()


def get_error(browser):
    el = WebDriverWait(browser, 10).until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "[data-test='error']")))
    return el.text


def test_tc07_checkout_lengkap(logged_in, screenshot):
    browser = logged_in
    wait = WebDriverWait(browser, 10)

    tambah_dan_buka_checkout(browser)
    isi_form(browser, "Budi", "Santoso", "50111")
    wait.until(EC.url_contains("checkout-step-two.html"))
    browser.find_element(By.ID, "finish").click()

    wait.until(EC.url_contains("checkout-complete.html"))
    header = browser.find_element(By.CLASS_NAME, "complete-header").text
    screenshot("TC07-checkout-lengkap")
    assert "Thank you for your order" in header


def test_tc08_nama_depan_kosong(logged_in, screenshot):
    browser = logged_in
    tambah_dan_buka_checkout(browser)
    isi_form(browser, "", "Santoso", "50111")

    error = get_error(browser)
    screenshot("TC08-nama-depan-kosong")
    assert "First Name is required" in error


def test_tc09_kode_pos_kosong(logged_in, screenshot):
    browser = logged_in
    tambah_dan_buka_checkout(browser)
    isi_form(browser, "Budi", "Santoso", "")

    error = get_error(browser)
    screenshot("TC09-kode-pos-kosong")
    assert "Postal Code is required" in error


def test_tc10_checkout_keranjang_kosong(logged_in, screenshot):
    """
    Ekspektasi umum e-commerce: checkout tidak boleh dilanjutkan
    kalau keranjang kosong.
    - Tombol Checkout tidak ada / tidak bisa dipakai -> sesuai ekspektasi (PASS)
    - Form checkout tetap terbuka                    -> temuan, catat di Jira (FAIL)
    """
    browser = logged_in
    wait = WebDriverWait(browser, 10)

    browser.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("cart.html"))
    # Tunggu halaman keranjang selesai dirender (SauceDemo memakai JavaScript)
    wait.until(EC.presence_of_element_located((By.ID, "cart_contents_container")))
    assert len(browser.find_elements(By.CLASS_NAME, "cart_item")) == 0

    # Beri waktu singkat agar tombol Checkout muncul, kalau memang ada
    try:
        tombol = WebDriverWait(browser, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-test='checkout']")))
    except TimeoutException:
        screenshot("TC10-tombol-checkout-tidak-tersedia")
        return  # aplikasi mencegah checkout dengan keranjang kosong

    tombol.click()
    try:
        wait.until(EC.url_contains("checkout-step-one.html"))
    except TimeoutException:
        pass

    screenshot("TC10-checkout-keranjang-kosong")
    assert "checkout-step-one.html" not in browser.current_url, (
        "Aplikasi mengizinkan checkout dengan keranjang kosong"
    )