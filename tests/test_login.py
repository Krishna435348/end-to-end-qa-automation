
from pages.login_page import LoginPage


def test_successful_login(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    login_page.verify_login_success()


def test_invalid_login(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("wrong_user", "wrong_password")
    login_page.verify_login_error(
        "Username and password do not match"
    )
