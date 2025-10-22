from django import forms
from app.models import Parent_reg, Student_reg

class Parent_regForm(forms.ModelForm):
    class Meta:
        model = Parent_reg
        fields = "__all__"
        

class Student_regForm(forms.ModelForm):
    class Meta:
        model = Student_reg
        fields = "__all__"