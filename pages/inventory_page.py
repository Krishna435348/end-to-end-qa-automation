
from playwright.sync_api import expect


class InventoryPage:

    def __init__(self, page):
        self.page = page
        self.products = page.locator('[data-test="inventory-item"]')
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')

    def verify_products_displayed(self):
        expect(self.products).to_have_count(6)

    def add_backpack_to_cart(self):
        self.page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        ).click()

    def verify_cart_count(self, count):
        expect(self.cart_badge).to_have_text(str(count))

    def open_cart(self):
        self.cart_link.click()
