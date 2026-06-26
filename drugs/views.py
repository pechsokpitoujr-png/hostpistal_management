from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Drug
from .forms import DrugForm

# Create your views here.
@login_required
def drug_list(request):
    drugs = Drug.objects.all()
    return render(request, 'drugs/drug_list.html', {'drugs': drugs})

@login_required
def drug_add(request):
    if request.method == 'POST':
        form = DrugForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('drugs:drug_list')
    else:
        form = DrugForm()
    return render(request, 'drugs/form.html', {'form': form})

@login_required
def drug_edit(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        form = DrugForm(request.POST, instance=drug)
        if form.is_valid():
            form.save()
            return redirect('drugs:drug_list')
    else:
        form = DrugForm(instance=drug)
    return render(request, 'drugs/form.html', {'form': form})

@login_required
def drug_delete(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        drug.delete()
        return redirect('drugs:drug_list')
    return render(request, 'drugs/delete.html', {'drug': drug})