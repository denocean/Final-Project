from django.db import models
from projects.models import Project
from events.models import Event
from variations.models import Variation
from accounts.models import User
from django.core.exceptions import ValidationError

class Claim(models.Model):
	DRAFT = 'Draft'
	SUBMITTED = 'Submitted'
	APPROVED = 'Approved'
	REJECTED = 'Rejected'
	STATUS_CHOICES = [
		(DRAFT, 'Draft'),
		(SUBMITTED, 'Submitted'),
		(APPROVED, 'Approved'),
		(REJECTED, 'Rejected'),
	]

	project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='claims')
	events = models.ManyToManyField(Event, related_name='claims')
	variations = models.ManyToManyField(Variation, related_name='claims', blank=True)
	reference_number = models.CharField(max_length=20, unique=True, editable=False)
	claimed_cost = models.DecimalField(max_digits=12, decimal_places=2)
	claimed_time_days = models.PositiveIntegerField(default=0)
	status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=DRAFT)
	created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_claims')
	created_at = models.DateTimeField(auto_now_add=True)

	def save(self, *args, **kwargs):
		if not self.reference_number:
			self.reference_number = self.generate_reference_number()
		self.claimed_time_days = self.calculate_claimed_time_days()
		super().save(*args, **kwargs)

	def generate_reference_number(self):
		return f"CLM-{self.project.id}-{self.created_by.id}-{Claim.objects.count()+1}"

	def calculate_claimed_time_days(self):
		return sum(event.delay_days for event in self.events.all())

	def clean(self):
		if self.events.count() == 0:
			raise ValidationError('A claim must be linked to at least one event.')

	def __str__(self):
		return f"Claim {self.reference_number} ({self.project.name})"
