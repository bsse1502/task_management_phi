from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

# class Task(models.Model):
#     title = models.CharField(max_length=250)
#     description = models.TextField(max_length=1000)
#     due_date = models.DateField()
#     is_completed = models.BooleanField(default=False)
#     created_at = models.DateTimeField(auto_now_add=True)
#     update_at = models.DateTimeField(auto_now=True)

# class Student(models.Model):
#     name = models.CharField(max_length=250)
#     date_of_birth =models.DateField()
#     gender = models.CharField(max_length=50)
#     email = models.EmailField()
#     phn_num = PhoneNumberField()
#     COURSE_CHOICES = [
#         ('','--Select Course--'),
#         ('CSE', 'Computer Science & Engineering'),
#         ('EEE', 'Electrical & Electronic Engineering'),
#         ('BBA', 'Business Administration'),
#         ('MBA', 'Master of Business Administration'),
#         ('ENG', 'English Literature'),
#     ]
#     course_name = models.CharField(
#         max_length=250,
#         choices=COURSE_CHOICES, 
#         default=''
#     )
#     home_address = models.TextField()

class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = PhoneNumberField(blank=True, null=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='teachers'
    )

    def __str__(self):
        return self.name

class Club(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Student(models.Model):   # ✅ singular name
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phn_num = PhoneNumberField(blank=True, null=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )
    clubs = models.ManyToManyField(Club, blank=True, related_name='members')

    def __str__(self):
        return self.name

class Profile(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='profile')
    date_of_birth = models.DateField()
    home_address = models.TextField()
    photo = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return f"{self.student.name}'s Profile"
    


class ImageModel(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='image/')