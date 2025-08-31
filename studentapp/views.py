from django.shortcuts import render,redirect
from django.contrib.auth import logout
# Create your views here.
from onlinedance.models import mstdata
from adminapp.models import course, addbatch
import datetime
from . import models


# def sessioncheckuser_middleware(get_response):
#     def middleware(request):
#         if request.path=='/studenthome/' or request.path=='/studenthome/courselist2/' or request.path=='/studenthome/updatepro/' or request.path=='/studenthome/batchlist2/' or request.path=='/studenthome/batchbooking/':
#             if "emailid" not in request.session:
#                 response=redirect('/login')
#             else:
#                 response=get_response(request)
#         else:
#             response=get_response(request)
#         return response
#     return middleware

def sessioncheckuser_middleware(get_response):
    def middleware(request):
        if request.path=='/studenthome/' or request.path=="/studenthome/updatepro/" or request.path=="/studenthome/courselist/"or request.path=="/studenthome/batchbooking/":
            if "email" not in request.session:
                response=redirect('/login')
            else:
                response=get_response(request)
        else:
            response=get_response(request)
        return response
    return middleware
    
def studenthome(request):
   name=request.session.get('name')
   role=request.session.get('role')
   email=request.session.get('email')
   print(role)
   print(name)
   print(email)
   return render(request,"studenthome.html",{'name':name,'role':role, 'email':email})
    


def logout1(request):
    logout(request)
    return redirect('http://localhost:8080/')



def updateprofile(request):
   if request.method=="GET":
      email=request.session.get("email")
      res=mstdata.objects.filter(email=email)
      # return render(request,"updatepro.html",{'res':res})
      return render(request,"updatepro.html", {'res': res})

   else:
      userid=request.POST.get("userid")
      name=request.POST.get("name")
      mobile=request.POST.get("mob")
      password=request.POST.get("password")
      address=request.POST.get("address")
      city=request.POST.get("city")
      mstdata.objects.filter(userid=userid).update(name=name, mobile=mobile,password=password,address=address, city=city)
      return redirect("/studenthome/")



def batchlist1(request):
    res=addbatch.objects.filter(batchstatus=1)
    return render(request, "batchlist1.html",{'res':res})

def courselist(request):
    res=course.objects.all()
    return render(request, "courselist.html",{'res':res})


def batchbooking(request):
    if request.method=='GET':
    #for fecth batch id by url
      batchid=request.GET.get("batchid")
      print(batchid)
      result=addbatch.objects.filter(batchid=batchid)
      print(result)
      return render(request,"batchbooking.html",{'result':result})
    else:
        emailid=request.session.get("emailid")
        batchid=request.POST.get("batchid")
        x=datetime.datetime.now()
        admissiondate=x.strftime("%Y-%m-%d")
        result=models.admission1(batchid=batchid, admissiondate=admissiondate, emailid=emailid)
        result.save()
        return redirect("/studenthome/successform/")
    
def successform(request):
   
    return render(request, "successform.html")