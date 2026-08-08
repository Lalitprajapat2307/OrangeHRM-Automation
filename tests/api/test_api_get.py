from playwright.sync_api import Playwright


def test_api_get(playwright: Playwright):

    response = playwright.request.new_context(
        extra_http_headers={
            "Accept": "application/json",
            "x-api-key": "reqres_1c36765b6ceb4ca68cf85f0a823dc724"
        }
    ).get("https://reqres.in/api/users?page=2")

    print("Status Code:", response.status)
    print("Response Body:")
    print(response.text())

    assert response.status == 200

    json_data = response.json()

    print("Page:", json_data["page"])
    print("Per Page:", json_data["per_page"])
    print("Total:", json_data["total"])
    print("Total Pages:", json_data["total_pages"])

    print("\nUsers:")

    for user in json_data["data"]:
        print("--------------------------------")
        print("ID:", user["id"])
        print("Email:", user["email"])
        print("First Name:", user["first_name"])
        print("Last Name:", user["last_name"])
        print("Avatar:", user["avatar"])