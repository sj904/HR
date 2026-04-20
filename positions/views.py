from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Department, Position, PositionQuota, PositionAdjustment
from .forms import (
    DepartmentForm, PositionForm, PositionQuotaForm, 
    PositionAdjustmentForm
)


class DepartmentListView(ListView):
    model = Department
    template_name = 'positions/department_list.html'
    context_object_name = 'departments'
    ordering = ['name']


class DepartmentDetailView(DetailView):
    model = Department
    template_name = 'positions/department_detail.html'
    context_object_name = 'department'


class DepartmentCreateView(CreateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'positions/department_form.html'
    success_url = reverse_lazy('positions:department_list')

    def form_valid(self, form):
        messages.success(self.request, '部门创建成功！')
        return super().form_valid(form)


class DepartmentUpdateView(UpdateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'positions/department_form.html'
    success_url = reverse_lazy('positions:department_list')

    def form_valid(self, form):
        messages.success(self.request, '部门更新成功！')
        return super().form_valid(form)


class DepartmentDeleteView(DeleteView):
    model = Department
    template_name = 'positions/department_confirm_delete.html'
    success_url = reverse_lazy('positions:department_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '部门删除成功！')
        return super().delete(request, *args, **kwargs)


class PositionListView(ListView):
    model = Position
    template_name = 'positions/position_list.html'
    context_object_name = 'positions'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related('department')
        department = self.request.GET.get('department')
        status = self.request.GET.get('status')
        if department:
            queryset = queryset.filter(department_id=department)
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.all()
        context['current_department'] = self.request.GET.get('department', '')
        context['current_status'] = self.request.GET.get('status', '')
        return context


class PositionDetailView(DetailView):
    model = Position
    template_name = 'positions/position_detail.html'
    context_object_name = 'position'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['adjustments'] = PositionAdjustment.objects.filter(
            position=self.object
        ).order_by('-created_at')[:10]
        return context


class PositionCreateView(CreateView):
    model = Position
    form_class = PositionForm
    template_name = 'positions/position_form.html'
    success_url = reverse_lazy('positions:position_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        PositionQuota.objects.create(
            position=self.object,
            current_quota=0,
            actual_people=0
        )
        messages.success(self.request, '岗位创建成功！')
        return response


class PositionUpdateView(UpdateView):
    model = Position
    form_class = PositionForm
    template_name = 'positions/position_form.html'
    success_url = reverse_lazy('positions:position_list')

    def form_valid(self, form):
        messages.success(self.request, '岗位更新成功！')
        return super().form_valid(form)


class PositionDeleteView(DeleteView):
    model = Position
    template_name = 'positions/position_confirm_delete.html'
    success_url = reverse_lazy('positions:position_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '岗位删除成功！')
        return super().delete(request, *args, **kwargs)


class PositionQuotaListView(ListView):
    model = PositionQuota
    template_name = 'positions/position_quota_list.html'
    context_object_name = 'quotas'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'position', 'position__department'
        )
        department = self.request.GET.get('department')
        if department:
            queryset = queryset.filter(position__department_id=department)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.all()
        context['current_department'] = self.request.GET.get('department', '')
        return context


class PositionQuotaUpdateView(UpdateView):
    model = PositionQuota
    form_class = PositionQuotaForm
    template_name = 'positions/position_quota_form.html'
    success_url = reverse_lazy('positions:position_quota_list')

    def form_valid(self, form):
        messages.success(self.request, '岗位编制更新成功！')
        return super().form_valid(form)


class PositionAdjustmentListView(ListView):
    model = PositionAdjustment
    template_name = 'positions/position_adjustment_list.html'
    context_object_name = 'adjustments'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'position', 'position__department'
        )
        status = self.request.GET.get('status')
        adjustment_type = self.request.GET.get('adjustment_type')
        if status:
            queryset = queryset.filter(status=status)
        if adjustment_type:
            queryset = queryset.filter(adjustment_type=adjustment_type)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        context['current_adjustment_type'] = self.request.GET.get('adjustment_type', '')
        return context


class PositionAdjustmentCreateView(CreateView):
    model = PositionAdjustment
    form_class = PositionAdjustmentForm
    template_name = 'positions/position_adjustment_form.html'
    success_url = reverse_lazy('positions:position_adjustment_list')

    def get_initial(self):
        initial = super().get_initial()
        position_id = self.request.GET.get('position')
        if position_id:
            position = get_object_or_404(Position, id=position_id)
            try:
                quota = position.quota
                initial['position'] = position
                initial['original_quota'] = quota.current_quota
                initial['new_quota'] = quota.current_quota
            except PositionQuota.DoesNotExist:
                initial['position'] = position
                initial['original_quota'] = 0
                initial['new_quota'] = 0
        return initial

    def form_valid(self, form):
        adjustment = form.save(commit=False)
        try:
            quota = adjustment.position.quota
            adjustment.original_quota = quota.current_quota
        except PositionQuota.DoesNotExist:
            adjustment.original_quota = 0
        
        if adjustment.status == 'approved':
            quota, created = PositionQuota.objects.get_or_create(
                position=adjustment.position,
                defaults={'current_quota': adjustment.new_quota, 'actual_people': 0}
            )
            if not created:
                quota.current_quota = adjustment.new_quota
                quota.last_adjustment_date = adjustment.application_date
                quota.last_adjustment_type = adjustment.adjustment_type
                quota.last_adjustment_reason = adjustment.reason
                quota.save()
        
        messages.success(self.request, '岗位编制调整申请创建成功！')
        return super().form_valid(form)


class PositionAdjustmentDetailView(DetailView):
    model = PositionAdjustment
    template_name = 'positions/position_adjustment_detail.html'
    context_object_name = 'adjustment'


class PositionAdjustmentUpdateView(UpdateView):
    model = PositionAdjustment
    form_class = PositionAdjustmentForm
    template_name = 'positions/position_adjustment_form.html'
    success_url = reverse_lazy('positions:position_adjustment_list')

    def form_valid(self, form):
        adjustment = form.save(commit=False)
        
        if adjustment.status == 'approved' and self.get_object().status != 'approved':
            try:
                quota = adjustment.position.quota
                quota.current_quota = adjustment.new_quota
                quota.last_adjustment_date = adjustment.approval_date or adjustment.application_date
                quota.last_adjustment_type = adjustment.adjustment_type
                quota.last_adjustment_reason = adjustment.reason
                quota.save()
            except PositionQuota.DoesNotExist:
                PositionQuota.objects.create(
                    position=adjustment.position,
                    current_quota=adjustment.new_quota,
                    actual_people=0,
                    last_adjustment_date=adjustment.approval_date or adjustment.application_date,
                    last_adjustment_type=adjustment.adjustment_type,
                    last_adjustment_reason=adjustment.reason
                )
        
        messages.success(self.request, '岗位编制调整申请更新成功！')
        return super().form_valid(form)
