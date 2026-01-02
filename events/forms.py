from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['project', 'title', 'description', 'date_occurred', 'delay_days', 'responsible_party']
        widgets = {
            'date_occurred': forms.DateInput(attrs={'type': 'date'}),
        }
