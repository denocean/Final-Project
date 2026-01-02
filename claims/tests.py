from django.test import TestCase
from accounts.models import User
from projects.models import Project
from events.models import Event
from variations.models import Variation
from .models import Claim
from django.core.exceptions import ValidationError

class ClaimModelTest(TestCase):
	def setUp(self):
		self.contractor = User.objects.create_user(username='contractor', password='pass', role=User.CONTRACTOR)
		self.project = Project.objects.create(
			name='Test Project', employer='Test Employer', contract_type=Project.NEC4,
			start_date='2026-01-01', end_date='2026-12-31', budget=1000000, created_by=self.contractor
		)
		self.event = Event.objects.create(
			project=self.project, title='Delay', description='Test', date_occurred='2026-01-02',
			delay_days=3, responsible_party='Contractor', created_by=self.contractor
		)
		self.variation = Variation.objects.create(
			project=self.project, description='Test Variation', cost_impact=5000,
			time_impact_days=5, status=Variation.APPROVED, created_by=self.contractor
		)

	def test_claim_reference_number_auto(self):
		claim = Claim.objects.create(
			project=self.project, claimed_cost=10000, created_by=self.contractor
		)
		claim.events.add(self.event)
		claim.variations.add(self.variation)
		claim.save()
		self.assertTrue(claim.reference_number.startswith('CLM-'))

	def test_claimed_time_days_calculation(self):
		claim = Claim.objects.create(
			project=self.project, claimed_cost=10000, created_by=self.contractor
		)
		claim.events.add(self.event)
		claim.save()
		self.assertEqual(claim.claimed_time_days, 3)

	def test_claim_requires_event(self):
		claim = Claim.objects.create(
			project=self.project, claimed_cost=10000, created_by=self.contractor
		)
		with self.assertRaises(ValidationError):
			claim.clean()
