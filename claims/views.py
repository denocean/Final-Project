from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Claim
from .forms import ClaimForm

class ClaimListView(LoginRequiredMixin, ListView):
	model = Claim
	template_name = 'claims/claim_list.html'
	context_object_name = 'claims'

class ClaimDetailView(LoginRequiredMixin, DetailView):
	model = Claim
	template_name = 'claims/claim_detail.html'

class ClaimCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
	model = Claim
	form_class = ClaimForm
	template_name = 'claims/claim_form.html'
	success_url = reverse_lazy('claim-list')

	def test_func(self):
		return self.request.user.role == 'CONTRACTOR'

	def form_valid(self, form):
		form.instance.created_by = self.request.user
		return super().form_valid(form)

class ClaimUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
	model = Claim
	form_class = ClaimForm
	template_name = 'claims/claim_form.html'
	success_url = reverse_lazy('claim-list')

	def test_func(self):
		# Only Engineers can approve/reject
		if self.request.method == 'POST' and 'status' in self.request.POST:
			return self.request.user.role == 'ENGINEER'
		return self.request.user.role == 'CONTRACTOR'

class ClaimDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
	model = Claim
	template_name = 'claims/claim_confirm_delete.html'
	success_url = reverse_lazy('claim-list')

	def test_func(self):
		return self.request.user.role == 'CONTRACTOR'
