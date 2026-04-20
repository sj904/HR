from django.urls import path
from .views import (
    DepartmentListView, DepartmentDetailView, DepartmentCreateView,
    DepartmentUpdateView, DepartmentDeleteView,
    PositionListView, PositionDetailView, PositionCreateView,
    PositionUpdateView, PositionDeleteView,
    PositionQuotaListView, PositionQuotaUpdateView,
    PositionAdjustmentListView, PositionAdjustmentCreateView,
    PositionAdjustmentDetailView, PositionAdjustmentUpdateView
)

app_name = 'positions'

urlpatterns = [
    path('', PositionListView.as_view(), name='position_list'),
    
    path('departments/', DepartmentListView.as_view(), name='department_list'),
    path('departments/<int:pk>/', DepartmentDetailView.as_view(), name='department_detail'),
    path('departments/create/', DepartmentCreateView.as_view(), name='department_create'),
    path('departments/<int:pk>/update/', DepartmentUpdateView.as_view(), name='department_update'),
    path('departments/<int:pk>/delete/', DepartmentDeleteView.as_view(), name='department_delete'),
    
    path('positions/', PositionListView.as_view(), name='position_list'),
    path('positions/<int:pk>/', PositionDetailView.as_view(), name='position_detail'),
    path('positions/create/', PositionCreateView.as_view(), name='position_create'),
    path('positions/<int:pk>/update/', PositionUpdateView.as_view(), name='position_update'),
    path('positions/<int:pk>/delete/', PositionDeleteView.as_view(), name='position_delete'),
    
    path('quotas/', PositionQuotaListView.as_view(), name='position_quota_list'),
    path('quotas/<int:pk>/update/', PositionQuotaUpdateView.as_view(), name='position_quota_update'),
    
    path('adjustments/', PositionAdjustmentListView.as_view(), name='position_adjustment_list'),
    path('adjustments/create/', PositionAdjustmentCreateView.as_view(), name='position_adjustment_create'),
    path('adjustments/<int:pk>/', PositionAdjustmentDetailView.as_view(), name='position_adjustment_detail'),
    path('adjustments/<int:pk>/update/', PositionAdjustmentUpdateView.as_view(), name='position_adjustment_update'),
]
