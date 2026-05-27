from django.db import models
from django.conf import settings
# Create your models here.

class RecruiterProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    Company_Name = models.CharField(max_length=200)
    website = models.URLField(max_length=200)
    company_logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True,
    )