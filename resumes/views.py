from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Resume, WorkExperience, EducationExperience, ProjectExperience, ResumeTag
from positions.models import Position
from .forms import ResumeForm, WorkExperienceForm, EducationExperienceForm, ProjectExperienceForm


class ResumeListView(ListView):
    model = Resume
    template_name = 'resumes/resume_list.html'
    context_object_name = 'resumes'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related('applied_position')
        status = self.request.GET.get('status')
        source = self.request.GET.get('source')
        highest_education = self.request.GET.get('highest_education')
        applied_position = self.request.GET.get('applied_position')
        search = self.request.GET.get('search')
        
        if status:
            queryset = queryset.filter(status=status)
        if source:
            queryset = queryset.filter(source=source)
        if highest_education:
            queryset = queryset.filter(highest_education=highest_education)
        if applied_position:
            queryset = queryset.filter(applied_position_id=applied_position)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | 
                Q(phone__icontains=search) | 
                Q(email__icontains=search) |
                Q(major__icontains=search)
            )
        
        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['positions'] = Position.objects.filter(status='active')
        context['current_status'] = self.request.GET.get('status', '')
        context['current_source'] = self.request.GET.get('source', '')
        context['current_highest_education'] = self.request.GET.get('highest_education', '')
        context['current_applied_position'] = self.request.GET.get('applied_position', '')
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ResumeDetailView(DetailView):
    model = Resume
    template_name = 'resumes/resume_detail.html'
    context_object_name = 'resume'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['work_experiences'] = WorkExperience.objects.filter(
            resume=self.object
        ).order_by('-start_date')
        context['education_experiences'] = EducationExperience.objects.filter(
            resume=self.object
        ).order_by('-start_date')
        context['project_experiences'] = ProjectExperience.objects.filter(
            resume=self.object
        ).order_by('-start_date')
        context['positions'] = Position.objects.filter(status='active')
        return context


class ResumeCreateView(CreateView):
    model = Resume
    form_class = ResumeForm
    template_name = 'resumes/resume_form.html'
    success_url = reverse_lazy('resumes:resume_list')

    def form_valid(self, form):
        messages.success(self.request, '简历创建成功！')
        return super().form_valid(form)


class ResumeUpdateView(UpdateView):
    model = Resume
    form_class = ResumeForm
    template_name = 'resumes/resume_form.html'
    success_url = reverse_lazy('resumes:resume_list')

    def form_valid(self, form):
        messages.success(self.request, '简历更新成功！')
        return super().form_valid(form)


class ResumeDeleteView(DeleteView):
    model = Resume
    template_name = 'resumes/resume_confirm_delete.html'
    success_url = reverse_lazy('resumes:resume_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '简历删除成功！')
        return super().delete(request, *args, **kwargs)


def add_work_experience(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    if request.method == 'POST':
        form = WorkExperienceForm(request.POST)
        if form.is_valid():
            work_exp = form.save(commit=False)
            work_exp.resume = resume
            work_exp.save()
            messages.success(request, '工作经历添加成功！')
            return redirect('resumes:resume_detail', pk=resume_id)
    else:
        form = WorkExperienceForm()
    return render(request, 'resumes/work_experience_form.html', {'form': form, 'resume': resume})


def edit_work_experience(request, pk):
    work_exp = get_object_or_404(WorkExperience, id=pk)
    if request.method == 'POST':
        form = WorkExperienceForm(request.POST, instance=work_exp)
        if form.is_valid():
            form.save()
            messages.success(request, '工作经历更新成功！')
            return redirect('resumes:resume_detail', pk=work_exp.resume.id)
    else:
        form = WorkExperienceForm(instance=work_exp)
    return render(request, 'resumes/work_experience_form.html', {'form': form, 'resume': work_exp.resume})


def delete_work_experience(request, pk):
    work_exp = get_object_or_404(WorkExperience, id=pk)
    resume_id = work_exp.resume.id
    work_exp.delete()
    messages.success(request, '工作经历删除成功！')
    return redirect('resumes:resume_detail', pk=resume_id)


def add_education_experience(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    if request.method == 'POST':
        form = EducationExperienceForm(request.POST)
        if form.is_valid():
            edu_exp = form.save(commit=False)
            edu_exp.resume = resume
            edu_exp.save()
            messages.success(request, '教育经历添加成功！')
            return redirect('resumes:resume_detail', pk=resume_id)
    else:
        form = EducationExperienceForm()
    return render(request, 'resumes/education_experience_form.html', {'form': form, 'resume': resume})


def edit_education_experience(request, pk):
    edu_exp = get_object_or_404(EducationExperience, id=pk)
    if request.method == 'POST':
        form = EducationExperienceForm(request.POST, instance=edu_exp)
        if form.is_valid():
            form.save()
            messages.success(request, '教育经历更新成功！')
            return redirect('resumes:resume_detail', pk=edu_exp.resume.id)
    else:
        form = EducationExperienceForm(instance=edu_exp)
    return render(request, 'resumes/education_experience_form.html', {'form': form, 'resume': edu_exp.resume})


def delete_education_experience(request, pk):
    edu_exp = get_object_or_404(EducationExperience, id=pk)
    resume_id = edu_exp.resume.id
    edu_exp.delete()
    messages.success(request, '教育经历删除成功！')
    return redirect('resumes:resume_detail', pk=resume_id)


def add_project_experience(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    if request.method == 'POST':
        form = ProjectExperienceForm(request.POST)
        if form.is_valid():
            proj_exp = form.save(commit=False)
            proj_exp.resume = resume
            proj_exp.save()
            messages.success(request, '项目经历添加成功！')
            return redirect('resumes:resume_detail', pk=resume_id)
    else:
        form = ProjectExperienceForm()
    return render(request, 'resumes/project_experience_form.html', {'form': form, 'resume': resume})


def edit_project_experience(request, pk):
    proj_exp = get_object_or_404(ProjectExperience, id=pk)
    if request.method == 'POST':
        form = ProjectExperienceForm(request.POST, instance=proj_exp)
        if form.is_valid():
            form.save()
            messages.success(request, '项目经历更新成功！')
            return redirect('resumes:resume_detail', pk=proj_exp.resume.id)
    else:
        form = ProjectExperienceForm(instance=proj_exp)
    return render(request, 'resumes/project_experience_form.html', {'form': form, 'resume': proj_exp.resume})


def delete_project_experience(request, pk):
    proj_exp = get_object_or_404(ProjectExperience, id=pk)
    resume_id = proj_exp.resume.id
    proj_exp.delete()
    messages.success(request, '项目经历删除成功！')
    return redirect('resumes:resume_detail', pk=resume_id)


def update_resume_status(request, pk):
    resume = get_object_or_404(Resume, id=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status:
            resume.status = new_status
            resume.save()
            messages.success(request, '简历状态更新成功！')
    return redirect('resumes:resume_detail', pk=pk)
