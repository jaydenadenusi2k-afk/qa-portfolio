from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object for SauceDemo checkout flow (step one and two)."""

    # Step 1 locators
    FIRST_NAME  = (By.ID, "first-name")
    LAST_NAME   = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    ERROR_MSG   = (By.CSS_SELECTOR, "[data-test='error']")

    # Step 2 locators
    FINISH_BTN        = (By.ID, "finish")
    SUMMARY_TOTAL     = (By.CLASS_NAME, "summary_total_label")
    COMPLETE_HEADER   = (By.CLASS_NAME, "complete-header")

    def fill_details(self, first, last, postcode):
        self.type_text(*self.FIRST_NAME, first)
        self.type_text(*self.LAST_NAME, last)
        self.type_text(*self.POSTAL_CODE, postcode)

    def continue_to_step_two(self):
        self.click(*self.CONTINUE_BTN)

    def get_order_total(self):
        return self.get_text(*self.SUMMARY_TOTAL)

    def finish_order(self):
        self.click(*self.FINISH_BTN)

    def get_confirmation_message(self):
        return self.get_text(*self.COMPLETE_HEADER)

    def get_error_message(self):
        return self.get_text(*self.ERROR_MSG)
