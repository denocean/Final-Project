from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from projects.models import Project
from claims.models import Claim

class DashboardView(LoginRequiredMixin, TemplateView):
	template_name = 'dashboard/dashboard.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context['active_projects_count'] = Project.objects.count()
		context['delay_days_per_project'] = {p.name: p.total_delay_days() for p in Project.objects.all()}
		context['claims_by_status'] = Claim.objects.values('status').annotate(count=models.Count('id'))
		context['approved_claims'] = Claim.objects.filter(status=Claim.APPROVED).count()
		context['pending_claims'] = Claim.objects.filter(status=Claim.SUBMITTED).count()
		return context
