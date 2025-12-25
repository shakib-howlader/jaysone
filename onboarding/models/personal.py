import uuid
from django.db import models
from django.contrib.auth import get_user_model
from onboarding.models.fields import EncryptTextField

User = get_user_model()


class PersonalDetails(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="personal_details"
    )

    personal_email = EncryptTextField()
    phone_number = EncryptTextField()
    alternate_mobile = EncryptTextField(blank=True, null=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()

    communication_address = EncryptTextField()
    permanent_address = EncryptTextField()

    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pin_code = models.CharField(max_length=20)

    bank_name = EncryptTextField()
    bank_account_number = EncryptTextField()
    ifsc_code = EncryptTextField()

    pan_number = EncryptTextField()
    aadhaar_number = EncryptTextField()
    passport_number = EncryptTextField(blank=True, null=True)

    uan_number = EncryptTextField(blank=True, null=True)
    epf_number = EncryptTextField(blank=True, null=True)
    esi_number = EncryptTextField(blank=True, null=True)

    marital_status = models.CharField(max_length=20)
    blood_group = models.CharField(max_length=5)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Personal Details"