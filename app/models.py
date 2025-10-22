from django.db import models

# Create your models here.
class Users(models.Model):
    username=models.CharField(max_length=50,unique=True)
    email=models.CharField(max_length=50)
    password=models.CharField(max_length=50)



class Materials(models.Model):
    STANDARD_CHOICES = [
        ('6th', '6th'),
        ('7th', '7th'),
        ('8th', '8th'),
        ('9th', '9th'),
        ('10th', '10th'),
        ('11th', '11th'),
        ('12th', '12th'),
    ]

    SUBJECT_CHOICES = [
        ('Tamil', 'Tamil'),
        ('English', 'English'),
        ('Mathematics', 'Mathematics'),
        ('Science', 'Science'),
        ('Social Science', 'Social Science'),

        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('Biology', 'Biology'),
        ('Computer Science', 'Computer Science'),
        ('Commerce', 'Commerce'),
        ('Accountancy', 'Accountancy'),
        ('Economics', 'Economics'),
        ('Business Studies', 'Business Studies'),
        ('History', 'History'),
        ('Geography', 'Geography'),
        ('Political Science', 'Political Science'),
        ('Sociology', 'Sociology'),
        ('Psychology', 'Psychology'),
    ]
    front_page=models.FileField(upload_to='front_page/',blank=True)
    material = models.FileField(upload_to='materials/')
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    standard = models.CharField(max_length=10, choices=STANDARD_CHOICES)
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES)

    def __str__(self):
        return f"{self.name} ({self.standard} - {self.subject})"


