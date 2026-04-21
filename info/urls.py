from django.urls import path
from . import views

app_name = 'info'

urlpatterns = [
    path("", views.home, name="home"),
    path("haqqimizda/", views.about, name="about"),
    path("elaqe/", views.contact, name="contact"),
    path("faq/", views.faq, name="faq"),
]

