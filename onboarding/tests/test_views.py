from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from onboarding.models.personal import PersonalDetails
from onboarding.models.education import EducationRecord
from onboarding.models.work import WorkHistory
from onboarding.models.document import Document
from django.core.files.uploadedfile import SimpleUploadedFile
from datetime import date

User = get_user_model()

class OnboardingBaseTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="password")
        self.profile = self.user.profile  # Created by signal usually, if not, create it
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

class PersonalDetailsViewTest(OnboardingBaseTestCase):
    def test_get_personal_details_not_found(self):
        url = reverse('personal-details')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(response.data['result'])

    def test_post_personal_details_success(self):
        url = reverse('personal-details')
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "date_of_birth": "1990-01-01",
            "personal_email": "john@example.com",
            "phone_number": "1234567890",
            "communication_address": "Addr 1",
            "permanent_address": "Addr 2",
            "city": "City",
            "state": "State",
            "pin_code": "123456",
            "bank_name": "Bank",
            "bank_account_number": "123456",
            "ifsc_code": "IFSC",
            "pan_number": "PAN1234",
            "aadhaar_number": "AADHAAR1234",
            "marital_status": "Single",
            "blood_group": "O+"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['result'])
        self.assertEqual(PersonalDetails.objects.count(), 1)

class EducationRecordViewTest(OnboardingBaseTestCase):
    def test_create_education_record(self):
        url = reverse('education-records')
        data = {
            "education_level": "UG",
            "institution_name": "University",
            "year_of_completion": 2020,
            "graduation_percentage": 85.0,
            "specialization": "Science",
            "college_name": "College",
            "university_name": "Uni"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data['result'])

    def test_list_education_records(self):
        EducationRecord.objects.create(
            user=self.user,
            education_level="10th",
            institution_name="School",
            year_of_completion=2010,
            graduation_percentage=90.0
        )
        url = reverse('education-records')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['data']), 1)

class WorkHistoryViewTest(OnboardingBaseTestCase):
    def test_create_work_history(self):
        url = reverse('work-history')
        data = {
            "company_name": "Company X",
            "job_title": "Developer",
            "start_date": "2021-01-01",
            "is_current": True
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data['result']) # Normalized to 'result'

class DocumentViewTest(OnboardingBaseTestCase):
    def test_upload_document(self):
        url = reverse('document-list-create')
        test_file = SimpleUploadedFile("resume.pdf", b"file_content", content_type="application/pdf")
        data = {
            "document_type": "resume",
            "file": test_file
        }
        response = self.client.post(url, data, format='multipart')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data['result'])

class OnboardingSubmitTest(OnboardingBaseTestCase):
    def test_submit_fail_incomplete(self):
        url = reverse('onboarding-submit')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['result'])

    def test_block_if_submitted(self):
        # Mark as submitted
        self.profile.onboarding_submitted = True
        self.profile.save()
        
        url = reverse('personal-details')
        data = {"first_name": "BlockMe"}
        response = self.client.post(url, data)
        # Custom Permission returns 403 Forbidden
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['detail'], "Onboarding already submitted.")
