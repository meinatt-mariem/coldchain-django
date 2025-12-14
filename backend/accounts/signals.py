from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Profile, Role

User = get_user_model()

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        # إذا ما كاينش roles فالـ DB، نخلي profile ما يتخلقش role دابا
        # (غادي نختارو role من admin بعدين)
        role = Role.objects.order_by("level").first()
        if role:
            Profile.objects.create(user=instance, role=role)
