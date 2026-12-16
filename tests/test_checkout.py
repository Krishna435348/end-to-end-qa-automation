
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def open_checkout(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    login_page.verify_login_success()

    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    checkout = CheckoutPage(page)
    checkout.start_checkout()

    return checkout


def test_checkout_with_valid_details(page):
    checkout = open_checkout(page)

    checkout.enter_customer_details(
        "Krishna", "Tester", "518001"
    )
    checkout.continue_checkout()

    page.wait_for_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )


def test_checkout_missing_first_name(page):
    checkout = open_checkout(page)

    checkout.enter_customer_details(
        "", "Tester", "518001"
    )
    checkout.continue_checkout()

    checkout.verify_checkout_error("First Name is required")


def test_checkout_missing_postal_code(page):
    checkout = open_checkout(page)

    checkout.enter_customer_details(
        "Krishna", "Tester", ""
    )
    checkout.continue_checkout()

    checkout.verify_checkout_error("Postal Code is required")


def test_complete_purchase(page):
    checkout = open_checkout(page)

    checkout.enter_customer_details(
        "Krishna", "Tester", "518001"
    )
    checkout.continue_checkout()
    checkout.finish_purchase()
    checkout.verify_order_success()
