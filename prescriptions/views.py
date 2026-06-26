from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Prescription
from .forms import PrescriptionForm

@login_required
def prescription_list(request):
    prescriptions = Prescription.objects.all()

    return render(
        request,
        'prescriptions/prescription_list.html',
        {'prescriptions': prescriptions}
    )

@login_required
def prescription_add(request):
    if request.method == 'POST':
        form = PrescriptionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('prescriptions:prescription_list')

    else:
        form = PrescriptionForm()

    return render(
        request,
        'prescriptions/form.html',
        {'form': form}
    )

@login_required
def prescription_edit(request, pk):
    prescription = get_object_or_404(Prescription, pk=pk)

    if request.method == 'POST':
        form = PrescriptionForm(
            request.POST,
            instance=prescription
        )

        if form.is_valid():
            form.save()
            return redirect('prescriptions:prescription_list')

    else:
        form = PrescriptionForm(instance=prescription)

    return render(
        request,
        'prescriptions/form.html',
        {
            'form': form,
            'prescription': prescription
        }
    )

@login_required
def prescription_delete(request, pk):
    prescription = get_object_or_404(
        Prescription,
        pk=pk
    )

    if request.method == 'POST':
        prescription.delete()
        return redirect('prescriptions:prescription_list')

    return render(
        request,
        'prescriptions/delete.html',
        {'prescription': prescription}
    )