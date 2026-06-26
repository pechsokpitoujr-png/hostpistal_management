from django import forms
from .models import Doctor

class DoctorForm(forms.ModelForm):
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={'type':'date'}, format='%Y-%m-%d')
    )

    class Meta:
        model = Doctor
        fields = '__all__'