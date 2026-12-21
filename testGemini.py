import requests

url = "https://generativelanguage.googleapis.com"
def test_connection():
    try:
        response = requests.get(url, timeout=10)
        print("Connection successful:", response.status_code)
    except requests.RequestException as e:
        print("Connection failed:", e)