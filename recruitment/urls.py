from django.urls import path
from .views import (
    RecruitmentRequestListView, RecruitmentRequestDetailView,
    RecruitmentRequestCreateView, RecruitmentRequestUpdateView,
    RecruitmentRequestDeleteView,
    add_progress, edit_progress, delete_progress,
    add_screening, edit_screening, delete_screening, update_screening_status
)

app_name = 'recruitment'

urlpatterns = [
    path('', RecruitmentRequestListView.as_view(), name='request_list'),
    path('<int:pk>/', RecruitmentRequestDetailView.as_view(), name='request_detail'),
    path('create/', RecruitmentRequestCreateView.as_view(), name='request_create'),
    path('<int:pk>/update/', RecruitmentRequestUpdateView.as_view(), name='request_update'),
    path('<int:pk>/delete/', RecruitmentRequestDeleteView.as_view(), name='request_delete'),
    
    path('<int:request_id>/progress/add/', add_progress, name='progress_add'),
    path('progress/<int:pk>/edit/', edit_progress, name='progress_edit'),
    path('progress/<int:pk>/delete/', delete_progress, name='progress_delete'),
    
    path('<int:request_id>/screening/add/', add_screening, name='screening_add'),
    path('screening/<int:pk>/edit/', edit_screening, name='screening_edit'),
    path('screening/<int:pk>/delete/', delete_screening, name='screening_delete'),
    path('screening/<int:pk>/status/', update_screening_status, name='screening_status_update'),
]
