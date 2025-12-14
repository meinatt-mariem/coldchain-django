from .models import Alert
from accounts.models import Profile

MIN_TEMP = 2
MAX_TEMP = 8

def handle_measurement_alert(measurement):
    temp = measurement.temp

    if MIN_TEMP <= temp <= MAX_TEMP:
        return  # لا alert

    # أول user = Technical (L1)
    tech_profile = Profile.objects.filter(
        role__level=1
    ).first()

    alert = Alert.objects.filter(
        measurement=measurement,
        status="OPEN"
    ).first()

    if not alert:
        # create new alert
        Alert.objects.create(
            measurement=measurement,
            current_assignee=tech_profile.user,
            counter=1
        )
    else:
        alert.counter += 1

        # escalation
        if alert.counter >= 3:
            profile = alert.current_assignee.profile
            if profile.manager:
                alert.current_assignee = profile.manager.user
                alert.counter = 1

        alert.save()
