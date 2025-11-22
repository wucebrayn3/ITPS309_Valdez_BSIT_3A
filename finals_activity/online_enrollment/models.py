from django.db import models
from django.shortcuts import render

class Address(models.Model):
    region = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    baranggay = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    house_number = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.house_number} {self.street}, {self.baranggay}, {self.city}"


class StudentInfo(models.Model):
    age = models.IntegerField()
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    mname = models.CharField(max_length=100, blank=True, null=True)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.lname}, {self.fname}"


class Contact(models.Model):
    mother_contact = models.CharField(max_length=20)
    father_contact = models.CharField(max_length=20)
    personal_contact = models.CharField(max_length=20)
    emergency_contact = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.email


class Subjects(models.Model):
    subject_code = models.CharField(max_length=50)
    subject_name = models.CharField(max_length=150)
    time = models.CharField(max_length=100)
    room = models.CharField(max_length=100)
    unit_count = models.IntegerField()

    def __str__(self):
        return f"{self.subject_code} - {self.subject_name}"


class User(models.Model):
    student_id = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)

    student_info = models.OneToOneField(StudentInfo, on_delete=models.CASCADE)
    contact = models.OneToOneField(Contact, on_delete=models.CASCADE)

    course = models.CharField(max_length=100)
    section = models.CharField(max_length=50)

    subjects = models.ManyToManyField(Subjects, blank=True)

    def __str__(self):
        return self.student_id

def home(request):
    students = User.objects.all()
    return render(request, "home.html", {"students": students})
