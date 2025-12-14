from django.urls import path
from . import views

app_name = "frontend"

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.user_dashboard, name="user_dashboard"),

    path("graph/", views.graph_page, name="graph"),
    path("graph/csv/", views.download_csv, name="graph_csv"),
]
