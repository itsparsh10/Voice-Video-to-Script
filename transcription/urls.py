from django.urls import path
from .views import TranscribeView, HomeView, LoginView, CreateAccountView, AdminView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("login/", LoginView.as_view(), name="login"),
    path("create-account/", CreateAccountView.as_view(), name="create_account"),
    path("admin/", AdminView.as_view(), name="admin"),
    path("upload/", TranscribeView.as_view(), name="upload"),
]
