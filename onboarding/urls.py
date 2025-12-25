from django.urls import path
from onboarding.views import (
    PersonalDetailsView,
    EducationRecordListCreateView,
    EducationRecordDetailView,
    WorkHistoryListCreateView,
    WorkHistoryDetailView,
    DocumentListCreateView,
    DocumentDetailView,
    OnboardingStatusView,
    OnboardingSubmitView,
)

urlpatterns = [
    path("personal-details/", PersonalDetailsView.as_view(), name="personal-details"),

    path("education-records/", EducationRecordListCreateView.as_view(), name="education-records"),
    path("education-records/<uuid:pk>/", EducationRecordDetailView.as_view(), name="education-record-detail"),

    path("work-history/", WorkHistoryListCreateView.as_view(), name="work-history"),
    path("work-history/<uuid:pk>/", WorkHistoryDetailView.as_view(), name="work-history-detail"),

    path("documents/", DocumentListCreateView.as_view(), name="document-list-create"),
    path("documents/<uuid:pk>/", DocumentDetailView.as_view(), name="document-detail"),

    path("status/", OnboardingStatusView.as_view(), name="onboarding-status"),
    path("submit/", OnboardingSubmitView.as_view(), name="onboarding-submit"),
    ]