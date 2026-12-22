from playwright.sync_api import Page, expect

from ai.demoblaze_page import DemoblazePage


def test_login_logout(page: Page) -> None:
    store = DemoblazePage(page)
    store.open()

    expect(store.login_link).to_be_visible()
    store.open_login_dialog()
    expect(store.login_modal).to_be_visible()
    store.login("pavanol", "test@123")

    expect(store.logout_link).to_be_visible()
    expect(store.welcome_message).to_have_text("Welcome pavanol")

    store.logout()
    expect(store.login_link).to_be_visible()


"""
1. Generate and execute a Playwright test using pytest and Playwright MCP.

Test Scenario:

2. Open the URL: https://www.demoblaze.com/index.html
3. Click on the “Log in” link in the top navigation bar.
4. Enter pavanol in the Username field.
5. Enter test@123 in the Password field.
6. Click on the “Log in” button.
7. Verify that the “Log out” link is visible.
8. Verify that the text “Welcome pavanol” appears at the top right of the page.
9. Click on the “Log out” link.
10. Verify that the “Log in” link is visible again after logging out.

Implementation Requirements:

11. Apply the Page Object Model (POM) design pattern for page structure and element management.
12. Save all page object files inside the project’s ai/ directory.
13. Follow the pytest-style convention (functions starting with test_).
14. Execute each step interactively using Playwright MCP tools to validate flow and elements.
15. Once all steps are validated successfully, generate and save the final test script as ai/test_login_logout.py.
16. Automatically execute the saved test in headed mode (browser visible).
17. If any step or assertion fails, analyze, fix, and rerun the test until it passes successfully.

Expected Output:
A fully functional Playwright + pytest test suite using the POM pattern.
The generated script should perform the complete login and logout flow on Demoblaze, accurately validating UI elements and messages at each stage


"""