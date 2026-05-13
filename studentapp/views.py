from django.shortcuts import render, redirect
from .models import Student
# Create your views here.
def home(request):
    students = Student.objects.all()
    return render(request, 'studentapp/home.html', {'students': students})


#insert data
def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        course = request.POST['course']
        Student.objects.create(
            name=name, 
            email=email, 
            course=course
        )
        return redirect('home')
    return render(request, 'studentapp/add_student.html')

#update data
def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.save()
        return redirect('home')
    return render(request, 'studentapp/update_student.html', {'student': student})

#delete data
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('home')
