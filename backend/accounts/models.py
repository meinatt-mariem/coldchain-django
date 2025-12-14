from django.conf import settings
from django.db import models
from django.contrib.auth.models import User

class Role(models.Model):
    """
    Role = نوع المستخدم (Technical/Pharma/Site).
    level: 1=Technical, 2=Pharma, 3=Site Manager
    """
    name = models.CharField(max_length=50, unique=True)
    level = models.PositiveIntegerField(unique=True)

    class Meta:
        ordering = ["level"]

    def __str__(self):
        return f"{self.name} (L{self.level})"


class Profile(models.Model):
    """
    Profile = معلومات إضافية للمستخدم + السلسلة ديال escalation.
    manager = الشخص اللي فوق هذا user فالسلم.
    """
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.PROTECT)

    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True, blank=True,
        related_name="team_members",
        on_delete=models.SET_NULL
    )

    phone = models.CharField(max_length=30, blank=True, default="")
    telegram_chat_id = models.CharField(max_length=50, blank=True, default="")

    def __str__(self):
        return f"{self.user.username} -> {self.role}"
