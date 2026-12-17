import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--start-maximized")
    # Mencegah popup "change your password" dari Chrome mengganggu tes
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(45)
    yield driver
    driver.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def screenshot(browser):
    """Panggil screenshot('TC01-login-valid') untuk menyimpan bukti."""
    os.makedirs("screenshots", exist_ok=True)

    def _take(name):
        browser.save_screenshot(f"screenshots/{name}.png")

    return _take