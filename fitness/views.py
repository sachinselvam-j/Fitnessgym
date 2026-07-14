from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.http import Http404
from .models import MembershipBooking


def home(request):
    return render(request, "fitness/home.html")


def about(request):
    return render(request, "fitness/about.html")


def contact(request):
    return render(request, "fitness/contact.html")


def membership(request):
    return render(request, "fitness/membership.html")


def book_membership(request, plan):
    valid_plans = dict(MembershipBooking.PLAN_CHOICES)
    if plan not in valid_plans:
        raise Http404("Membership plan not found")

    error = None
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        phone = request.POST.get("phone", "").strip()
        if not name or not phone:
            error = "Please enter both your name and phone number."
        else:
            MembershipBooking.objects.create(name=name, phone=phone, plan=plan)
            return render(request, "fitness/booking_success.html", {"name": name, "plan_name": valid_plans[plan]})

    return render(request, "fitness/book_membership.html", {
        "plan": plan, "plan_name": valid_plans[plan], "error": error,
    })


@login_required(login_url="login")
def bookings(request):
    if request.user.username != "sachinselvam":
        return redirect('home')
    return render(request, "fitness/bookings.html", {"bookings": MembershipBooking.objects.all()})


def supplements(request):
    return render(request, "fitness/supplements.html")


def login_user(request):
    if request.user.is_authenticated:
        return redirect('home')
        
    error_msg = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        
        if not username or not password:
            error_msg = "Please fill in all fields."
        else:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('bookings')
            else:
                error_msg = "Invalid username or password."
                
    return render(request, "fitness/login.html", {"error": error_msg})


def signup_user(request):
    if request.user.is_authenticated:
        return redirect('home')

    error_msg = None
    username = ""
    email = ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not username or not password or not confirm_password:
            error_msg = "Please fill in all required fields."
        elif password != confirm_password:
            error_msg = "Passwords do not match."
        elif User.objects.filter(username__iexact=username).exists():
            error_msg = "That username is already taken."
        else:
            try:
                validate_password(password)
            except ValidationError as e:
                error_msg = " ".join(e.messages)

            if not error_msg:
                user = User.objects.create_user(username=username, email=email, password=password)
                login(request, user)
                return redirect('bookings')

    return render(request, "fitness/signup.html", {
        "error": error_msg, "username": username, "email": email,
    })


def logout_user(request):
    logout(request)
    return redirect('home')

