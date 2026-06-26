from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={'type':'date'}, format='%Y-%m-%d')
    )

    class Meta:
        model = Patient
        fields = '__all__'
