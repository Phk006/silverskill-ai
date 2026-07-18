from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from services import views as service_views
from users.views import SignUpView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", service_views.home, name="home"),
    path("documents/", service_views.documents, name="documents"),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profiles/", include("profiles.urls")),
    path("services/", include("services.urls")),
    path("requests/", include("service_requests.urls")),
    path("assistant/", include("assistant.urls")),
    path("api/", include("services.api_urls")),
]
