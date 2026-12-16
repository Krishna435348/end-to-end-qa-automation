
from playwright.sync_api import expect


class LoginPage:

    def __init__(self, page):
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def verify_login_success(self):
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

    def verify_login_error(self, message):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(message)
