
from playwright.sync_api import expect


class CheckoutPage:

    def __init__(self, page):
        self.page = page

    def start_checkout(self):
        self.page.locator('[data-test="checkout"]').click()

    def enter_customer_details(self, first_name, last_name, postal_code):
        self.page.locator('[data-test="firstName"]').fill(first_name)
        self.page.locator('[data-test="lastName"]').fill(last_name)
        self.page.locator('[data-test="postalCode"]').fill(postal_code)

    def continue_checkout(self):
        self.page.locator('[data-test="continue"]').click()

    def verify_checkout_error(self, message):
        expect(self.page.locator('[data-test="error"]')).to_contain_text(
            message
        )

    def finish_purchase(self):
        self.page.locator('[data-test="finish"]').click()

    def verify_order_success(self):
        expect(
            self.page.locator('[data-test="complete-header"]')
        ).to_have_text("Thank you for your order!")
