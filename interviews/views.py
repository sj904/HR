from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import (
    InterviewRound, Interviewer, InterviewDimension,
    InterviewSchedule, InterviewRecord, InterviewScore
)
from resumes.models import Resume
from recruitment.models import RecruitmentRequest
from .forms import (
    InterviewRoundForm, InterviewerForm, InterviewDimensionForm,
    InterviewScheduleForm, InterviewRecordForm, InterviewScoreForm
)


class InterviewRoundListView(ListView):
    model = InterviewRound
    template_name = 'interviews/round_list.html'
    context_object_name = 'rounds'
    ordering = ['round_order']


class InterviewRoundCreateView(CreateView):
    model = InterviewRound
    form_class = InterviewRoundForm
    template_name = 'interviews/round_form.html'
    success_url = reverse_lazy('interviews:round_list')

    def form_valid(self, form):
        messages.success(self.request, '面试轮次创建成功！')
        return super().form_valid(form)


class InterviewRoundUpdateView(UpdateView):
    model = InterviewRound
    form_class = InterviewRoundForm
    template_name = 'interviews/round_form.html'
    success_url = reverse_lazy('interviews:round_list')

    def form_valid(self, form):
        messages.success(self.request, '面试轮次更新成功！')
        return super().form_valid(form)


class InterviewRoundDeleteView(DeleteView):
    model = InterviewRound
    template_name = 'interviews/round_confirm_delete.html'
    success_url = reverse_lazy('interviews:round_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '面试轮次删除成功！')
        return super().delete(request, *args, **kwargs)


class InterviewerListView(ListView):
    model = Interviewer
    template_name = 'interviews/interviewer_list.html'
    context_object_name = 'interviewers'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.GET.get('department')
        is_active = self.request.GET.get('is_active')
        
        if department:
            queryset = queryset.filter(department__icontains=department)
        if is_active is not None and is_active != '':
            queryset = queryset.filter(is_active=is_active == 'true')
        
        return queryset.order_by('department', 'name')


class InterviewerCreateView(CreateView):
    model = Interviewer
    form_class = InterviewerForm
    template_name = 'interviews/interviewer_form.html'
    success_url = reverse_lazy('interviews:interviewer_list')

    def form_valid(self, form):
        messages.success(self.request, '面试官创建成功！')
        return super().form_valid(form)


class InterviewerUpdateView(UpdateView):
    model = Interviewer
    form_class = InterviewerForm
    template_name = 'interviews/interviewer_form.html'
    success_url = reverse_lazy('interviews:interviewer_list')

    def form_valid(self, form):
        messages.success(self.request, '面试官更新成功！')
        return super().form_valid(form)


class InterviewerDeleteView(DeleteView):
    model = Interviewer
    template_name = 'interviews/interviewer_confirm_delete.html'
    success_url = reverse_lazy('interviews:interviewer_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '面试官删除成功！')
        return super().delete(request, *args, **kwargs)


class InterviewDimensionListView(ListView):
    model = InterviewDimension
    template_name = 'interviews/dimension_list.html'
    context_object_name = 'dimensions'
    ordering = ['weight']


class InterviewDimensionCreateView(CreateView):
    model = InterviewDimension
    form_class = InterviewDimensionForm
    template_name = 'interviews/dimension_form.html'
    success_url = reverse_lazy('interviews:dimension_list')

    def form_valid(self, form):
        messages.success(self.request, '面试评价维度创建成功！')
        return super().form_valid(form)


class InterviewDimensionUpdateView(UpdateView):
    model = InterviewDimension
    form_class = InterviewDimensionForm
    template_name = 'interviews/dimension_form.html'
    success_url = reverse_lazy('interviews:dimension_list')

    def form_valid(self, form):
        messages.success(self.request, '面试评价维度更新成功！')
        return super().form_valid(form)


class InterviewDimensionDeleteView(DeleteView):
    model = InterviewDimension
    template_name = 'interviews/dimension_confirm_delete.html'
    success_url = reverse_lazy('interviews:dimension_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '面试评价维度删除成功！')
        return super().delete(request, *args, **kwargs)


class InterviewScheduleListView(ListView):
    model = InterviewSchedule
    template_name = 'interviews/schedule_list.html'
    context_object_name = 'schedules'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'resume', 'interview_round', 'main_interviewer'
        )
        status = self.request.GET.get('status')
        interview_round = self.request.GET.get('interview_round')
        interview_method = self.request.GET.get('interview_method')
        start_date = self.request.GET.get('start_date')
        end_date = self.request.GET.get('end_date')
        search = self.request.GET.get('search')
        
        if status:
            queryset = queryset.filter(status=status)
        if interview_round:
            queryset = queryset.filter(interview_round_id=interview_round)
        if interview_method:
            queryset = queryset.filter(interview_method=interview_method)
        if start_date:
            queryset = queryset.filter(interview_date__gte=start_date)
        if end_date:
            queryset = queryset.filter(interview_date__lte=end_date)
        if search:
            queryset = queryset.filter(
                Q(schedule_no__icontains=search) | 
                Q(resume__name__icontains=search) |
                Q(resume__phone__icontains=search)
            )
        
        return queryset.order_by('-interview_date', '-interview_time')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rounds'] = InterviewRound.objects.filter(is_active=True)
        context['current_status'] = self.request.GET.get('status', '')
        context['current_interview_round'] = self.request.GET.get('interview_round', '')
        context['current_interview_method'] = self.request.GET.get('interview_method', '')
        context['current_start_date'] = self.request.GET.get('start_date', '')
        context['current_end_date'] = self.request.GET.get('end_date', '')
        context['search_query'] = self.request.GET.get('search', '')
        return context


class InterviewScheduleDetailView(DetailView):
    model = InterviewSchedule
    template_name = 'interviews/schedule_detail.html'
    context_object_name = 'schedule'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['record'] = InterviewRecord.objects.get(interview_schedule=self.object)
            context['scores'] = InterviewScore.objects.filter(
                interview_record=context['record']
            ).select_related('interviewer', 'dimension')
        except InterviewRecord.DoesNotExist:
            context['record'] = None
            context['scores'] = []
        context['interviewers'] = Interviewer.objects.filter(is_active=True)
        return context


class InterviewScheduleCreateView(CreateView):
    model = InterviewSchedule
    form_class = InterviewScheduleForm
    template_name = 'interviews/schedule_form.html'
    success_url = reverse_lazy('interviews:schedule_list')

    def get_initial(self):
        initial = super().get_initial()
        resume_id = self.request.GET.get('resume')
        if resume_id:
            initial['resume'] = get_object_or_404(Resume, id=resume_id)
        return initial

    def form_valid(self, form):
        messages.success(self.request, '面试安排创建成功！')
        return super().form_valid(form)


class InterviewScheduleUpdateView(UpdateView):
    model = InterviewSchedule
    form_class = InterviewScheduleForm
    template_name = 'interviews/schedule_form.html'
    success_url = reverse_lazy('interviews:schedule_list')

    def form_valid(self, form):
        messages.success(self.request, '面试安排更新成功！')
        return super().form_valid(form)


class InterviewScheduleDeleteView(DeleteView):
    model = InterviewSchedule
    template_name = 'interviews/schedule_confirm_delete.html'
    success_url = reverse_lazy('interviews:schedule_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '面试安排删除成功！')
        return super().delete(request, *args, **kwargs)


class InterviewRecordCreateView(CreateView):
    model = InterviewRecord
    form_class = InterviewRecordForm
    template_name = 'interviews/record_form.html'

    def get_initial(self):
        initial = super().get_initial()
        schedule_id = self.kwargs.get('schedule_id')
        if schedule_id:
            initial['interview_schedule'] = get_object_or_404(InterviewSchedule, id=schedule_id)
        return initial

    def form_valid(self, form):
        messages.success(self.request, '面试记录创建成功！')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('interviews:schedule_detail', kwargs={'pk': self.object.interview_schedule.id})


class InterviewRecordUpdateView(UpdateView):
    model = InterviewRecord
    form_class = InterviewRecordForm
    template_name = 'interviews/record_form.html'

    def form_valid(self, form):
        messages.success(self.request, '面试记录更新成功！')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('interviews:schedule_detail', kwargs={'pk': self.object.interview_schedule.id})


def add_interview_score(request, record_id):
    record = get_object_or_404(InterviewRecord, id=record_id)
    if request.method == 'POST':
        form = InterviewScoreForm(request.POST)
        if form.is_valid():
            score = form.save(commit=False)
            score.interview_record = record
            try:
                score.save()
                messages.success(request, '面试评分添加成功！')
                return redirect('interviews:schedule_detail', pk=record.interview_schedule.id)
            except:
                messages.error(request, '该面试官已对该维度进行评分！')
    else:
        form = InterviewScoreForm()
    context = {
        'form': form,
        'record': record,
        'interviewers': Interviewer.objects.filter(is_active=True),
        'dimensions': InterviewDimension.objects.filter(is_active=True)
    }
    return render(request, 'interviews/score_form.html', context)


def edit_interview_score(request, pk):
    score = get_object_or_404(InterviewScore, id=pk)
    if request.method == 'POST':
        form = InterviewScoreForm(request.POST, instance=score)
        if form.is_valid():
            form.save()
            messages.success(request, '面试评分更新成功！')
            return redirect('interviews:schedule_detail', pk=score.interview_record.interview_schedule.id)
    else:
        form = InterviewScoreForm(instance=score)
    return render(request, 'interviews/score_form.html', {'form': form, 'record': score.interview_record})


def delete_interview_score(request, pk):
    score = get_object_or_404(InterviewScore, id=pk)
    schedule_id = score.interview_record.interview_schedule.id
    score.delete()
    messages.success(request, '面试评分删除成功！')
    return redirect('interviews:schedule_detail', pk=schedule_id)
