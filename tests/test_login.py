from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

PASSWORD = "secret_sauce"


def do_login(browser, base_url, username, password):
    browser.get(base_url)
    wait = WebDriverWait(browser, 15)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
    browser.find_element(By.ID, "user-name").send_keys(username)
    browser.find_element(By.ID, "password").send_keys(password)
    browser.find_element(By.ID, "login-button").click()


def get_error(browser):
    wait = WebDriverWait(browser, 10)
    el = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "[data-test='error']")))
    return el.text


def test_tc01_login_valid(browser, base_url, screenshot):
    do_login(browser, base_url, "standard_user", PASSWORD)
    WebDriverWait(browser, 10).until(EC.url_contains("inventory.html"))
    title = browser.find_element(By.CLASS_NAME, "title").text
    screenshot("TC01-login-valid")
    assert title == "Products"


def test_tc02_login_password_salah(browser, base_url, screenshot):
    do_login(browser, base_url, "standard_user", "salah123")
    error = get_error(browser)
    screenshot("TC02-password-salah")
    assert "do not match" in error


def test_tc03_login_kolom_kosong(browser, base_url, screenshot):
    do_login(browser, base_url, "", "")
    error = get_error(browser)
    screenshot("TC03-kolom-kosong")
    assert "Username is required" in error


def test_tc04_login_akun_terkunci(browser, base_url, screenshot):
    do_login(browser, base_url, "locked_out_user", PASSWORD)
    error = get_error(browser)
    screenshot("TC04-akun-terkunci")
    assert "locked out" in error