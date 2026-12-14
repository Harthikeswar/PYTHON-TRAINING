import os
import json
import requests
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("API_KEY")

try:
    response = requests.get(
        "https://httpbin.org/headers", headers={"X-API-Key": API_KEY},
        timeout=5
    )
    response.raise_for_status()

    data = response.json()
    received_key = data.get("headers", {}).get("X-Api-Key")
    print("Server received key:", received_key)

except requests.exceptions.Timeout:
    print("Request timed out!!! try later")
except requests.exceptions.ConnectionError:
    print("Connection eroor!!!, check connectin")
except requests.exceptions.HTTPError as e:
    print("HTTP ERROR:", e)


try:
    response = requests.get(
        "https://httpbin.org/delay/10", timeout=3
    )
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("TIME OUT after 3 Seconds: Please try again...")

except requests.exceptions.ConnectionError:
    print("Connection error!!!")


try:

    response = requests.get(

        "https://httpbin.org/status/500",

        timeout=5

    )

    response.raise_for_status()

except requests.exceptions.HTTPError:

    print("Server error 500 handled")


try:

    response = requests.get(

        "https://httpbin.org/json",

        timeout=5

    )

    response.raise_for_status()

    data = response.json()

    title = data.get("slideshow", {}).get("title")


    with open("result.json", "w") as file:

        json.dump(data, file, indent=4)


except requests.exceptions.Timeout:

    print("Request timed out!")

except requests.exceptions.ConnectionError:

    print("Connection error!")

except requests.exceptions.HTTPError as e:

    print("HTTP error:", e)



# Bonus: Retry on timeout

def safe_get(url):

    for attempt in range(1, 4):

        try:

            response = requests.get(url, timeout=3)

            response.raise_for_status()

            return response

        except requests.exceptions.Timeout:

            print(f"Timeout! Attempt {attempt}/3")

        except requests.exceptions.ConnectionError:

            print("Connection error!")

            break

    print("Maximum retries reached.")

    return None

safe_get("https://httpbin.org/delay/10")



