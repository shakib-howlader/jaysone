from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from datetime import date, timedelta, datetime
from onboarding.serializers.personal import PersonalDetailsSerializer
from onboarding.serializers.education import EducationRecordSerializer
from onboarding.serializers.work import WorkHistorySerializer
from onboarding.serializers.document import DocumentSerializer
from onboarding.models.work import WorkHistory

User = get_user_model()

class PersonalDetailsSerializerTest(TestCase):
    def test_future_dob_validation(self):
        """Test that date_of_birth cannot be in the future."""
        future_date = date.today() + timedelta(days=1)
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "date_of_birth": future_date,
            "personal_email": "john@example.com",
            # Add other required fields with dummy data
            "phone_number": "1234567890",
            "communication_address": "Addr 1",
            "permanent_address": "Addr 2",
            "city": "City",
            "state": "State",
            "pin_code": "123456",
            "bank_name": "Bank",
            "bank_account_number": "123456",
            "ifsc_code": "IFSC",
            "pan_number": "PAN",
            "aadhaar_number": "AADHAAR",
            "marital_status": "Single",
            "blood_group": "O+"
        }
        serializer = PersonalDetailsSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("date_of_birth", serializer.errors)
        self.assertEqual(str(serializer.errors["date_of_birth"][0]), "Date of birth cannot be in the future.")

    def test_valid_personal_details(self):
        """Test valid personal details."""
        past_date = date.today() - timedelta(days=365 * 20)
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "date_of_birth": past_date,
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
            "pan_number": "PAN",
            "aadhaar_number": "AADHAAR",
            "marital_status": "Single",
            "blood_group": "O+"
        }
        serializer = PersonalDetailsSerializer(data=data)
        self.assertTrue(serializer.is_valid(), serializer.errors)

class EducationRecordSerializerTest(TestCase):
    def test_year_validation(self):
        """Test year of completion strict validation."""
        data = {
            "education_level": "UG",
            "year_of_completion": 1900,  # Too old
            "institution_name": "College Uni",
            "specialization": "CS",
            "college_name": "College",
            "university_name": "Uni",
            "graduation_percentage": 90
        }
        serializer = EducationRecordSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("year_of_completion", serializer.errors)

    def test_ug_strict_validation(self):
        """Test missing fields for UG/PG."""
        data = {
            "education_level": "UG",
            "institution_name": "College Uni",
            "year_of_completion": 2020,
            # Missing specialization, college, university
            "graduation_percentage": 80
        }
        serializer = EducationRecordSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("specialization", serializer.errors)
        self.assertIn("college_name", serializer.errors)
        self.assertIn("university_name", serializer.errors)

    def test_school_board_validation(self):
        """Test board requirement for 10th/12th."""
        data = {
            "education_level": "10th",
            "institution_name": "School",
            "year_of_completion": 2010,
            "graduation_percentage": 80,
            # Missing board
        }
        # In education.py serializer, it checks 'board' if level in (10th, 12th)
        serializer = EducationRecordSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("board", serializer.errors)

class WorkHistorySerializerTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="password")
        self.context = {'request': type('Request', (object,), {'user': self.user})}

    def test_end_date_before_start_date(self):
        """Test end date validation."""
        data = {
            "company_name": "Tech Corp",
            "job_title": "Dev",
            "start_date": "2023-01-01",
            "end_date": "2022-01-01", # invalid
            "is_current": False
        }
        serializer = WorkHistorySerializer(data=data, context=self.context)
        self.assertFalse(serializer.is_valid(), serializer.errors)
        self.assertIn("end_date", serializer.errors)

    def test_current_job_multiple_not_allowed(self):
        """Test that user cannot have multiple current jobs."""
        # Create existing current job
        WorkHistory.objects.create(
            user=self.user,
            company_name="Old Corp",
            job_title="Dev",
            start_date=date(2020, 1, 1),
            is_current=True
        )
        
        # Try to add another current job
        data = {
            "company_name": "New Corp",
            "job_title": "Lead",
            "start_date": "2023-01-01",
            "is_current": True
        }
        serializer = WorkHistorySerializer(data=data, context=self.context)
        self.assertFalse(serializer.is_valid())
        self.assertIn("is_current", serializer.errors)

    def test_current_job_no_end_date(self):
        """Test that current job cannot have an end date."""
        data = {
            "company_name": "New Corp",
            "job_title": "Lead",
            "start_date": "2023-01-01",
            "end_date": "2024-01-01",
            "is_current": True
        }
        serializer = WorkHistorySerializer(data=data, context=self.context)
        self.assertFalse(serializer.is_valid())
        self.assertIn("end_date", serializer.errors)


class DocumentSerializerTest(TestCase):
    def test_file_size_validation(self):
        """Test large file mock validation"""
        # Create 6MB file mock
        large_file = SimpleUploadedFile("big.pdf", b"a" * (6 * 1024 * 1024), content_type="application/pdf")
        data = {
            "document_type": "nid",
            "file": large_file
        }
        serializer = DocumentSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("file", serializer.errors)

    def test_file_type_validation(self):
        """Test unsupported file type."""
        bad_file = SimpleUploadedFile("script.py", b"print('hello')", content_type="text/x-python")
        data = {
            "document_type": "nid",
            "file": bad_file
        }
        serializer = DocumentSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("file", serializer.errors)
