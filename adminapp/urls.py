from django.contrib import admin
from django.urls import path
from . import views  # Ensure views is imported
from.views import upload_pdf, pdf_list
urlpatterns = [
    path('', views.admin),
    path('addcourse/', views.addcourse, name='addcourse'),
    path('printcourse/', views.printcourse, name='printcourse'),
    path('editcourse1/', views.editcourse, name='editcourse1'),
    path('addbatch/', views.addbatch, name='addbatch'),
    path('batchlist/', views.batchlist, name='batchlist'),
    path('printcourse/download/', views.generate_course_pdf, name='printcourse_download'),  # ✅ Fixed this line
    path('upload_pdf/', upload_pdf, name='upload_pdf'),
    path('pdfs/',pdf_list, name='pdf_list'),
    path('logout1/',views.logout1),
    path('edit_course/',views.edit_course),
    path('studentadd/',views.studentadd),
    path('studentupdate/', views.studentupdate, name='studentupdate'),
    path('updatestudent/', views.updatestudent),
    path('activestudent/', views.updatestudent),
    path('totalstudent/', views.totalstudent),
    path('instructorpage/',views.manage_instructor),
]


# from django.contrib import admin
# from django.urls import path
# from .views import generate_course_pdf
# from . import views

# urlpatterns = [
#     path('',views.admin),
#     path('addcourse/',views.addcourse),
#     path('printcourse/',views.printcourse),
#     path('addbatch/',views.addbatch),
#     path('batchlist/',views.batchlist),
#     path('adminhome/printcourse/download/', views.generate_course_pdf, name='printcourse_download'),




#     # path('adminhome/printcourse/download/', views.generate_course_pdf, name='download'),


#     # path('download/',generate_course_pdf, name='generate_course_pdf'),

#     # path('download-course-pdf/', generate_course_pdf, name='generate_course_pdf'),
# ]


