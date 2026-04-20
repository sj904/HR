from django.urls import path
from .views import (
    InterviewRoundListView, InterviewRoundCreateView,
    InterviewRoundUpdateView, InterviewRoundDeleteView,
    InterviewerListView, InterviewerCreateView,
    InterviewerUpdateView, InterviewerDeleteView,
    InterviewDimensionListView, InterviewDimensionCreateView,
    InterviewDimensionUpdateView, InterviewDimensionDeleteView,
    InterviewScheduleListView, InterviewScheduleDetailView,
    InterviewScheduleCreateView, InterviewScheduleUpdateView,
    InterviewScheduleDeleteView,
    InterviewRecordCreateView, InterviewRecordUpdateView,
    add_interview_score, edit_interview_score, delete_interview_score
)

app_name = 'interviews'

urlpatterns = [
    path('', InterviewScheduleListView.as_view(), name='schedule_list'),
    
    path('rounds/', InterviewRoundListView.as_view(), name='round_list'),
    path('rounds/create/', InterviewRoundCreateView.as_view(), name='round_create'),
    path('rounds/<int:pk>/update/', InterviewRoundUpdateView.as_view(), name='round_update'),
    path('rounds/<int:pk>/delete/', InterviewRoundDeleteView.as_view(), name='round_delete'),
    
    path('interviewers/', InterviewerListView.as_view(), name='interviewer_list'),
    path('interviewers/create/', InterviewerCreateView.as_view(), name='interviewer_create'),
    path('interviewers/<int:pk>/update/', InterviewerUpdateView.as_view(), name='interviewer_update'),
    path('interviewers/<int:pk>/delete/', InterviewerDeleteView.as_view(), name='interviewer_delete'),
    
    path('dimensions/', InterviewDimensionListView.as_view(), name='dimension_list'),
    path('dimensions/create/', InterviewDimensionCreateView.as_view(), name='dimension_create'),
    path('dimensions/<int:pk>/update/', InterviewDimensionUpdateView.as_view(), name='dimension_update'),
    path('dimensions/<int:pk>/delete/', InterviewDimensionDeleteView.as_view(), name='dimension_delete'),
    
    path('schedules/', InterviewScheduleListView.as_view(), name='schedule_list'),
    path('schedules/<int:pk>/', InterviewScheduleDetailView.as_view(), name='schedule_detail'),
    path('schedules/create/', InterviewScheduleCreateView.as_view(), name='schedule_create'),
    path('schedules/<int:pk>/update/', InterviewScheduleUpdateView.as_view(), name='schedule_update'),
    path('schedules/<int:pk>/delete/', InterviewScheduleDeleteView.as_view(), name='schedule_delete'),
    
    path('schedules/<int:schedule_id>/record/create/', InterviewRecordCreateView.as_view(), name='record_create'),
    path('records/<int:pk>/update/', InterviewRecordUpdateView.as_view(), name='record_update'),
    
    path('records/<int:record_id>/scores/add/', add_interview_score, name='score_add'),
    path('scores/<int:pk>/edit/', edit_interview_score, name='score_edit'),
    path('scores/<int:pk>/delete/', delete_interview_score, name='score_delete'),
]
