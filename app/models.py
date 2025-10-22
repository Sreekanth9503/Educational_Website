from django.db import models

class Parent_reg(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    st_name = models.CharField("Student Name", max_length=100)
    msg = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.st_name})"


class Student_reg(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.email}"
