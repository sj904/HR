from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import RecruitmentRequest, RecruitmentProgress, ResumeScreening
from resumes.models import Resume
from positions.models import Position, PositionQuota
from .forms import RecruitmentRequestForm, RecruitmentProgressForm, ResumeScreeningForm


class RecruitmentRequestListView(ListView):
    model = RecruitmentRequest
    template_name = 'recruitment/request_list.html'
    context_object_name = 'requests'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'position', 'position__department'
        )
        status = self.request.GET.get('status')
        urgency = self.request.GET.get('urgency')
        recruitment_type = self.request.GET.get('recruitment_type')
        search = self.request.GET.get('search')
        
        if status:
            queryset = queryset.filter(status=status)
        if urgency:
            queryset = queryset.filter(urgency=urgency)
        if recruitment_type:
            queryset = queryset.filter(recruitment_type=recruitment_type)
        if search:
            queryset = queryset.filter(
                Q(request_no__icontains=search) | 
                Q(position__position_name__icontains=search) |
                Q(reason__icontains=search)
            )
        
        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        context['current_urgency'] = self.request.GET.get('urgency', '')
        context['current_recruitment_type'] = self.request.GET.get('recruitment_type', '')
        context['search_query'] = self.request.GET.get('search', '')
        return context


class RecruitmentRequestDetailView(DetailView):
    model = RecruitmentRequest
    template_name = 'recruitment/request_detail.html'
    context_object_name = 'request'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['progress_records'] = RecruitmentProgress.objects.filter(
            recruitment_request=self.object
        ).order_by('-progress_date')
        context['screenings'] = ResumeScreening.objects.filter(
            recruitment_request=self.object
        ).select_related('resume').order_by('-screening_date')
        context['available_resumes'] = Resume.objects.filter(
            status__in=['new', 'screening', 'on_hold']
        ).exclude(
            screening_records__recruitment_request=self.object
        )[:50]
        return context


class RecruitmentRequestCreateView(CreateView):
    model = RecruitmentRequest
    form_class = RecruitmentRequestForm
    template_name = 'recruitment/request_form.html'
    success_url = reverse_lazy('recruitment:request_list')

    def form_valid(self, form):
        messages.success(self.request, '招聘申请创建成功！')
        return super().form_valid(form)


class RecruitmentRequestUpdateView(UpdateView):
    model = RecruitmentRequest
    form_class = RecruitmentRequestForm
    template_name = 'recruitment/request_form.html'
    success_url = reverse_lazy('recruitment:request_list')

    def form_valid(self, form):
        messages.success(self.request, '招聘申请更新成功！')
        return super().form_valid(form)


class RecruitmentRequestDeleteView(DeleteView):
    model = RecruitmentRequest
    template_name = 'recruitment/request_confirm_delete.html'
    success_url = reverse_lazy('recruitment:request_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '招聘申请删除成功！')
        return super().delete(request, *args, **kwargs)


def add_progress(request, request_id):
    recruitment_request = get_object_or_404(RecruitmentRequest, id=request_id)
    if request.method == 'POST':
        form = RecruitmentProgressForm(request.POST)
        if form.is_valid():
            progress = form.save(commit=False)
            progress.recruitment_request = recruitment_request
            progress.save()
            messages.success(request, '招聘进度添加成功！')
            return redirect('recruitment:request_detail', pk=request_id)
    else:
        form = RecruitmentProgressForm()
    return render(request, 'recruitment/progress_form.html', {'form': form, 'recruitment_request': recruitment_request})


def edit_progress(request, pk):
    progress = get_object_or_404(RecruitmentProgress, id=pk)
    if request.method == 'POST':
        form = RecruitmentProgressForm(request.POST, instance=progress)
        if form.is_valid():
            form.save()
            messages.success(request, '招聘进度更新成功！')
            return redirect('recruitment:request_detail', pk=progress.recruitment_request.id)
    else:
        form = RecruitmentProgressForm(instance=progress)
    return render(request, 'recruitment/progress_form.html', {'form': form, 'recruitment_request': progress.recruitment_request})


def delete_progress(request, pk):
    progress = get_object_or_404(RecruitmentProgress, id=pk)
    request_id = progress.recruitment_request.id
    progress.delete()
    messages.success(request, '招聘进度删除成功！')
    return redirect('recruitment:request_detail', pk=request_id)


def add_screening(request, request_id):
    recruitment_request = get_object_or_404(RecruitmentRequest, id=request_id)
    if request.method == 'POST':
        form = ResumeScreeningForm(request.POST)
        if form.is_valid():
            screening = form.save(commit=False)
            screening.recruitment_request = recruitment_request
            try:
                screening.save()
                messages.success(request, '简历筛选记录添加成功！')
                return redirect('recruitment:request_detail', pk=request_id)
            except:
                messages.error(request, '该简历已存在于本次招聘筛选中！')
    else:
        form = ResumeScreeningForm()
    context = {
        'form': form, 
        'recruitment_request': recruitment_request,
        'available_resumes': Resume.objects.filter(
            status__in=['new', 'screening', 'on_hold']
        ).exclude(
            screening_records__recruitment_request=recruitment_request
        )
    }
    return render(request, 'recruitment/screening_form.html', context)


def edit_screening(request, pk):
    screening = get_object_or_404(ResumeScreening, id=pk)
    if request.method == 'POST':
        form = ResumeScreeningForm(request.POST, instance=screening)
        if form.is_valid():
            form.save()
            messages.success(request, '简历筛选记录更新成功！')
            return redirect('recruitment:request_detail', pk=screening.recruitment_request.id)
    else:
        form = ResumeScreeningForm(instance=screening)
    return render(request, 'recruitment/screening_form.html', {'form': form, 'recruitment_request': screening.recruitment_request})


def delete_screening(request, pk):
    screening = get_object_or_404(ResumeScreening, id=pk)
    request_id = screening.recruitment_request.id
    screening.delete()
    messages.success(request, '简历筛选记录删除成功！')
    return redirect('recruitment:request_detail', pk=request_id)


def update_screening_status(request, pk):
    screening = get_object_or_404(ResumeScreening, id=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status:
            screening.status = new_status
            screening.save()
            messages.success(request, '筛选状态更新成功！')
    return redirect('recruitment:request_detail', pk=screening.recruitment_request.id)
