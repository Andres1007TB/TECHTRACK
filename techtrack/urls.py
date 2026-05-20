from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from core.views import login_redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("login/", auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path("logout/", auth_views.LogoutView.as_view(next_page='index'), name='logout'),
    path("login_redirect/", login_redirect, name='login_redirect'),
]
