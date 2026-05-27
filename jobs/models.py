from django.db import models
from django.conf import settings
# Create your models here.

class Job(models.Model):
    Recruiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    Title = models.CharField(max_length=200)
    Company_Name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    Salary = models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)
    Description = models.TextField()
    skills = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Title