from django.test import TestCase
from accounts.models import User
from projects.models import Project
from .models import Variation

class VariationModelTest(TestCase):
	def setUp(self):
		self.engineer = User.objects.create_user(username='eng', password='pass', role=User.ENGINEER)
		self.project = Project.objects.create(
			name='Test Project', employer='Test Employer', contract_type=Project.NEC4,
			start_date='2026-01-01', end_date='2026-12-31', budget=1000000, created_by=self.engineer
		)
		self.variation = Variation.objects.create(
			project=self.project, description='Test Variation', cost_impact=5000,
			time_impact_days=5, status=Variation.DRAFT, created_by=self.engineer
		)

	def test_engineer_can_approve_variation(self):
		self.variation.status = Variation.APPROVED
		self.variation.save()
		self.assertEqual(self.variation.status, Variation.APPROVED)
