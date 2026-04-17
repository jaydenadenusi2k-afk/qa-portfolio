import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "smoke: fast smoke tests run on every build"
    )
    config.addinivalue_line(
        "markers", "regression: full regression suite"
    )
    config.addinivalue_line(
        "markers", "e2e: end-to-end journey tests"
    )


@pytest.fixture(scope="function")
def driver():
    """Provide a Chrome WebDriver instance. Headless in CI."""
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Provide a driver already logged into SauceDemo as standard_user."""
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")
    return driver


@pytest.fixture(scope="function")
def inventory_page(logged_in_driver):
    """Provide an InventoryPage instance on a logged-in session."""
    return InventoryPage(logged_in_driver)
