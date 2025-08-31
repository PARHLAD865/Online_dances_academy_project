from django.shortcuts import render, get_list_or_404, redirect
from . import models
from django.contrib import messages
from django.template.loader import get_template #Ye Django ka ek function hai jo HTML template ko load karne ke liye use hota hai.
#Example:
# get_template('template_name.html') ek specified HTML template ko load karta hai.
# Isko render(context_dict) method ke saath use karke, hum template me dynamic data inject kar sakte hain.

from django.http import HttpResponse

# from django.http import HttpResponse
# Kya hai?
# Ye Django ka ek class hai jo HTTP response generate karne ke liye use hota hai.

# Kaam kya karta hai?

# Ye user ko response bhejne ke liye kaam aata hai, jaise ki HTML page, JSON data, ya file download response dena.
# HttpResponse(content, content_type='application/pdf') ka use hum PDF ya koi aur file type bhejne ke liye karte hain.

from xhtml2pdf import pisa 

#Example:
# 3️ from xhtml2pdf import pisa
# Kya hai?
# Ye ek third-party Python library ka function hai jo HTML content ko PDF me convert karta hai.

# Kaam kya karta hai?

# pisa.CreatePDF(html_content, dest=response)
# Ye function HTML ko PDF me badal deta hai aur response ke andar likh deta hai.

from django.contrib.auth import logout # logout karne ke liye logout function import kar hai 
from onlinedance.models import mstdata


def sessioncheckadmin_middleware(get_response):
    def middleware(request):
        if request.path=='/adminhome/' or  request.path=='/adminhome/studentadd/' or request.path=='/adminhome/updatestudent/' or request.path=='/adminhome/instructorpage/' or request.path=='/adminhome/activestudent/' or request.path=='/adminhome/totalstudent/' or request.path=='/adminhome/addcourse/' or request.path=='/adminhome/editcourse1/' or request.path=='/adminhome/addbatch/' or request.path=='/adminhome/printcourse/':
            if "email" not in request.session:
                response=redirect("/login")
            else:
                response=get_response(request)
        else:
            response=get_response(request)
        return response
    return middleware


# # Create your views here.
def admin(request):
   name=request.session.get('name')
   role=request.session.get('role')
   email=request.session.get('email')
   print(role)
   print(name)
   print(email)
   return render(request,"adminhome.html",{'name':name,'role':role, 'email':email})

    

def addcourse(request):

   if request.method=="POST":
        categorg=request.POST.get("categorg")
        course=request.POST.get("coursename")
        duration=request.POST.get("duration")
        fees=request.POST.get("fees")
        Coursedetails=request.POST.get("Coursedetails")
        res=models.course(categorg=categorg, coursename=course, duration=duration, fees=fees, Coursedetails=Coursedetails)
        res.save()
        return render(request,"addcourse.html",{"msg":"record saved"})
   else:
        return render(request,"addcourse.html")



def printcourse(request):
     res=models.course.objects.all()
     return render(request,'printcourse.html',{"res":res})




def updatestudent(request):
    if request.method=="GET":
       res = mstdata.objects.all()
       return render(request,'updatestudent.html',{'res':res})
  
 
def studentupdate(request):
        if request.method=="GET":
         userid=request.GET.get("userid")
         res=mstdata.objects.filter(userid=userid)
         print(res)
         return render(request,'studentupdate.html',{'res':res})
        else:
            userid=request.POST.get("userid")
            name=request.POST.get("name")
            mobile=request.POST.get("mobile")
            email=request.POST.get("email")
            password=request.POST.get("password")
            address=request.POST.get("address")
            city=request.POST.get("city")
            mstdata.objects.filter(userid=userid).update(name=name,mobile=mobile,email=email,password=password,address=address,city=city)
            return redirect("/adminhome/updatestudent/",)




def activestudent(request):
    if request.method=="GET":
       res = mstdata.objects.all()
       return render(request,'activestudent.html',{'res':res})         


def totalstudent(request):
    if request.method=="GET":
       res = mstdata.objects.all()
       return render(request,'totalstudent.html',{'res':res}) 
    


def addbatch(request):
    if request.method=="GET":
         result=models.course.objects.all()
         return render(request,'addbatch.html',{'result':result,'msg':''})
    else:
        courseid=request.POST.get("courseid")
        batchtitle=request.POST.get("batchtitle")
        startdate=request.POST.get("startdate")
        batchtiming=request.POST.get('batchtiming')
        Instructorname=request.POST.get("Instructorname")

        obj=models.addbatch(courseid_id=courseid, batchtitle=batchtitle,batchtiming=batchtiming, startdate=startdate, Instructorname=Instructorname)
        obj.save()
        return render(request,'addbatch.html',{'result':'','msg':'record saved'})
     
    

def batchlist(request):
    res=models.addbatch.objects.filter(batchstatus=1)
    return render(request,'batchlist.html',{'res':res})


def render_to_pdf(template_src, context_dict={}):
    template = get_template(template_src) #Ye diya gaya HTML template fetch karta hai
    html = template.render(context_dict) #Template ko diye gaye data (context dictionary) ke saath render karta hai.
    response = HttpResponse(content_type='application/pdf') #Ek HTTP response create karta hai jo PDF format me hota hai.
    response['Content-Disposition'] = 'attachment; filename="courses.pdf"' #Response me set karta hai ki ye PDF ek attachment ki tarah download ho.
    pisa_status = pisa.CreatePDF(html, dest=response) #HTML content ko PDF me convert karta hai aur response me likhta hai.
    if pisa_status.err: #Agar PDF generate karne me koi error aaye to ek error message return karta hai.
        return HttpResponse('Error while generating PDF')
    return response # Agar sab sahi ho, to PDF return karta hai jo user download kar sakta hai.


# Function to Fetch Courses and Generate PDF
def generate_course_pdf(request):
    courses = models.course.objects.all()#Database se sare courses ki list nikalta hai.
    return render_to_pdf('download.html', {'courses': courses})#function ko call karta hai jo download.html template me courses ka data bhejkar PDF bana deta hai.




def logout1(request):
    logout(request)
    return redirect("http://localhost:8000/")


def update(request):
    print("edit form called")
    return render(request,"updatecourse.html")


from .models import PDFUpload  
from .forms import PDFUploadForm 

def upload_pdf(request):
    if request.method == 'POST':
        form = PDFUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # return HttpResponse("PDF uploaded successfully")
            messages.success(request, "PDF uploaded successfully!")
          
    else:
        form = PDFUploadForm()
    return render(request, 'upload_pdf.html', {'form': form})

def pdf_list(request):
    pdfs = PDFUpload.objects.all()  
    return render(request, 'pdf_list.html', {'pdfs': pdfs})



def editpdf(request):
    if request.method=="GET":
        courseid=request.GET.get("courseid")
         #select * from couser where courseid= courseid



def editcourse(request):
     res=models.course.objects.all()
     return render(request,'editcourse1.html',{"res":res})


def edit_course(request):
    if request.method=="GET":
       courseid=request.GET.get("courseid")
       res=models.course.objects.filter(courseid=courseid)
       return render(request,'edit_course.html',{'res':res})
    else:
       courseid=request.POST.get("courseid")
       categorg=request.POST.get("categorg")
       coursename=request.POST.get("coursename")
       duration=request.POST.get("duration")
       fees=request.POST.get('fees')
       Coursedetails=request.POST.get('Coursedetails')
       models.course.objects.filter(courseid=courseid).update(categorg=categorg, coursename=coursename, duration=duration, fees=fees, Coursedetails=Coursedetails)
       return redirect("/adminhome/printcourse/")





def studentadd(request):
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
        try:
           obj=mstdata(name=name, mobile=mobile, email=email, password=password, gender=gender, dob=dob, address=address, city=city,role=role)
           obj.save()
           return render(request,"login.html")
        except Exception as a:
            print(a)
            return render(request,"studentadd.html",{"output":"Duplicate not Allow!"})

    else:
        return render(request,"studentadd.html")
    



def manage_instructor(request):
    if request.method=='POST':
        name=request.POST.get("name")
        moblie=request.POST.get("moblie")
        email=request.POST.get("email")
        specialization=request.POST.get("specialization")
        experience=request.POST.get("experience")
        address=request.POST.get("address")
        obj=models.instructor(name=name, moblie=moblie, email=email, specialization=specialization, experience=experience,address=address)
        obj.save()
        return render(request,'manage_instructor.html',{'msg':"record saved"})
    else:
        return render(request,'manage_instructor.html')

   