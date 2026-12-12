import requests
import os
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv('backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv('sentiment_analyzer_url', default="http://localhost:5050/")


def get_request(endpoint, **kwargs):
    """GET request against the Node.js dealership/review service."""
    params = ""
    if kwargs:
        for key, value in kwargs.items():
            params = params + key + "=" + str(value) + "&"
    request_url = backend_url + endpoint + "?" + params
    print("GET from {} ".format(request_url))
    try:
        response = requests.get(request_url, timeout=10)
        return response.json()
    except Exception as e:
        print("Network exception occurred:", e)
        return None


def analyze_review_sentiments(text):
    """Call the Flask sentiment analyzer microservice."""
    request_url = sentiment_analyzer_url + "analyze/" + text
    try:
        response = requests.get(request_url, timeout=10)
        return response.json()
    except Exception as e:
        print("Network exception occurred:", e)
        return None


def post_review(data_dict):
    """POST a review to the Node.js service."""
    request_url = backend_url + "/insert_review"
    try:
        response = requests.post(request_url, json=data_dict, timeout=10)
        return response.json()
    except Exception as e:
        print("Network exception occurred:", e)
        return None
