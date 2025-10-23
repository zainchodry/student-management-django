from django.shortcuts import render, redirect, get_object_or_404
from . forms import *
from . models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from accounts.models import User




@login_required
def home(request):
    return render(request, "index.html")


@login_required
def view_employee(request):
    students = Student.objects.all()
    return render(request, "view.html", {'students': students})


@login_required
def add_employee(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully!")
            return redirect('oscar:view_employee')
        else:
            messages.error(request, "Error adding student. Please check the form.")
    else:
        form = StudentForm()
    return render(request, "add.html", {'form': form})


@login_required
def delete_Employee(request):
    students = Student.objects.all()
    return render(request, "delete.html", {'students': students})



@login_required
def delete(request, id):
    student = get_object_or_404(Student, pk=id)
    if student:
        student.delete()
        messages.success(request, "Student deleted successfully!")
    else:
        messages.error(request, "Student not found.")
    return redirect('oscar:delete_employee')



@login_required
def filter_employee(request):
    if request.method == 'POST':
        name = request.POST['name']
        departmen = request.POST['department']
        learning = request.POST['learning']

        students = Student.objects.all()

        if name:
            students = students.filter(
                Q(firstname__icontains=name) | Q(lastname__icontains=name)
            )
        if departmen:
            students = students.filter(department__name__icontains=departmen)
        if learning:
            students = students.filter(learnings__name__icontains=learning).distinct()

        return render(request, "view.html", {'students': students})
    else:
        return render(request, "filter.html")
    