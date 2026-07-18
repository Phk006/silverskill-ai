from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from profiles.models import Profile
from service_requests.models import ServiceRequest

from .forms import ServiceForm
from .models import Service


def home(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    services = Service.objects.filter(is_approved=True, user__profile__is_approved=True).select_related("user", "user__profile")

    if query:
        services = services.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(category__icontains=query)
            | Q(user__profile__profession__icontains=query)
            | Q(user__profile__skills__icontains=query)
        )
    if category:
        services = services.filter(category=category)

    context = {
        "services": services,
        "query": query,
        "category": category,
        "categories": Service.CATEGORY_CHOICES,
        "approved_profiles_count": Profile.objects.filter(is_approved=True).count(),
        "approved_services_count": Service.objects.filter(is_approved=True).count(),
        "request_count": ServiceRequest.objects.count(),
    }
    return render(request, "services/home.html", context)


def documents(request):
    doc_sections = [
        {
            "title": "MVP Scope",
            "items": [
                "Retirees can sign up and create profiles.",
                "Approved retirees can list services.",
                "Clients can browse, search, and request services.",
                "Admin approval keeps public listings curated.",
            ],
        },
        {
            "title": "Backend",
            "items": [
                "Django application with SQLite for prototype storage.",
                "Django REST Framework endpoint for approved services.",
                "Request records and chatbot messages are stored server-side.",
                "Vercel serverless entrypoint included for public demo hosting.",
            ],
        },
        {
            "title": "Launch Plan",
            "items": [
                "Start with 10 manually onboarded retirees.",
                "Add 10-20 approved services across finance, teaching, mentoring, consulting, and engineering.",
                "Validate the request flow before adding payments.",
                "Promote locally through Bangalore networks, WhatsApp groups, and LinkedIn.",
            ],
        },
    ]
    return render(request, "services/documents.html", {"doc_sections": doc_sections})


@login_required
def dashboard(request):
    profile = Profile.objects.filter(user=request.user).first()
    services = Service.objects.filter(user=request.user)
    incoming_requests = ServiceRequest.objects.filter(service__user=request.user).select_related("service")
    return render(
        request,
        "services/dashboard.html",
        {"profile": profile, "services": services, "incoming_requests": incoming_requests},
    )


def service_detail(request, pk):
    service = get_object_or_404(
        Service.objects.select_related("user", "user__profile"),
        pk=pk,
        is_approved=True,
        user__profile__is_approved=True,
    )
    return render(request, "services/service_detail.html", {"service": service})


@login_required
def service_create(request):
    form = ServiceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        service = form.save(commit=False)
        service.user = request.user
        service.save()
        return redirect("dashboard")

    return render(request, "services/service_form.html", {"form": form, "mode": "create"})


@login_required
def service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk, user=request.user)
    form = ServiceForm(request.POST or None, instance=service)
    if request.method == "POST" and form.is_valid():
        updated = form.save(commit=False)
        updated.is_approved = False
        updated.save()
        return redirect("dashboard")

    return render(request, "services/service_form.html", {"form": form, "mode": "edit"})
