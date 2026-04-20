from django import forms
from .models import RecruitmentRequest, RecruitmentProgress, ResumeScreening


class RecruitmentRequestForm(forms.ModelForm):
    class Meta:
        model = RecruitmentRequest
        fields = [
            'position', 'position_quota', 'recruitment_type', 'urgency',
            'required_count', 'recruited_count', 'reason',
            'education_requirement', 'experience_requirement', 'skill_requirement',
            'age_requirement', 'gender_requirement', 'salary_range', 'benefits',
            'expected_entry_date', 'start_date', 'end_date', 'recruitment_channels',
            'status', 'application_date', 'approval_date', 'remark'
        ]
        widgets = {
            'position': forms.Select(attrs={'class': 'form-select'}),
            'position_quota': forms.Select(attrs={'class': 'form-select'}),
            'recruitment_type': forms.Select(attrs={'class': 'form-select'}),
            'urgency': forms.Select(attrs={'class': 'form-select'}),
            'required_count': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'recruited_count': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'education_requirement': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_requirement': forms.TextInput(attrs={'class': 'form-control'}),
            'skill_requirement': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'age_requirement': forms.TextInput(attrs={'class': 'form-control'}),
            'gender_requirement': forms.TextInput(attrs={'class': 'form-control'}),
            'salary_range': forms.TextInput(attrs={'class': 'form-control'}),
            'benefits': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'expected_entry_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'recruitment_channels': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'application_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'approval_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'position': '招聘岗位',
            'position_quota': '岗位编制',
            'recruitment_type': '招聘类型',
            'urgency': '紧急程度',
            'required_count': '需求人数',
            'recruited_count': '已招人数',
            'reason': '招聘原因',
            'education_requirement': '学历要求',
            'experience_requirement': '工作经验要求',
            'skill_requirement': '技能要求',
            'age_requirement': '年龄要求',
            'gender_requirement': '性别要求',
            'salary_range': '薪资范围',
            'benefits': '福利待遇',
            'expected_entry_date': '期望到岗日期',
            'start_date': '招聘开始日期',
            'end_date': '招聘结束日期',
            'recruitment_channels': '招聘渠道建议',
            'status': '状态',
            'application_date': '申请日期',
            'approval_date': '审批日期',
            'remark': '备注',
        }

    def clean(self):
        cleaned_data = super().clean()
        required_count = cleaned_data.get('required_count')
        recruited_count = cleaned_data.get('recruited_count')
        
        if required_count is not None and recruited_count is not None:
            if recruited_count > required_count:
                raise forms.ValidationError('已招人数不能超过需求人数')
        
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if start_date and end_date and start_date > end_date:
            raise forms.ValidationError('招聘开始日期不能晚于结束日期')
        
        return cleaned_data


class RecruitmentProgressForm(forms.ModelForm):
    class Meta:
        model = RecruitmentProgress
        fields = [
            'progress_date', 'progress_content', 'next_step', 'remark'
        ]
        widgets = {
            'progress_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'progress_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'next_step': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        labels = {
            'progress_date': '进度日期',
            'progress_content': '进度内容',
            'next_step': '下一步计划',
            'remark': '备注',
        }


class ResumeScreeningForm(forms.ModelForm):
    class Meta:
        model = ResumeScreening
        fields = [
            'resume', 'screening_date', 'status', 'screening_opinion',
            'screening_person', 'remark'
        ]
        widgets = {
            'resume': forms.Select(attrs={'class': 'form-select'}),
            'screening_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'screening_opinion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'screening_person': forms.TextInput(attrs={'class': 'form-control'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        labels = {
            'resume': '简历',
            'screening_date': '筛选日期',
            'status': '筛选状态',
            'screening_opinion': '筛选意见',
            'screening_person': '筛选人',
            'remark': '备注',
        }
