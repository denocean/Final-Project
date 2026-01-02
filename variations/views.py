from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Variation
from .forms import VariationForm

class VariationListView(LoginRequiredMixin, ListView):
	model = Variation
	template_name = 'variations/variation_list.html'
	context_object_name = 'variations'

class VariationDetailView(LoginRequiredMixin, DetailView):
	model = Variation
	template_name = 'variations/variation_detail.html'

class VariationCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
	model = Variation
	form_class = VariationForm
	template_name = 'variations/variation_form.html'
	success_url = reverse_lazy('variation-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER', 'ENGINEER']

	def form_valid(self, form):
		form.instance.created_by = self.request.user
		return super().form_valid(form)

class VariationUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
	model = Variation
	form_class = VariationForm
	template_name = 'variations/variation_form.html'
	success_url = reverse_lazy('variation-list')

	def test_func(self):
		# Only Engineers can approve/reject
		if self.request.method == 'POST' and 'status' in self.request.POST:
			return self.request.user.role == 'ENGINEER'
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER', 'ENGINEER']

class VariationDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
	model = Variation
	template_name = 'variations/variation_confirm_delete.html'
	success_url = reverse_lazy('variation-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER']
