from django.db import models
from django.conf import settings
from jobs.models import Job
# Create your models here.

class Application(models.Model):
    STATUS_CHOICES = (
    ("pending", "Pending"),
    ("accepted", "Accepted"),
    ("rejected", "Rejected"),
    )
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    resume = models.FileField(upload_to="resumes/")
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ("applicant", "job")
    def __str__(self):
        return f"{self.applicant.username} -> {self.job}"