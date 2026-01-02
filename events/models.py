from django.db import models
from projects.models import Project
from accounts.models import User

class Event(models.Model):
	project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='events')
	title = models.CharField(max_length=255)
	description = models.TextField()
	date_occurred = models.DateField()
	delay_days = models.PositiveIntegerField(default=0)
	responsible_party = models.CharField(max_length=255)
	created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_events')
	created_at = models.DateTimeField(auto_now_add=True)

	def clean(self):
		if self.delay_days < 0:
			raise ValidationError({'delay_days': 'Delay days must be non-negative.'})

	def __str__(self):
		return f"{self.title} ({self.project.name})"
