from django.shortcuts import render, redirect
from .models import Student

def index(request):
    students = Student.objects.all()
    return render(request, 'students/index.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            email=request.POST['email']
        )
        return redirect('/')
    return render(request, 'students/add_student.html')

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')
