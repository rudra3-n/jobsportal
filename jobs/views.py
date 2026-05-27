from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator
from jobs.models import Job
from jobs.forms import JobForm

# Create your views here.
@login_required
def create_job(request):
    if request.user.user_type != "recruiter":
        return redirect('login')

    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.Recruiter = request.user
            job.save()
            return redirect("job_list")
    else:
        form = JobForm()

    return render(request, 'jobs/create_job.html', {'form': form})

def job_list(request):
    query = request.GET.get("q")
    jobs = Job.objects.all().order_by("created_at")
    if query:
        jobs = jobs.filter(
            Q(Title__icontains=query) |
            Q(location__icontains=query) |
            Q(skills__icontains=query)
        )
    paginator = Paginator(jobs, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'jobs/job_list.html', {'page_obj': page_obj})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})