from django.urls import path

from .views import about, contact, home, programs

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("programs/", programs, name="programs"),
    path("contact/", contact, name="contact"),
]
