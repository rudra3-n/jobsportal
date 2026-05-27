from django.shortcuts import render,redirect
from accounts.forms import UserRegisterForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from jobs.models import Job


# Create your views here.
def register_user(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request,'accounts/register.html',{'form':form})

def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,
                            username=username,
                            password=password
                            )
        if user is not None:
            login(request,user)
            if user.user_type == "jobseeker":
                return redirect("jobseeker_dashboard")
            elif user.user_type == "recruiter":
                return redirect("recruiter_dashboard")
    return render(request,'accounts/login.html')

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required
def recruiter_dashboard(request):
    return render(request,'accounts/recruiter_dashboard.html')

@login_required
def jobseeker_dashboard(request):
    jobs = Job.objects.all()
    return render(request,'accounts/jobseeker_dashboard.html',{'jobs':jobs})