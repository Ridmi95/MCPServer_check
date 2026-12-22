from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect


def test_search_tshirts_product(page: Page) -> None:
    page.goto("https://automationexercise.com/products")

    consent_button = page.locator(".fc-consent-root").get_by_role(
        "button", name="Consent"
    )
    try:
        consent_button.click(timeout=3000)
    except PlaywrightTimeoutError:
        pass

    page.get_by_role("textbox", name="Search Product").fill("T-shirts")
    page.locator("#submit_search").click()

    expect(page.get_by_role("heading", name="Searched Products")).to_be_visible()
    product_result = page.locator(
        ".features_items .productinfo p"
    ).filter(
        has_text="Premium Polo T-Shirts"
    )
    expect(product_result).to_be_visible()

"""
1. Generate and execute a Playwright test using pytest and Playwright MCP.

Test Scenario:

2. Open https://automationexercise.com/products
3. Search for "T-shirts"
4. Verify that "Premium Polo T-Shirts" is displayed in the search results

Implementation Requirements:

5. Use pytest-style structure (functions starting with test_).
6. Execute each step interactively through Playwright MCP tools.
7. Once all steps succeed, generate and save the final test script as aitesting/search_product.py.
8. Run the saved test automatically in headed mode (browser visible).
9. If any step or assertion fails, identify and fix the issue, then rerun until the test passes.

Expected Output:

A fully working Playwright + pytest test script.
The script should automate the complete flow described above and successfully validate the product name in the results.


"""