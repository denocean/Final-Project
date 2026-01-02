from django.test import TestCase
from accounts.models import User
from projects.models import Project
from .models import Event
from django.core.exceptions import ValidationError

class EventModelTest(TestCase):
	def setUp(self):
		self.user = User.objects.create_user(username='pm', password='pass', role=User.PROJECT_MANAGER)
		self.project = Project.objects.create(
			name='Test Project', employer='Test Employer', contract_type=Project.NEC4,
			start_date='2026-01-01', end_date='2026-12-31', budget=1000000, created_by=self.user
		)

	def test_event_delay_days_validation(self):
		event = Event(
			project=self.project, title='Delay', description='Test', date_occurred='2026-01-02',
			delay_days=-1, responsible_party='Contractor', created_by=self.user
		)
		with self.assertRaises(ValidationError):
			event.clean()
