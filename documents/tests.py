from django.test import TestCase
from accounts.models import User
from projects.models import Project
from claims.models import Claim
from .models import Document
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.exceptions import ValidationError

class DocumentModelTest(TestCase):
	def setUp(self):
		self.user = User.objects.create_user(username='uploader', password='pass', role=User.ADMIN)
		self.project = Project.objects.create(
			name='Test Project', employer='Test Employer', contract_type=Project.NEC4,
			start_date='2026-01-01', end_date='2026-12-31', budget=1000000, created_by=self.user
		)

	def test_document_file_type_validation(self):
		file = SimpleUploadedFile('test.txt', b'file_content')
		document = Document(
			project=self.project, file=file, document_type=Document.PDF, uploaded_by=self.user
		)
		with self.assertRaises(ValidationError):
			document.clean()
