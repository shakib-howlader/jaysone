from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    onboarding_submitted = models.BooleanField(default=False)

    def __str__(self):
        return f"Profile of {self.user.username}"