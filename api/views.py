from django.shortcuts import render
from rest_framework import viewsets
from jobs.models import Job
from .serializers import JobSerializer
# Create your views here.
class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer