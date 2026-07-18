from django.urls import path

from . import views


urlpatterns = [
    path("service/<int:service_id>/", views.request_service, name="request_service"),
]
