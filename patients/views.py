from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Patient
from .forms import PatientForm

@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request,'patients/patient_list.html',{'patients':patients})

@login_required
def patient_create(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('patients:patient_list')
    return render(request,'patients/patient_form.html',{'form':form,'title':'Add Patient'})

@login_required
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    form = PatientForm(request.POST or None, instance=patient)
    if form.is_valid():
        form.save()
        return redirect('patients:patient_list')
    return render(request,'patients/patient_form.html',{'form':form,'title':'Edit Patient'})

@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        return redirect('patients:patient_list')
    return render(request,'patients/patient_delete.html',{'patient':patient})
