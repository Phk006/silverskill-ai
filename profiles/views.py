from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProfileForm
from .models import Profile


@login_required
def profile_create(request):
    profile = Profile.objects.filter(user=request.user).first()
    if profile:
        return redirect("profile_edit")

    form = ProfileForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        profile = form.save(commit=False)
        profile.user = request.user
        profile.save()
        return redirect("dashboard")

    return render(request, "profiles/profile_form.html", {"form": form, "mode": "create"})


@login_required
def profile_edit(request):
    profile = get_object_or_404(Profile, user=request.user)
    form = ProfileForm(request.POST or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        updated = form.save(commit=False)
        updated.is_approved = False
        updated.save()
        return redirect("dashboard")

    return render(request, "profiles/profile_form.html", {"form": form, "mode": "edit"})


def profile_detail(request, pk):
    profile = get_object_or_404(Profile.objects.select_related("user"), pk=pk, is_approved=True)
    return render(request, "profiles/profile_detail.html", {"profile": profile})
