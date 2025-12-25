import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class WorkHistory(models.Model):
    """
    Model to store work history records for users.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="work_histories"
    )

    company_name = models.CharField(max_length=255)
    job_title = models.CharField(max_length=255)

    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)  # null if currently working

    is_current = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"