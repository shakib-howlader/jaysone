import uuid

from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Document(models.Model):

    DOCUMENT_TYPE_CHOICES = [
        ("resume", "Resume"),
        ("nid", "National ID"),
        ("passport", "Passport"),
        ("certificate", "Certificate"),
        ("other", "Other"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="documents",
    )

    document_type = models.CharField(
        max_length=20,
        choices=DOCUMENT_TYPE_CHOICES,
    )

    file = models.FileField(upload_to="documents/")
    original_filename = models.CharField(max_length=255)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.document_type}"