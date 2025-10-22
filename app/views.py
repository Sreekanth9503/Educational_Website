from django.shortcuts import render,redirect
from app.forms import *
from app.models import *

def homeview(request):
    return render(request,"app/home.html")

def aboutview(request):
    return render(request,"app/about.html")

def VIIIclassview(request):
    return render(request,"app/VIIIclass.html")

def IXclassview(request):
    return render(request,"app/IXclass.html")

def Xclassview(request):
    return render(request,"app/Xclass.html")

def imagesview(request):
    return render(request,"app/images.html")

def videosview(request):
    return render(request,"app/videos.html")

def parent_registrationview(request):
    if request.method == 'POST':
        form = Parent_regForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success') 
    else:
        form = Parent_regForm()
    return render(request, "app/parent.html", {"f": form})
    

def latest_newsview(request):
    return render(request,"app/news.html")

def contactview(request):
    if request.method == 'POST':
        form = Student_regForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success') 
    else:
        form = Student_regForm()
    return render(request, 'app/contact.html', {'fo': form})
def successview(request):
    return render(request,"app/success.html")

def tableview(request):
    parents = Parent_reg.objects.all()
    students = Student_reg.objects.all()
    return render(request, 'app/table.html', {
        'p': parents,
        's': students
    })