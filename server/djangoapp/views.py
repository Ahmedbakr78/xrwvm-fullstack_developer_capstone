from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth import logout, login, authenticate
from django.contrib import messages
from datetime import datetime
import json
import logging

from .models import CarMake, CarModel
from .populate import initiate
from .restapis import get_request, analyze_review_sentiments, post_review

logger = logging.getLogger(__name__)


def login_user(request):
    """Handle sign-in requests."""
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)


def logout_request(request):
    """Handle sign-out requests."""
    logout(request)
    data = {"userName": ""}
    return JsonResponse(data)


def registration(request):
    """Create a new user account and log them in."""
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    first_name = data.get('firstName', '')
    last_name = data.get('lastName', '')
    email = data.get('email', '')

    username_exist = User.objects.filter(username=username).exists()
    if username_exist:
        return JsonResponse({"userName": username, "error": "Already Registered"})

    user = User.objects.create_user(
        username=username, password=password,
        first_name=first_name, last_name=last_name, email=email)
    login(request, user)
    return JsonResponse({"userName": username})


def get_cars(request):
    """Return the seeded car makes/models as JSON."""
    if not CarMake.objects.exists():
        initiate()
    car_models = CarModel.objects.select_related('car_make')
    cars = [{"CarModel": cm.name, "CarMake": cm.car_make.name, "Year": cm.year}
            for cm in car_models]
    return JsonResponse({"CarModels": cars})


# Update the `get_dealerships` view to render the index page with
# a list of dealerships
def get_dealerships(request, state="All"):
    if state == "All":
        endpoint = "/fetchDealers"
    else:
        endpoint = "/fetchDealers/" + state
    dealerships = get_request(endpoint)
    return JsonResponse({"status": 200, "dealers": dealerships})


# Create a `get_dealer_reviews` view to render the reviews of a dealer
def get_dealer_reviews(request, dealer_id):
    if dealer_id:
        endpoint = "/fetchReviews/dealer/" + str(dealer_id)
        reviews = get_request(endpoint)
        if reviews:
            for review_detail in reviews:
                sentiment = analyze_review_sentiments(review_detail['review'])
                if sentiment:
                    review_detail['sentiment'] = sentiment['sentiment']
            return JsonResponse({"status": 200, "reviews": reviews})
        return JsonResponse({"status": 404, "reviews": []})
    return JsonResponse({"status": 400, "reviews": []})


# Create a `get_dealer_details` view to render the dealer details
def get_dealer_details(request, dealer_id):
    if dealer_id:
        endpoint = "/fetchDealer/" + str(dealer_id)
        dealer = get_request(endpoint)
        if isinstance(dealer, list) and dealer:
            dealer = dealer[0]
        return JsonResponse({"status": 200, "dealer": dealer})
    return JsonResponse({"status": 400, "dealer": None})


# Create an `add_review` view to submit a review
def add_review(request):
    if request.method == "POST":
        data = json.loads(request.body)
        name = data.get("name", request.user.first_name or request.user.username)
        review = data.get("review")
        purchase_date = data.get("purchase_date", str(datetime.today()))
        sentiment = analyze_review_sentiments(review)
        if sentiment:
            data["sentiment"] = sentiment["sentiment"]
        data["name"] = name
        data["purchase_date"] = purchase_date
        print(data)
        response = post_review(data)
        if response:
            return JsonResponse({"status": 200})
        return JsonResponse({"status": 500, "message": "Could not post the review"})
    return JsonResponse({"status": 405})
