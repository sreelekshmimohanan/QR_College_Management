"""college URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views
from django.conf.urls import url
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.first),
    path('index',views.index),
    path('staffregister',views.staffregister),
    path('addstaff',views.addstaff),
    path('studregister',views.studregister),
    path('addstud',views.addstud),
    path('login/',views.login),
    path('logout/',views.logout),
    path('login/addlogin',views.addlogin),
    path('canteendetail',views.canteendetail),
    path('addcanteendetail',views.addcanteendetail),
    path('storedetail',views.storedetail),
    path('addstoredetail',views.addstoredetail),
    path('students',views.students),
    path('staff_students',views.staff_students),
    path('fee/<int:id>/', views.fee, name='fee'),
    path('fee/<int:id>/addfee', views.addfee, name='addfee'),

    path('library/<int:id>/', views.library, name='library'),
    path('library/<int:id>/addlibrary', views.addlibrary, name='addlibrary'),

    path('attendence/<int:id>/', views.attendence, name='attendence'),
    path('attendence/<int:id>/addattendence', views.addattendence, name='addattendence'),

    path('view_cnateendetails',views.view_cnateendetails),
    path('view_storedetails',views.view_storedetails),
    path('view_feedetails',views.view_feedetails),
    path('view_librarydetails',views.view_librarydetails),

    path('qrgenerate/<int:id>/', views.qrgenerate, name='qrgenerate'),
    path('updatecanteen/<int:id>', views.updatecanteen, name='updatecanteen'),
    path('updatecanteen/updatecanteendetails/<int:id>', views.updatecanteendetails),

    path('store_qrgenerate/<int:id>/', views.store_qrgenerate, name='store_qrgenerate'),
    path('updatestore/<int:id>', views.updatestore, name='updatestore'),
    path('updatestore/updatestoredetails/<int:id>', views.updatestoredetails),

    path('fee_qrgenerate/<int:id>/', views.fee_qrgenerate, name='fee_qrgenerate'),
    path('updatefee/<int:id>', views.updatefee, name='updatefee'),
    path('updatefee/updatefeedetails/<int:id>', views.updatefeedetails),

    path('lib_qrgenerate/<int:id>/', views.lib_qrgenerate, name='lib_qrgenerate'),
    path('updatelib/<int:id>', views.updatelib, name='updatelib'),
    path('updatelib/updatelibdetails/<int:id>', views.updatelibdetails),

    path('view_feedetails_student',views.view_feedetails_student),
    path('view_attendence_student',views.view_attendence_student),
    path('view_libdetails_student',views.view_libdetails_student),
    path('view_canteendetails_student',views.view_canteendetails_student),
    path('view_storedetails_student',views.view_storedetails_student),

    path('payfee/<int:id>', views.payfee, name='payfee'),
    path('payfee/addpayment', views.addpayment, name='addpayment'),
    
    path('marks/<int:id>', views.marks, name='marks'),
    path('marks/addmark', views.addmark, name='addmark'),

    path('view_markdetails',views.view_markdetails),
    path('mark_qrgenerate/<int:id>/', views.mark_qrgenerate, name='mark_qrgenerate'),
    path('view_markdetails_student',views.view_markdetails_student),



    path('admin/', admin.site.urls),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
