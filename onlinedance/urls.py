
from django.contrib import admin
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static
from adminapp.views import upload_pdf 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('register/',views.register),
    path('login/',views.login),
    path('adminhome/',include('adminapp.urls')),
    path('upload_pdf/', upload_pdf, name='upload_pdf'),
    path('studenthome/',include('studentapp.urls')),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)