from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, DeleteView
from .models import Document
from .forms import DocumentForm

class DocumentListView(LoginRequiredMixin, ListView):
	model = Document
	template_name = 'documents/document_list.html'
	context_object_name = 'documents'

class DocumentDetailView(LoginRequiredMixin, DetailView):
	model = Document
	template_name = 'documents/document_detail.html'

class DocumentUploadView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
	model = Document
	form_class = DocumentForm
	template_name = 'documents/document_form.html'
	success_url = reverse_lazy('document-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER', 'ENGINEER', 'CONTRACTOR']

	def form_valid(self, form):
		form.instance.uploaded_by = self.request.user
		return super().form_valid(form)

class DocumentDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
	model = Document
	template_name = 'documents/document_confirm_delete.html'
	success_url = reverse_lazy('document-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER']
