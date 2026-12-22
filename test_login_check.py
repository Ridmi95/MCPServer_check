from playwright.sync_api import Page, expect


def test_login_check(page: Page):
    page.goto("https://www.demoblaze.com/index.html")
    login_button = page.locator("#login2")
    login_button.click()
    username = page.locator("#loginusername")
    username.fill("pavanol")
    password = page.locator("#loginpassword")
    password.fill("test@123")
    login_button = page.locator("button[onclick='logIn()']")
    login_button.click()
    welcome_link =page.locator("#nameofuser")
    expect(welcome_link).to_have_text("Welcome pavanol")





