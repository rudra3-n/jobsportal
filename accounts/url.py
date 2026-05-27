from django.urls import path
from accounts import views

urlpatterns = [
    path("", views.login_user, name="home"),
    path("register/",views.register_user,name="register"),
    path("login/",views.login_user,name="login"),
    path("logout/",views.logout_user,name="logout"),
    path("recruiter/",views.recruiter_dashboard,name="recruiter_dashboard"),
    path("jobseeker/",views.jobseeker_dashboard,name="jobseeker_dashboard"),
]