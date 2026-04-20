from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import (
    HiringApplication, HiringApproval, OfferLetter, OnboardingPreparation
)
from resumes.models import Resume
from positions.models import Position
from recruitment.models import RecruitmentRequest
from interviews.models import InterviewRecord
from .forms import (
    HiringApplicationForm, HiringApprovalForm, OfferLetterForm, OnboardingPreparationForm
)


class HiringApplicationListView(ListView):
    model = HiringApplication
    template_name = 'hiring/application_list.html'
    context_object_name = 'applications'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'resume', 'position', 'recruitment_request'
        )
        status = self.request.GET.get('status')
        employment_type = self.request.GET.get('employment_type')
        search = self.request.GET.get('search')
        
        if status:
            queryset = queryset.filter(status=status)
        if employment_type:
            queryset = queryset.filter(employment_type=employment_type)
        if search:
            queryset = queryset.filter(
                Q(application_no__icontains=search) | 
                Q(resume__name__icontains=search) |
                Q(resume__phone__icontains=search) |
                Q(position__position_name__icontains=search)
            )
        
        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        context['current_employment_type'] = self.request.GET.get('employment_type', '')
        context['search_query'] = self.request.GET.get('search', '')
        return context


class HiringApplicationDetailView(DetailView):
    model = HiringApplication
    template_name = 'hiring/application_detail.html'
    context_object_name = 'application'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['approvals'] = HiringApproval.objects.filter(
            hiring_application=self.object
        ).order_by('approval_level')
        try:
            context['offer_letter'] = OfferLetter.objects.get(hiring_application=self.object)
        except OfferLetter.DoesNotExist:
            context['offer_letter'] = None
        try:
            context['onboarding'] = OnboardingPreparation.objects.get(hiring_application=self.object)
        except OnboardingPreparation.DoesNotExist:
            context['onboarding'] = None
        return context


class HiringApplicationCreateView(CreateView):
    model = HiringApplication
    form_class = HiringApplicationForm
    template_name = 'hiring/application_form.html'
    success_url = reverse_lazy('hiring:application_list')

    def get_initial(self):
        initial = super().get_initial()
        resume_id = self.request.GET.get('resume')
        position_id = self.request.GET.get('position')
        
        if resume_id:
            resume = get_object_or_404(Resume, id=resume_id)
            initial['resume'] = resume
            if resume.expected_salary:
                initial['basic_salary'] = resume.expected_salary
            if resume.entry_time:
                initial['expected_entry_date'] = resume.entry_time
        
        if position_id:
            position = get_object_or_404(Position, id=position_id)
            initial['position'] = position
            initial['job_title'] = position.position_name
            initial['department'] = position.department.name
        
        return initial

    def form_valid(self, form):
        messages.success(self.request, '录用申请创建成功！')
        return super().form_valid(form)


class HiringApplicationUpdateView(UpdateView):
    model = HiringApplication
    form_class = HiringApplicationForm
    template_name = 'hiring/application_form.html'
    success_url = reverse_lazy('hiring:application_list')

    def form_valid(self, form):
        messages.success(self.request, '录用申请更新成功！')
        return super().form_valid(form)


class HiringApplicationDeleteView(DeleteView):
    model = HiringApplication
    template_name = 'hiring/application_confirm_delete.html'
    success_url = reverse_lazy('hiring:application_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '录用申请删除成功！')
        return super().delete(request, *args, **kwargs)


class HiringApprovalListView(ListView):
    model = HiringApproval
    template_name = 'hiring/approval_list.html'
    context_object_name = 'approvals'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'hiring_application', 'hiring_application__resume'
        )
        approval_result = self.request.GET.get('approval_result')
        if approval_result:
            queryset = queryset.filter(approval_result=approval_result)
        return queryset.order_by('-approval_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_approval_result'] = self.request.GET.get('approval_result', '')
        return context


def add_approval(request, application_id):
    application = get_object_or_404(HiringApplication, id=application_id)
    if request.method == 'POST':
        form = HiringApprovalForm(request.POST)
        if form.is_valid():
            approval = form.save(commit=False)
            approval.hiring_application = application
            
            max_level = application.approvals.aggregate(models.Max('approval_level'))['approval_level__max'] or 0
            approval.approval_level = max_level + 1
            
            approval.is_current = True
            application.approvals.update(is_current=False)
            
            approval.save()
            
            if approval.approval_result == 'approved':
                application.status = 'approved'
                application.approval_date = approval.approval_date
                application.approver = approval.approver
                application.approval_opinion = approval.approval_opinion
                application.save()
            elif approval.approval_result == 'rejected':
                application.status = 'rejected'
                application.save()
            
            messages.success(request, '审批记录添加成功！')
            return redirect('hiring:application_detail', pk=application_id)
    else:
        form = HiringApprovalForm()
    return render(request, 'hiring/approval_form.html', {'form': form, 'application': application})


def edit_approval(request, pk):
    approval = get_object_or_404(HiringApproval, id=pk)
    if request.method == 'POST':
        form = HiringApprovalForm(request.POST, instance=approval)
        if form.is_valid():
            form.save()
            messages.success(request, '审批记录更新成功！')
            return redirect('hiring:application_detail', pk=approval.hiring_application.id)
    else:
        form = HiringApprovalForm(instance=approval)
    return render(request, 'hiring/approval_form.html', {'form': form, 'application': approval.hiring_application})


def delete_approval(request, pk):
    approval = get_object_or_404(HiringApproval, id=pk)
    application_id = approval.hiring_application.id
    approval.delete()
    messages.success(request, '审批记录删除成功！')
    return redirect('hiring:application_detail', pk=application_id)


class OfferLetterListView(ListView):
    model = OfferLetter
    template_name = 'hiring/offer_list.html'
    context_object_name = 'offers'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'hiring_application', 'hiring_application__resume'
        )
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset.order_by('-sent_date', '-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        return context


class OfferLetterDetailView(DetailView):
    model = OfferLetter
    template_name = 'hiring/offer_detail.html'
    context_object_name = 'offer'


def create_offer_letter(request, application_id):
    application = get_object_or_404(HiringApplication, id=application_id)
    try:
        offer = OfferLetter.objects.get(hiring_application=application)
        messages.warning(request, '该录用申请已存在Offer，将跳转到编辑页面。')
        return redirect('hiring:offer_update', pk=offer.id)
    except OfferLetter.DoesNotExist:
        pass
    
    if request.method == 'POST':
        form = OfferLetterForm(request.POST, request.FILES)
        if form.is_valid():
            offer = form.save(commit=False)
            offer.hiring_application = application
            offer.save()
            
            application.status = 'offer_sent'
            application.offer_sent_date = offer.sent_date
            application.save()
            
            messages.success(request, 'Offer创建成功！')
            return redirect('hiring:application_detail', pk=application_id)
    else:
        form = OfferLetterForm(initial={
            'sent_date': timezone.now().date(),
            'offer_content': generate_offer_content(application)
        })
    return render(request, 'hiring/offer_form.html', {'form': form, 'application': application})


def update_offer_letter(request, pk):
    offer = get_object_or_404(OfferLetter, id=pk)
    if request.method == 'POST':
        form = OfferLetterForm(request.POST, request.FILES, instance=offer)
        if form.is_valid():
            form.save()
            
            if offer.status == 'accepted':
                offer.hiring_application.status = 'accepted'
                offer.hiring_application.offer_response_date = offer.response_date
                offer.hiring_application.save()
            elif offer.status == 'declined':
                offer.hiring_application.status = 'declined'
                offer.hiring_application.offer_response_date = offer.response_date
                offer.hiring_application.save()
            
            messages.success(request, 'Offer更新成功！')
            return redirect('hiring:application_detail', pk=offer.hiring_application.id)
    else:
        form = OfferLetterForm(instance=offer)
    return render(request, 'hiring/offer_form.html', {'form': form, 'application': offer.hiring_application})


def delete_offer_letter(request, pk):
    offer = get_object_or_404(OfferLetter, id=pk)
    application_id = offer.hiring_application.id
    offer.delete()
    messages.success(request, 'Offer删除成功！')
    return redirect('hiring:application_detail', pk=application_id)


class OnboardingPreparationListView(ListView):
    model = OnboardingPreparation
    template_name = 'hiring/onboarding_list.html'
    context_object_name = 'onboardings'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related(
            'hiring_application', 'hiring_application__resume'
        )
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset.order_by('-planned_completion_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        return context


class OnboardingPreparationDetailView(DetailView):
    model = OnboardingPreparation
    template_name = 'hiring/onboarding_detail.html'
    context_object_name = 'onboarding'


def create_onboarding_preparation(request, application_id):
    application = get_object_or_404(HiringApplication, id=application_id)
    try:
        onboarding = OnboardingPreparation.objects.get(hiring_application=application)
        messages.warning(request, '该录用申请已存在入职准备，将跳转到编辑页面。')
        return redirect('hiring:onboarding_update', pk=onboarding.id)
    except OnboardingPreparation.DoesNotExist:
        pass
    
    if request.method == 'POST':
        form = OnboardingPreparationForm(request.POST)
        if form.is_valid():
            onboarding = form.save(commit=False)
            onboarding.hiring_application = application
            onboarding.save()
            messages.success(request, '入职准备创建成功！')
            return redirect('hiring:application_detail', pk=application_id)
    else:
        form = OnboardingPreparationForm()
    return render(request, 'hiring/onboarding_form.html', {'form': form, 'application': application})


def update_onboarding_preparation(request, pk):
    onboarding = get_object_or_404(OnboardingPreparation, id=pk)
    if request.method == 'POST':
        form = OnboardingPreparationForm(request.POST, instance=onboarding)
        if form.is_valid():
            form.save()
            
            if onboarding.status == 'completed':
                onboarding.hiring_application.status = 'completed'
                onboarding.hiring_application.actual_entry_date = onboarding.actual_completion_date
                onboarding.hiring_application.save()
            
            messages.success(request, '入职准备更新成功！')
            return redirect('hiring:application_detail', pk=onboarding.hiring_application.id)
    else:
        form = OnboardingPreparationForm(instance=onboarding)
    return render(request, 'hiring/onboarding_form.html', {'form': form, 'application': onboarding.hiring_application})


def delete_onboarding_preparation(request, pk):
    onboarding = get_object_or_404(OnboardingPreparation, id=pk)
    application_id = onboarding.hiring_application.id
    onboarding.delete()
    messages.success(request, '入职准备删除成功！')
    return redirect('hiring:application_detail', pk=application_id)


def generate_offer_content(application):
    content = f"""尊敬的 {application.resume.name} 先生/女士：

您好！

经过面试评估，我们很高兴地通知您，您已通过我公司的面试，现正式向您发出录用邀请。

一、录用信息
- 录用岗位：{application.job_title}
- 所属部门：{application.department or application.position.department.name}
- 用工类型：{application.get_employment_type_display()}
- 预计入职日期：{application.expected_entry_date or '待定'}

二、薪资福利
- 基本工资：{application.basic_salary or '面议'}
- 绩效奖金：{application.performance_bonus or '根据公司绩效制度执行'}
- 其他福利：{application.other_benefits or '五险一金、带薪年假等'}

三、合同信息
- 合同期限：{application.contract_duration or '面议'} 年
- 试用期：{application.probation_period or '面议'} 个月

四、入职须知
1. 请您于收到本通知后 3 个工作日内确认是否接受此Offer
2. 入职时请携带以下材料：
   - 身份证原件及复印件
   - 学历证书、学位证书原件及复印件
   - 离职证明（如有）
   - 一寸免冠照片 3 张
   - 其他相关证明材料

如您有任何疑问，请随时与我们联系。

期待您的加入！

此致
敬礼

{application.approver or '人力资源部'}
{timezone.now().strftime('%Y年%m月%d日')}
"""
    return content


from django.utils import timezone
from django.db import models
