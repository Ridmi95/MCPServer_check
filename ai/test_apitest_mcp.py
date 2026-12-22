import json

from playwright.sync_api import Playwright


def test_product_details(playwright: Playwright) -> None:
    api = playwright.request.new_context()
    try:
        response = api.get("https://fakestoreapi.com/products/1")
        assert response.status == 200

        body = response.json()
        print(json.dumps(body, indent=2))

        assert {"id", "title", "price", "category", "description"} <= body.keys()
        assert body["id"] == 1
        assert body["price"] == 109.95
        assert body["category"] == "men's clothing"
    finally:
        api.dispose()


"""
1. Generate and execute an API test using pytest and Playwright MCP.

Test Scenario:

2. Set the API endpoint to https://fakestoreapi.com/products/1.
3. Send a GET request to the endpoint.
4. Verify the response status code is 200.
5. Validate that the response JSON contains the keys:
6. id, title, price, category, and description.
7. Verify the JSON response includes the following expected values:
{
  "id": 1,
  "price": 109.95,
  "category": "men's clothing"
}

8. Log the complete response body to the console.


Implementation Requirements:

9. Follow the pytest-style structure (functions start with test_).
10. Execute each step interactively using Playwright MCP tools for validation.
11. After successful validation, save the generated script as ai/test_apitest_mcp.py.
12. If any step or assertion fails, identify and fix the issue, then rerun until the test passes.

Expected Output:
A complete and functional Playwright + pytest API test script that verifies the 
product details from the Fake Store API and logs the response body.


"""