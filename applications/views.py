from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Application
from .forms import ApplicationForm
from jobs.models import Job

# Create your views here.
@login_required
def apply_jobs(request,pk):
    if request.user.user_type != "jobseeker":
        return redirect("login")

    job = get_object_or_404(Job,pk=pk)

    already_applied = Application.objects.filter(
        applicant = request.user,
        job = job
    ).exists()
    if already_applied:
        messages.success(request, "You already applied this job")
        return redirect("job_list")

    if request.method == "POST":

        form = ApplicationForm(
            request.POST,
            request.FILES,
        )
        if form.is_valid():
            application = form.save(commit=False)
            application.applicant = request.user
            application.job = job
            application.save()
            messages.success(request, "Application Submitted Successfully")
            return redirect("job_list")
    else:
        form = ApplicationForm()
    return render(request,"applications/apply_jobs.html",{"form":form,"job":job})

@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user)
    return render(request,"applications/my_applications.html",{"applications":applications})