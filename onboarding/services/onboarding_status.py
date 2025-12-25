from onboarding.models.personal import PersonalDetails
from onboarding.models.education import EducationRecord
from onboarding.models.work import WorkHistory
from onboarding.models.document import Document


def get_onboarding_status(user):
    return {
        "personal_details": PersonalDetails.objects.filter(user=user).exists(),
        "education_records": EducationRecord.objects.filter(user=user).exists(),
        "work_history": WorkHistory.objects.filter(user=user).exists(),
        "documents": Document.objects.filter(user=user).exists(),
    }
