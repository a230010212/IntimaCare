import requests
import json

url = "http://localhost:8000/chat"
test_case = {
    "history": [],
    "user_input": "test"
}

response = requests.post(url, json=test_case)
print("Status:", response.status_code)
print("Response:", response.text)
