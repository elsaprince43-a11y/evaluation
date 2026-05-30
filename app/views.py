from django.shortcuts import redirect, render

from app.forms import StudentForm
from app.models import Student


# Create your views here.

def student_add(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('stdview')
    return render(request, 'student_add.html', {'form': form})

def student_view(request):
    data = Student.objects.all()
    return render(request, 'student_view.html', {'data': data})


def student_delete(request,id):
    obj = Student.objects.get(id=id)
    obj.delete()
    return redirect('stdview')


def student_update(request,id):
    obj = Student.objects.get(id=id)
    form = StudentForm(instance=obj)
    if request.method == 'POST':
        form_data = StudentForm(request.POST,request.FILES,instance=obj)
        if form_data.is_valid():
            form_data.save()
            return redirect("stdview")
    return render(request, 'student_update.html', {'form': form})

