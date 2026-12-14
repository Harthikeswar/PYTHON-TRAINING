import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10 


def explain_status(code):
    """Return a friendly message for common HTTP status codes."""
    messages = {
        200: "OK - request succeeded",
        201: "Created - resource was crea  ted",
        400: "Bad request - check the data you sent",
        401: "Unauthorized - authentication required",
        404: "Not found",
        500: "Server error - something went wrong on the server",
    }
    return messages.get(code, "Unknown status code")


try:
    response = requests.get(f"{BASE_URL}/users", timeout=TIMEOUT)
    for user in response.json()[:5]:
        print(f"{user['id']} - {user['name']} - {user['email']}")
        
        
    new_post = {"title": "My Post", "body": "Hello REST", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=TIMEOUT)
    print(f"POST: {response.status_code}, id: {response.json()['id']}")

    put_resp = requests.put(
        f"{BASE_URL}/posts/1",
        json={"id": 1, "title": "Updated", "body": "Updated body", "userId": 1},
        timeout=TIMEOUT,
    )
    patch_resp = requests.patch(
        f"{BASE_URL}/posts/1", json={"title": "Patched"}, timeout=TIMEOUT
    )
    delete_resp = requests.delete(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    print(
        f"PUT: {put_resp.status_code} | PATCH: {patch_resp.status_code} "
        f"| DELETE: {delete_resp.status_code}"
    )

    response = requests.get(f"{BASE_URL}/posts/9999", timeout=TIMEOUT)
    print(f"GET /posts/9999 -> {response.status_code} {explain_status(response.status_code)}")

    print()
    for code in (200, 201, 400, 401, 404, 500):
        print(f"{code}: {explain_status(code)}")

except requests.exceptions.Timeout:
    print("The request timed out. Please try again.")
except requests.exceptions.ConnectionError:
    print("Could not connect. Check your internet connection.")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
