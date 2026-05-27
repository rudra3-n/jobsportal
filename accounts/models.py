from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    USER_TYPES_CHOICES = (
    ("jobseeker","Job Seeker"),
    ("recruiter","Job Recruiter"),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPES_CHOICES)