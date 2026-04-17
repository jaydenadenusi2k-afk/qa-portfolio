import pytest
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


class TestInventory:
    """Test suite for product inventory and sorting."""

    @pytest.mark.smoke
    def test_inventory_displays_six_products(self, inventory_page):
        """Default inventory shows exactly 6 products."""
        assert inventory_page.get_product_count() == 6

    @pytest.mark.regression
    def test_sort_by_name_a_to_z(self, inventory_page):
        """Products sort alphabetically A→Z correctly."""
        inventory_page.sort_by("Name (A to Z)")
        names = inventory_page.get_product_names()
        assert names == sorted(names), "Products should be in A→Z order"

    @pytest.mark.regression
    def test_sort_by_name_z_to_a(self, inventory_page):
        """Products sort alphabetically Z→A correctly."""
        inventory_page.sort_by("Name (Z to A)")
        names = inventory_page.get_product_names()
        assert names == sorted(names, reverse=True), "Products should be in Z→A order"

    @pytest.mark.smoke
    def test_add_item_updates_cart_badge(self, inventory_page):
        """Adding an item increments the cart badge to 1."""
        assert inventory_page.get_cart_count() == 0
        inventory_page.add_first_item_to_cart()
        assert inventory_page.get_cart_count() == 1

    @pytest.mark.regression
    def test_add_all_items_shows_correct_cart_count(self, inventory_page):
        """Adding all 6 items shows badge count of 6."""
        inventory_page.add_all_items_to_cart()
        assert inventory_page.get_cart_count() == 6


class TestCheckoutJourney:
    """End-to-end checkout flow tests."""

    @pytest.mark.e2e
    def test_complete_purchase_journey(self, logged_in_driver):
        """
        Full end-to-end: log in → add item → checkout → confirm order.
        Represents the most critical user journey on the platform.
        """
        inventory = InventoryPage(logged_in_driver)
        assert inventory.is_loaded()

        # Add an item and go to cart
        inventory.add_first_item_to_cart()
        assert inventory.get_cart_count() == 1
        inventory.go_to_cart()

        # Proceed to checkout
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        wait = WebDriverWait(logged_in_driver, 10)
        wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

        # Fill in details
        checkout = CheckoutPage(logged_in_driver)
        checkout.fill_details("Jayden", "Adenusi", "RM9 5AA")
        checkout.continue_to_step_two()

        # Verify order total is shown and finish
        total = checkout.get_order_total()
        assert "Total" in total, "Order summary should display a total"
        checkout.finish_order()

        # Confirm success
        message = checkout.get_confirmation_message()
        assert "Thank you" in message, "Confirmation page should say 'Thank you'"

    @pytest.mark.e2e
    def test_checkout_fails_without_first_name(self, logged_in_driver):
        """
        Checkout validation: missing first name blocks progression.
        Ensures form validation is enforced before order is placed.
        """
        inventory = InventoryPage(logged_in_driver)
        inventory.add_first_item_to_cart()
        inventory.go_to_cart()

        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        wait = WebDriverWait(logged_in_driver, 10)
        wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

        checkout = CheckoutPage(logged_in_driver)
        checkout.fill_details("", "Adenusi", "RM9 5AA")
        checkout.continue_to_step_two()

        error = checkout.get_error_message()
        assert "First Name is required" in error
