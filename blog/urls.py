from django.urls import path
from .views import home, contact, about, main

urlpatterns = [
    path('main/',main,name='main'),
    path('home/', home, name='home'),
    path('contact/', contact, name='contact'),
    path('about/', about, name='about'),
]
