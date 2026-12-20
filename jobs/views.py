from django.http import request
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

import jobs   
from .models import Job, Application
from .forms import Jobform
from django.urls import reverse_lazy


class JobListView(ListView):
    model = Job
    template_name = 'jobs/job_list.html'
    context_object_name = 'jobs'

class JobDetailView(DetailView):
    model = Job
    template_name = 'jobs/job_detail.html'
    context_object_name = 'job'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated():
            context['alredy_applied']=Application.objects.filter(
            job= self.object, applicant = self.request.user).exists()

        return context


    # 1. Create Job
class JobCreateView(LoginRequiredMixin, CreateView):
    model = Job
    fields = ['title', 'company_name', 'description', 'salary', 'location']
    template_name = 'jobs/job_form.html'
    success_url = '/my-jobs/'

    def form_valid(self, form):
        form.instance.posted_by = self.request.user
        return super().form_valid(form)


# 2. Update Job
class JobUpdateView(LoginRequiredMixin, UpdateView):
    model = Job
    fields = ['title', 'company_name', 'description', 'salary', 'location']
    template_name = 'jobs/job_form.html'
    success_url = '/my-jobs/'


# 3. Delete Job
class JobDeleteView(LoginRequiredMixin, DeleteView):
    model = Job
    template_name = 'jobs/job_confirm_delete.html'
    success_url = '/my-jobs/'


# 4. My Jobs List
class MyJobsListView(LoginRequiredMixin, ListView):
    model = Job
    template_name = 'jobs/my_jobs.html'
    context_object_name = 'jobs'

    def get_queryset(self):
        return Job.objects.filter(
            posted_by=self.request.user
        )


# 5. Apply to Job
@login_required
def apply_to_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    Application.objects.create(
        job=job,
        applicant=request.user
    )

    return redirect('my-applications')


# 6. My Applications List
class MyApplicationsListView(LoginRequiredMixin, ListView):
    model = Application
    template_name = 'jobs/my_applications.html'
    context_object_name = 'applications'

    def get_queryset(self):
        return Application.objects.filter(
            applicant=self.request.user
        )