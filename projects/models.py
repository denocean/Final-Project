from django.db import models
from accounts.models import User

class Project(models.Model):
	NEC4 = 'NEC4'
	FIDIC = 'FIDIC'
	JBCC = 'JBCC'
	CONTRACT_TYPE_CHOICES = [
		(NEC4, 'NEC4'),
		(FIDIC, 'FIDIC'),
		(JBCC, 'JBCC'),
	]

	name = models.CharField(max_length=255)
	employer = models.CharField(max_length=255)
	contract_type = models.CharField(max_length=10, choices=CONTRACT_TYPE_CHOICES)
	start_date = models.DateField()
	end_date = models.DateField()
	budget = models.DecimalField(max_digits=12, decimal_places=2)
	created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_projects')
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def total_delay_days(self):
		return self.events.aggregate(total=models.Sum('delay_days'))['total'] or 0

	def __str__(self):
		return self.name
