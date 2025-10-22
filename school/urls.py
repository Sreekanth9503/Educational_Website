"""
URL configuration for school project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app import views

urlpatterns = [
    path('admin/', admin.site.urls ),
    path('home/', views.homeview, name="home"),
    path('about/', views.aboutview, name="about"),
    path('VIIIclass/', views.VIIIclassview, name="VIIIclass"),
    path('IXclass/', views.IXclassview, name="IXclass"),
    path('Xclass/', views.Xclassview, name="Xclass"),
    path('images/', views.imagesview, name="images"),
    path('videos/', views.videosview, name="videos"),
    path('parent/', views.parent_registrationview, name="parent"),
    path('news/', views.latest_newsview, name="news"),
    path('contact/', views.contactview, name="contact"),
    path('success/', views.successview, name='success'),
    path('table/', views.tableview, name='table'),
]
