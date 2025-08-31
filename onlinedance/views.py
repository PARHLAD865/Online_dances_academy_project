from django.shortcuts import render,redirect
from . import models
from django.http import HttpResponse
from . import emailAPI
from django.db.models import Q
def home(request):
     return render(request,"masterpage.html")


def register(request):
    if request.method=="POST":
        name=request.POST.get("name")
        mobile=request.POST.get("mobile")
        email=request.POST.get("email")
        password=request.POST.get("password")
        gender=request.POST.get("gender")
        dob=request.POST.get("dob")
        address=request.POST.get("address")
        city=request.POST.get("city")
        role="student"
         # Check if email or mobile already exists
        if models.mstdata.objects.filter(Q(mobile=mobile)).exists():
            return render(request, "register.html", {"out": "Mobile already registered!"})
        if models.mstdata.objects.filter(Q(email=email)).exists():
            return render(request, "register.html", {"output": "Email already registered!"})
        
       
        try:
           obj=models.mstdata(name=name, mobile=mobile, email=email, password=password, gender=gender, dob=dob, address=address, city=city,role=role)
           obj.save()
           emailAPI.sendMail(email,password)
           return render(request,"login.html")
        except Exception as a:
            print(a)
            return render(request,"register.html",{"output":"Duplicate not Allow!"})
    else:
        return render(request,"register.html")


def emailtesting(request):
    from.import emailAPItesting
    email="batchphp930@gmail.com"
    password="ekta123"
    res=emailAPItesting.sendmail(email,password)
    return HttpResponse(res)



def login(request):
     if request.method=="GET":
      if request.COOKIES.get('email') is not None:
          email=request.COOKIES["email"]
          password=request.COOKIES["pwd"]
          return render (request,"login.html",{'email':email,'pwd':password})
      return render(request,"login.html")
     else:
         email=request.POST.get('email')
         password=request.POST.get("password")
         check=request.POST.get("check")
         result=models.mstdata.objects.filter(email=email, password=password)
         print(type(result))
         if(len(result)>0):
             role=result[0].role
             name=result[0].name
             print("role=",role)
             print("name='",name)
             request.session['role']=role
             request.session['email']=email
             request.session['name']=name


             # for create cookie
             if check:
                if role=='admin':
                     response= redirect("/adminhome/")
                else:
                    response= redirect("/studenthome/")
                response.set_cookie('email',email)
                response.set_cookie('pwd',password)
                return response


             if(role=="student"):
                 return redirect('/studenthome/')
             else:
                return redirect("/adminhome/")
             return render(request,"login.html")
         else:
             print("invalid")
             return render(request,"login.html",{"output":"Invalid email or password"})


def course(request):
    if request.method=="GET":
        return  render(request,"addcourse.html")
    else:
        return  render(request,"addcourse.html")
   
         