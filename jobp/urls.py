"""
URL configuration for jobp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from jobs.views import (
    JobCreateView,
    JobUpdateView,
    JobDeleteView,
    MyJobsListView,
    apply_to_job,
    MyApplicationsListView,
)
urlpatterns = [
    path('admin/', admin.site.urls),
    path(
        'jobs/create/',
        JobCreateView.as_view(),
        name='job-create'
    ),

    path(
        'jobs/<int:pk>/update/',
        JobUpdateView.as_view(),
        name='job-update'
    ),

    path(
        'jobs/<int:pk>/delete/',
        JobDeleteView.as_view(),
        name='job-delete'
    ),

    path(
        'my-jobs/',
        MyJobsListView.as_view(),
        name='my-jobs'
    ),

    path(
        'jobs/<int:job_id>/apply/',
        apply_to_job,
        name='apply-to-job'
    ),

    path(
        'my-applications/',
        MyApplicationsListView.as_view(),
        name='my-applications'
    ),
]
