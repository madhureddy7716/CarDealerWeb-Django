from django.shortcuts import render, redirect
from django.contrib import messages
from contacts.models import ContactMessage
from django.contrib.auth.models import User
from django.core.mail import send_mail

from .models import Team
from cars.models import Car
from contacts.models import Contact


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------
def home(request):
    teams = Team.objects.all()
    featured_cars = Car.objects.filter(is_featured=True).order_by('-created_date')
    all_cars = Car.objects.order_by('-created_date')

    model_search = Car.objects.values_list('model', flat=True).distinct()
    city_search = Car.objects.values_list('city', flat=True).distinct()
    year_search = Car.objects.values_list('year', flat=True).distinct()
    body_style_search = Car.objects.values_list('body_style', flat=True).distinct()

    context = {
        'teams': teams,
        'featured_cars': featured_cars,
        'all_cars': all_cars,
        'model_search': model_search,
        'city_search': city_search,
        'year_search': year_search,
        'body_style_search': body_style_search,
    }
    return render(request, 'pages/home.html', context)


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------
def about(request):
    teams = Team.objects.all()
    return render(request, 'pages/about.html', {'teams': teams})


# --------------------------------------------------
# SERVICES PAGE
# --------------------------------------------------
def services(request):
    return render(request, 'pages/services.html')


# --------------------------------------------------
# CONTACT PAGE (CAR INQUIRY)
# --------------------------------------------------
def contact(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )

        messages.success(request, "Your message has been sent successfully.")
        return redirect('contact')

    return render(request, 'pages/contact.html')


