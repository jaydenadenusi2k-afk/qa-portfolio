import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


class TestLogin:
    """Test suite for SauceDemo login functionality."""

    @pytest.mark.smoke
    def test_valid_login_redirects_to_inventory(self, driver):
        """Standard user can log in and reach the inventory page."""
        login = LoginPage(driver)
        login.load()
        login.login("standard_user", "secret_sauce")

        inventory = InventoryPage(driver)
        assert inventory.is_loaded(), "Inventory page should load after successful login"
        assert "inventory" in driver.current_url

    @pytest.mark.smoke
    def test_locked_out_user_sees_error(self, driver):
        """Locked-out user is blocked and shown a clear error message."""
        login = LoginPage(driver)
        login.load()
        login.login("locked_out_user", "secret_sauce")

        assert login.is_error_displayed(), "Error message should be visible"
        assert "locked out" in login.get_error_message().lower()

    @pytest.mark.regression
    def test_wrong_password_shows_error(self, driver):
        """Invalid password produces an error — credentials are not accepted."""
        login = LoginPage(driver)
        login.load()
        login.login("standard_user", "wrong_password")

        assert login.is_error_displayed()
        error = login.get_error_message()
        assert "Username and password do not match" in error

    @pytest.mark.regression
    def test_empty_username_shows_validation_error(self, driver):
        """Submitting with empty username triggers field validation."""
        login = LoginPage(driver)
        login.load()
        login.login("", "secret_sauce")

        assert login.is_error_displayed()
        assert "Username is required" in login.get_error_message()

    @pytest.mark.regression
    def test_empty_password_shows_validation_error(self, driver):
        """Submitting with empty password triggers field validation."""
        login = LoginPage(driver)
        login.load()
        login.login("standard_user", "")

        assert login.is_error_displayed()
        assert "Password is required" in login.get_error_message()

    @pytest.mark.regression
    @pytest.mark.parametrize("username,password", [
        ("performance_glitch_user", "secret_sauce"),
        ("error_user", "secret_sauce"),
        ("visual_user", "secret_sauce"),
    ])
    def test_other_user_types_can_login(self, driver, username, password):
        """Parametrised test — all non-locked user types reach inventory."""
        login = LoginPage(driver)
        login.load()
        login.login(username, password)

        inventory = InventoryPage(driver)
        assert inventory.is_loaded(), f"{username} should reach inventory page"
