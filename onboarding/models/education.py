import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class EducationRecord(models.Model):

    EDUCATION_LEVEL_CHOICES = [
        ("10th", "10th"),
        ("12th", "12th"),
        ("UG", "Under Graduate"),
        ("PG", "Post Graduate"),
    ]

    id  = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="education_records"
    )

    education_level = models.CharField(
        max_length=10,
        choices=EDUCATION_LEVEL_CHOICES
    )

    institution_name = models.CharField(max_length=255)
    specialization = models.CharField(max_length=255, blank=True, null=True)

    college_name = models.CharField(max_length=255, blank=True, null=True)
    university_name = models.CharField(max_length=255, blank=True, null=True)

    board = models.CharField(max_length=255, blank=True, null=True)

    year_of_completion = models.PositiveIntegerField()
    graduation_percentage = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.education_level}"