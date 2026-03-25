from django.shortcuts import render
from .models import *

def create(request):
    if request.method=='POST':
        name1=request.POST.get('name')
        course1=request.POST.get('course')
        mark1=request.POST.get('mark')
        students.objects.all(name1="name",course1="course",mark1="mark")
    return render(request,"create.html")