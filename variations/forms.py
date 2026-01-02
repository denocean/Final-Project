from django import forms
from .models import Variation

class VariationForm(forms.ModelForm):
    class Meta:
        model = Variation
        fields = ['project', 'description', 'cost_impact', 'time_impact_days', 'status']
