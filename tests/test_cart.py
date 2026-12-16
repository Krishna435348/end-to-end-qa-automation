
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    login_page.verify_login_success()


def test_products_are_displayed(page):
    login(page)

    inventory = InventoryPage(page)
    inventory.verify_products_displayed()


def test_add_product_to_cart(page):
    login(page)

    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.verify_cart_count(1)


def test_remove_product_from_cart(page):
    login(page)

    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    page.locator(
        '[data-test="remove-sauce-labs-backpack"]'
    ).click()

    page.locator(".cart_item").wait_for(state="detached")
