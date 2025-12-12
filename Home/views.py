from django.shortcuts import render
from .forms import signupform
from.forms import loginform
from .models import signupModel

# Create your views here.
def signup(request):
    if request.method=="POST":
        formobj=signupform(request.POST)
        if formobj.is_valid():
            formobj.save()
    formobj=signupform()
    ob=signupModel.objects.all()[::-1]
    return render(request,'signup.html',{"form":formobj,"udata":ob})
def login(request):
    msg=""
    if request.method=="POST":
        formobj=loginform(request.POST)
        Email=formobj.data.get("Email")
        print(Email)
        Password=formobj.data.get("Password")
        try:
            signupModel.objects.get(Email=Email,Password=Password)
            msg="Success"
        except Exception:
            msg="Fail"
    formobj=loginform()
    return render(request,"login.html",{'form':formobj,"msg":msg})
