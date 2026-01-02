from django import forms
from .models import Claim

class ClaimForm(forms.ModelForm):
    class Meta:
        model = Claim
        fields = ['project', 'events', 'variations', 'claimed_cost']
        widgets = {
            'events': forms.CheckboxSelectMultiple,
            'variations': forms.CheckboxSelectMultiple,
        }
