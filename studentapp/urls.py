from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.studenthome),
    path('logout1/',views.logout1),
    path('updatepro/',views.updateprofile),
    path('batchlist1/',views.batchlist1),
    path('courselist/',views.courselist),
    path('batchbooking/',views.batchbooking),
    path('successform/',views.successform)
]
