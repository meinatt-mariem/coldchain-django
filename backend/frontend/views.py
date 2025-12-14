import csv
from django.http import HttpResponse
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods

from accounts.models import Profile
from alerts.models import Alert
from measurements.models import Measurement


def home(request):
    return render(request, "frontend/home.html")


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("frontend:user_dashboard")

    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("frontend:user_dashboard")
        error = "Nom d'utilisateur ou mot de passe incorrect."

    return render(request, "frontend/login.html", {"error": error})


def logout_view(request):
    logout(request)
    return redirect("frontend:home")


@login_required
def user_dashboard(request):
    try:
        profile = Profile.objects.select_related("role").get(user=request.user)
    except Profile.DoesNotExist:
        return redirect("frontend:login")

    role_name = profile.role.name

    alerts = Alert.objects.filter(current_assignee=request.user).order_by("-created_at")
    alerts_count = alerts.exclude(status="CLOSED").count()

    latest = Measurement.objects.order_by("-dt").first()
    recent_measurements = Measurement.objects.order_by("-dt")[:8]
    measures_count = Measurement.objects.count()

    return render(request, "frontend/dashboard.html", {
        "profile": profile,
        "role_name": role_name,
        "latest": latest,
        "alerts": alerts,
        "alerts_count": alerts_count,
        "recent_measurements": recent_measurements,
        "measures_count": measures_count,
    })




@login_required
def graph_page(request):
    return render(request, "frontend/graph.html")


@login_required
def download_csv(request):
    """
    Téléchargement CSV لآخر X أيام (default 30).
    URL: /graph/csv/?days=30
    """
    days = int(request.GET.get("days", 30))
    since = timezone.now() - timedelta(days=days)

    qs = Measurement.objects.filter(dt__gte=since).order_by("dt")

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="measurements_last_{days}_days.csv"'

    writer = csv.writer(response)
    writer.writerow(["dt", "temp", "hum"])

    for m in qs:
        writer.writerow([m.dt.isoformat(), m.temp, m.hum])

    return response
