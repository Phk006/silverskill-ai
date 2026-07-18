from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from services.models import Service

from .forms import ServiceRequestForm


def request_service(request, service_id):
    service = get_object_or_404(
        Service.objects.select_related("user", "user__profile"),
        pk=service_id,
        is_approved=True,
        user__profile__is_approved=True,
    )
    form = ServiceRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        service_request = form.save(commit=False)
        service_request.service = service
        service_request.save()
        if service.user.email:
            send_mail(
                subject=f"New SilverSkill request: {service.title}",
                message=f"{service_request.client_name} wrote:\n\n{service_request.message}\n\nReply to: {service_request.client_email}",
                from_email=None,
                recipient_list=[service.user.email],
                fail_silently=True,
            )
        messages.success(request, "Request sent. The expert can now contact you directly.")
        return redirect("service_detail", pk=service.pk)

    return render(request, "service_requests/request_form.html", {"form": form, "service": service})
