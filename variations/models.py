from django.db import models
from projects.models import Project
from accounts.models import User

class Variation(models.Model):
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

	project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='variations')
	description = models.TextField()
	cost_impact = models.DecimalField(max_digits=12, decimal_places=2)
	time_impact_days = models.PositiveIntegerField(default=0)
	status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=DRAFT)
	created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_variations')
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Variation {self.id} ({self.project.name})"
