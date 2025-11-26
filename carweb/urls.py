"""
URL configuration for carweb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from.import views



urlpatterns = [
    path('admin/', admin.site.urls),
    path('car/',views.home),
    path('temp/',views.temp),
    path('userlog/',views.userlog),
    path('checkuser/',views.checkuser),
    path('Shruti/',views.Shruti),
    path('userdata/',views.userdata),
    path('newcar/',views.newcar),   
    path('addcar/',views.addcar),
    path('SCar/',views.SCar),
    path('report/',views.showreport),
    path('searchc/',views.searchc),
    path('Customer1/',views.Customer1),
    path('Custsearch1/',views.Custsearch1),
    path('CarBMW/',views.CarBMW),
    path('Hyundai/',views.Hyundai),
    path('suzuki/',views.suzuki),
    path('skoda/',views.skoda),
    path('toyota/',views.toyota),
    path('tata/',views.tata),
    path('Volkswagen/',views.Volkswagen),
    path('honda/',views.honda),
    path('Custreg/',views.Custreg),
    path('addcust/',views.addcust),
    path('getcust/',views.getcust),
    path('cont/',views.cont),
    path('chevrolet/',views.chevrolet),
    path('ferrari/',views.ferrari),
    path('lambor/',views.lambor),
    path('audi/',views.Audi),
    path('infi/',views.infi),
    path('pors/',views.pors),
    path('log/',views.log),
    path('checklog/',views.checklog),
    path('register/',views.register),
    path('addreg/',views.addreg),
    path('modify/',views.modify),
    path('pricem/',views.pricem),
    path('modifyco/',views.modifyco),
    path('modifycont/',views.modifycont),
    path('book-testdrive/', views.book_testdrive)  
        
]
