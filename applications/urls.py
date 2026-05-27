from django.urls import path
from . import views

urlpatterns = [
    path("apply/<int:pk>/",views.apply_jobs,name="apply_jobs"),
    path("my-applications/",views.my_applications,name="my_applications"),
]