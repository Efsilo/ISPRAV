from django.shortcuts import render
from .models import Student

def students_view(request):
    students = Student.objects.all().prefetch_related('teachers')
    return render(request, 'school/students_list.html', {'students': students})
