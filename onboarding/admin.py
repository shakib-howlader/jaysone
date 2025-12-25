from django.contrib import admin
from onboarding.models import PersonalDetails

@admin.register(PersonalDetails)
class PersonalDetailsAdmin(admin.ModelAdmin):
    list_display = ('user', 'personal_email', 'phone_number')
    
