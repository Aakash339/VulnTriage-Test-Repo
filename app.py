import requests
import urllib3


def fetch_data():
    response = requests.get(
        "https://example.com",
        timeout=10
    )
    return response.text


def fetch_with_urllib3():
    http = urllib3.PoolManager()
    response = http.request("GET", "https://example.com")
    return response.data
