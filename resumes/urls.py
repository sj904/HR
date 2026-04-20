from django.urls import path
from .views import (
    ResumeListView, ResumeDetailView, ResumeCreateView,
    ResumeUpdateView, ResumeDeleteView,
    add_work_experience, edit_work_experience, delete_work_experience,
    add_education_experience, edit_education_experience, delete_education_experience,
    add_project_experience, edit_project_experience, delete_project_experience,
    update_resume_status
)

app_name = 'resumes'

urlpatterns = [
    path('', ResumeListView.as_view(), name='resume_list'),
    path('<int:pk>/', ResumeDetailView.as_view(), name='resume_detail'),
    path('create/', ResumeCreateView.as_view(), name='resume_create'),
    path('<int:pk>/update/', ResumeUpdateView.as_view(), name='resume_update'),
    path('<int:pk>/delete/', ResumeDeleteView.as_view(), name='resume_delete'),
    path('<int:pk>/status/', update_resume_status, name='resume_status_update'),
    
    path('work-experience/<int:resume_id>/add/', add_work_experience, name='work_experience_add'),
    path('work-experience/<int:pk>/edit/', edit_work_experience, name='work_experience_edit'),
    path('work-experience/<int:pk>/delete/', delete_work_experience, name='work_experience_delete'),
    
    path('education-experience/<int:resume_id>/add/', add_education_experience, name='education_experience_add'),
    path('education-experience/<int:pk>/edit/', edit_education_experience, name='education_experience_edit'),
    path('education-experience/<int:pk>/delete/', delete_education_experience, name='education_experience_delete'),
    
    path('project-experience/<int:resume_id>/add/', add_project_experience, name='project_experience_add'),
    path('project-experience/<int:pk>/edit/', edit_project_experience, name='project_experience_edit'),
    path('project-experience/<int:pk>/delete/', delete_project_experience, name='project_experience_delete'),
]
