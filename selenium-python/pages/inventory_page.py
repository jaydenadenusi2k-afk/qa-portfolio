from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object for the SauceDemo product inventory page."""

    # Locators
    PRODUCT_TITLE      = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS      = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES      = (By.CLASS_NAME, "inventory_item_name")
    SORT_DROPDOWN      = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE         = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON          = (By.CLASS_NAME, "shopping_cart_link")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")

    def is_loaded(self):
        return self.is_visible(*self.PRODUCT_TITLE)

    def get_product_count(self):
        return len(self.driver.find_elements(*self.PRODUCT_ITEMS))

    def get_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def sort_by(self, option_text):
        """Sort products. Options: 'Name (A to Z)', 'Name (Z to A)',
        'Price (low to high)', 'Price (high to low)'"""
        select = Select(self.find(*self.SORT_DROPDOWN))
        select.select_by_visible_text(option_text)

    def add_first_item_to_cart(self):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTON)
        if buttons:
            buttons[0].click()

    def add_all_items_to_cart(self):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTON)
        for btn in buttons:
            btn.click()

    def get_cart_count(self):
        try:
            return int(self.get_text(*self.CART_BADGE))
        except Exception:
            return 0

    def go_to_cart(self):
        self.click(*self.CART_ICON)
