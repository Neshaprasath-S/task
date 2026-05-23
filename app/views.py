from urllib import request

from django.shortcuts import render

# Create your views here.

from . import forms
from django.shortcuts import redirect ,render
from django.contrib.auth import authenticate , login as auth_login , logout as auth_logout


def Loginpage(request):
    if request.method=="POST":
        form=forms.LoginForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user=authenticate(username=username , password=password)
            if user is not None:
                auth_login(request,user)
                return redirect("app:result")      
    else:
        form=forms.LoginForm()
    return render(request, "login.html" ,context={"form":form})

def resultpage(request):
    try:
        student=request.user.student
        marks=student.mark_set.all()
        result="Pass"
        name=student.student_name
        rollno=student.student_RollNO
        for mark in marks:
            if mark.subject_mark<35:
                result= "Fail"
        return render(request, "result.html", context={"marks":marks ,"name":name , "rollno":rollno , "result":result})
    except:
        return redirect("app:login")

   
        


