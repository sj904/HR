from django.urls import path
from .views import (
    HiringApplicationListView, HiringApplicationDetailView,
    HiringApplicationCreateView, HiringApplicationUpdateView,
    HiringApplicationDeleteView,
    HiringApprovalListView, add_approval, edit_approval, delete_approval,
    OfferLetterListView, OfferLetterDetailView,
    create_offer_letter, update_offer_letter, delete_offer_letter,
    OnboardingPreparationListView, OnboardingPreparationDetailView,
    create_onboarding_preparation, update_onboarding_preparation, delete_onboarding_preparation
)

app_name = 'hiring'

urlpatterns = [
    path('', HiringApplicationListView.as_view(), name='application_list'),
    
    path('applications/', HiringApplicationListView.as_view(), name='application_list'),
    path('applications/<int:pk>/', HiringApplicationDetailView.as_view(), name='application_detail'),
    path('applications/create/', HiringApplicationCreateView.as_view(), name='application_create'),
    path('applications/<int:pk>/update/', HiringApplicationUpdateView.as_view(), name='application_update'),
    path('applications/<int:pk>/delete/', HiringApplicationDeleteView.as_view(), name='application_delete'),
    
    path('approvals/', HiringApprovalListView.as_view(), name='approval_list'),
    path('applications/<int:application_id>/approvals/add/', add_approval, name='approval_add'),
    path('approvals/<int:pk>/edit/', edit_approval, name='approval_edit'),
    path('approvals/<int:pk>/delete/', delete_approval, name='approval_delete'),
    
    path('offers/', OfferLetterListView.as_view(), name='offer_list'),
    path('offers/<int:pk>/', OfferLetterDetailView.as_view(), name='offer_detail'),
    path('applications/<int:application_id>/offers/create/', create_offer_letter, name='offer_create'),
    path('offers/<int:pk>/update/', update_offer_letter, name='offer_update'),
    path('offers/<int:pk>/delete/', delete_offer_letter, name='offer_delete'),
    
    path('onboardings/', OnboardingPreparationListView.as_view(), name='onboarding_list'),
    path('onboardings/<int:pk>/', OnboardingPreparationDetailView.as_view(), name='onboarding_detail'),
    path('applications/<int:application_id>/onboardings/create/', create_onboarding_preparation, name='onboarding_create'),
    path('onboardings/<int:pk>/update/', update_onboarding_preparation, name='onboarding_update'),
    path('onboardings/<int:pk>/delete/', delete_onboarding_preparation, name='onboarding_delete'),
]
