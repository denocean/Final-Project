
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
	"""
	Custom User model for Construction Manager system.
	Adds a role field for role-based access control.
	"""
	ADMIN = 'ADMIN'
	PROJECT_MANAGER = 'PROJECT_MANAGER'
	CONTRACTOR = 'CONTRACTOR'
	ENGINEER = 'ENGINEER'

	ROLE_CHOICES = [
		(ADMIN, 'Admin'),
		(PROJECT_MANAGER, 'Project Manager'),
		(CONTRACTOR, 'Contractor'),
		(ENGINEER, 'Engineer'),
	]

	role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=CONTRACTOR)

	def __str__(self):
		return f"{self.username} ({self.role})"
