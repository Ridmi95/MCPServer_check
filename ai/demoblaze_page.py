from playwright.sync_api import Locator, Page


class DemoblazePage:
    URL = "https://www.demoblaze.com/index.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_link: Locator = page.locator("#login2")
        self.logout_link: Locator = page.locator("#logout2")
        self.welcome_message: Locator = page.locator("#nameofuser")
        self.login_modal: Locator = page.locator("#logInModal")
        self.username_input: Locator = page.locator("#loginusername")
        self.password_input: Locator = page.locator("#loginpassword")
        self.login_button: Locator = self.login_modal.get_by_role(
            "button", name="Log in", exact=True
        )

    def open(self) -> None:
        self.page.goto(self.URL)

    def open_login_dialog(self) -> None:
        self.login_link.click()

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def logout(self) -> None:
        self.logout_link.click()
