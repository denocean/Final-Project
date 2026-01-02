from django.test import TestCase
from accounts.models import User
from .models import Project
from django.urls import reverse

class ProjectModelTest(TestCase):
	def setUp(self):
		self.user = User.objects.create_user(username='admin', password='pass', role=User.ADMIN)
		self.project = Project.objects.create(
			name='Test Project', employer='Test Employer', contract_type=Project.NEC4,
			start_date='2026-01-01', end_date='2026-12-31', budget=1000000, created_by=self.user
		)

	def test_project_str(self):
		self.assertEqual(str(self.project), 'Test Project')

	def test_total_delay_days(self):
		self.assertEqual(self.project.total_delay_days(), 0)

class ProjectPermissionTest(TestCase):
	def setUp(self):
		self.admin = User.objects.create_user(username='admin', password='pass', role=User.ADMIN)
		self.pm = User.objects.create_user(username='pm', password='pass', role=User.PROJECT_MANAGER)
		self.contractor = User.objects.create_user(username='contractor', password='pass', role=User.CONTRACTOR)

	def test_admin_can_create_project(self):
		self.client.login(username='admin', password='pass')
		response = self.client.get(reverse('project-create'))
		self.assertEqual(response.status_code, 200)

	def test_contractor_cannot_create_project(self):
		self.client.login(username='contractor', password='pass')
		response = self.client.get(reverse('project-create'))
		self.assertEqual(response.status_code, 403)
