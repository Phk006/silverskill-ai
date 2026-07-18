from rest_framework.generics import ListAPIView, RetrieveAPIView

from .models import Service
from .serializers import ServiceSerializer


class ServiceListApi(ListAPIView):
    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(is_approved=True, user__profile__is_approved=True).select_related("user", "user__profile")


class ServiceDetailApi(RetrieveAPIView):
    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(is_approved=True, user__profile__is_approved=True).select_related("user", "user__profile")
