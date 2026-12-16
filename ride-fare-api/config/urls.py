from django.urls import path

from rides import views

urlpatterns = [path("fare/", views.fare)]
