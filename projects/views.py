from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Project
from .forms import ProjectForm

class ProjectListView(LoginRequiredMixin, ListView):
	model = Project
	template_name = 'projects/project_list.html'
	context_object_name = 'projects'

class ProjectDetailView(LoginRequiredMixin, DetailView):
	model = Project
	template_name = 'projects/project_detail.html'

class ProjectCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
	model = Project
	form_class = ProjectForm
	template_name = 'projects/project_form.html'
	success_url = reverse_lazy('project-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER']

	def form_valid(self, form):
		form.instance.created_by = self.request.user
		return super().form_valid(form)

class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
	model = Project
	form_class = ProjectForm
	template_name = 'projects/project_form.html'
	success_url = reverse_lazy('project-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER']

class ProjectDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
	model = Project
	template_name = 'projects/project_confirm_delete.html'
	success_url = reverse_lazy('project-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER']
