from django.urls import path

from .api_views import ServiceDetailApi, ServiceListApi


urlpatterns = [
    path("services/", ServiceListApi.as_view(), name="api_services"),
    path("services/<int:pk>/", ServiceDetailApi.as_view(), name="api_service_detail"),
]
