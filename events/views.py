from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Event
from .forms import EventForm

class EventListView(LoginRequiredMixin, ListView):
	model = Event
	template_name = 'events/event_list.html'
	context_object_name = 'events'

class EventDetailView(LoginRequiredMixin, DetailView):
	model = Event
	template_name = 'events/event_detail.html'

class EventCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
	model = Event
	form_class = EventForm
	template_name = 'events/event_form.html'
	success_url = reverse_lazy('event-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER', 'ENGINEER']

	def form_valid(self, form):
		form.instance.created_by = self.request.user
		return super().form_valid(form)

class EventUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
	model = Event
	form_class = EventForm
	template_name = 'events/event_form.html'
	success_url = reverse_lazy('event-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER', 'ENGINEER']

class EventDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
	model = Event
	template_name = 'events/event_confirm_delete.html'
	success_url = reverse_lazy('event-list')

	def test_func(self):
		return self.request.user.role in ['ADMIN', 'PROJECT_MANAGER', 'ENGINEER']
