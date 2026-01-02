from django.db import models
from projects.models import Project
from claims.models import Claim
from accounts.models import User

def document_upload_path(instance, filename):
	if instance.claim:
		return f"documents/claims/{instance.claim.reference_number}/{filename}"
	return f"documents/projects/{instance.project.id}/{filename}"

class Document(models.Model):
	PDF = 'PDF'
	DOCX = 'DOCX'
	DOCUMENT_TYPE_CHOICES = [
		(PDF, 'PDF'),
		(DOCX, 'DOCX'),
	]

	project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='documents')
	claim = models.ForeignKey(Claim, on_delete=models.CASCADE, related_name='documents', blank=True, null=True)
	file = models.FileField(upload_to=document_upload_path)
	document_type = models.CharField(max_length=4, choices=DOCUMENT_TYPE_CHOICES)
	uploaded_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='uploaded_documents')
	uploaded_at = models.DateTimeField(auto_now_add=True)

	def clean(self):
		if self.file:
			ext = self.file.name.split('.')[-1].lower()
			if ext not in ['pdf', 'docx']:
				raise ValidationError('Only PDF and DOCX files are allowed.')

	def __str__(self):
		return f"Document {self.id} ({self.project.name})"
