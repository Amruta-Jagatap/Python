from django.http import HttpResponse
from django.shortcuts import render

import datetime

def home(request):
    if request.method == 'POST' :
        name = request.POST['name']
        radio = request.POST.get('radio')
        check = request.POST.get('check')
        print(name)
        print(radio)
        print(check)

        if check is None : isActive=False
        else : isActive= True
    date = datetime.datetime.now()
    #isActive = True
    name ="Amruta"
    list_of_programs =[
        "WAP to check even or odd",
        "WAP program to check Prime no",
        "WAP to print all prime numbers from 1 to 100",
        "WAP to print pascals triangle"
    ]

    student ={
        'student_name' : "Amruta",
        'student_college' : "DYP",
        'student_city' : "Nippani"
    }

    data ={
        'date': date,
        'isActive': isActive,
        'name' : name,
        'list_of_programs' : list_of_programs,
        'student_data' :student
    }
    return render(request, "home.html", data)
def test(request):
    print("test function is called view")
   # return HttpResponse("<h1>HEllo this is index page</h1>")
    return render(request,"home.html",{})
def about(request):
    #return HttpResponse("<h1>This is about page</h1>")   
    return render(request,"about.html",{})

def services(request):
    #return HttpResponse("<h1>This is service page</h1>")       
    return render(request,"service.html",{})