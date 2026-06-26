from django import forms
from . models import Appointment

class AppointmentForm(forms.ModelForm):
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'type':'date'}, format='%Y-%m-%d')
    )
    
    class Meta:
        model = Appointment
        fields = '__all__'