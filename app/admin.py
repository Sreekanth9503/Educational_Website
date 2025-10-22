from django.contrib import admin
from .models import Parent_reg,Student_reg

@admin.register(Parent_reg)
class Parent_regAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'st_name', 'msg')
    search_fields = ('name', 'email', 'st_name')

@admin.register(Student_reg)
class Student_regAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'message')
    search_fields = ('name', 'email')