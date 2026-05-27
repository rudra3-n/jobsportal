from django.urls import path
from jobs import views

urlpatterns = [
    path("create-job/",views.create_job,name="create_job"),
    path("",views.job_list,name="job_list"),
    path("<int:pk>/",views.job_detail,name="job_detail"),
]