from django import forms
from .models import Prescription
from patients.models import Patient

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['patient'].queryset = Patient.objects.all()
        self.fields['patient'].label_from_instance = lambda obj: f"{obj.first_name} {obj.last_name}"
