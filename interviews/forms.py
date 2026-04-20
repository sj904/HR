from django import forms
from .models import (
    InterviewRound, Interviewer, InterviewDimension,
    InterviewSchedule, InterviewRecord, InterviewScore
)


class InterviewRoundForm(forms.ModelForm):
    class Meta:
        model = InterviewRound
        fields = ['round_name', 'round_order', 'description', 'is_active']
        widgets = {
            'round_name': forms.TextInput(attrs={'class': 'form-control'}),
            'round_order': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'round_name': '轮次名称',
            'round_order': '轮次顺序',
            'description': '描述',
            'is_active': '是否启用',
        }


class InterviewerForm(forms.ModelForm):
    class Meta:
        model = Interviewer
        fields = ['name', 'department', 'position', 'phone', 'email', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'name': '面试官姓名',
            'department': '所属部门',
            'position': '职位',
            'phone': '联系电话',
            'email': '电子邮箱',
            'is_active': '是否在职',
        }


class InterviewDimensionForm(forms.ModelForm):
    class Meta:
        model = InterviewDimension
        fields = [
            'dimension_name', 'dimension_code', 'description',
            'max_score', 'weight', 'is_active'
        ]
        widgets = {
            'dimension_name': forms.TextInput(attrs={'class': 'form-control'}),
            'dimension_code': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'max_score': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'dimension_name': '评价维度',
            'dimension_code': '维度编码',
            'description': '维度说明',
            'max_score': '满分',
            'weight': '权重',
            'is_active': '是否启用',
        }


class InterviewScheduleForm(forms.ModelForm):
    class Meta:
        model = InterviewSchedule
        fields = [
            'recruitment_request', 'resume', 'interview_round',
            'interview_method', 'interview_date', 'interview_time',
            'interview_location', 'online_link', 'interviewers',
            'main_interviewer', 'status', 'preparation', 'remark'
        ]
        widgets = {
            'recruitment_request': forms.Select(attrs={'class': 'form-select'}),
            'resume': forms.Select(attrs={'class': 'form-select'}),
            'interview_round': forms.Select(attrs={'class': 'form-select'}),
            'interview_method': forms.Select(attrs={'class': 'form-select'}),
            'interview_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'interview_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'interview_location': forms.TextInput(attrs={'class': 'form-control'}),
            'online_link': forms.URLInput(attrs={'class': 'form-control'}),
            'interviewers': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 5}),
            'main_interviewer': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'preparation': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'recruitment_request': '招聘申请',
            'resume': '简历',
            'interview_round': '面试轮次',
            'interview_method': '面试方式',
            'interview_date': '面试日期',
            'interview_time': '面试时间',
            'interview_location': '面试地点',
            'online_link': '线上链接',
            'interviewers': '面试官',
            'main_interviewer': '主面试官',
            'status': '状态',
            'preparation': '面试准备',
            'remark': '备注',
        }


class InterviewRecordForm(forms.ModelForm):
    class Meta:
        model = InterviewRecord
        fields = [
            'interview_schedule', 'interview_date', 'interview_duration',
            'overall_impression', 'strengths', 'weaknesses',
            'expected_salary', 'negotiable', 'entry_time',
            'result', 'final_opinion', 'interviewer_signature',
            'next_round', 'next_suggestion', 'remark'
        ]
        widgets = {
            'interview_schedule': forms.Select(attrs={'class': 'form-select', 'readonly': 'readonly'}),
            'interview_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'interview_duration': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'overall_impression': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'strengths': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'weaknesses': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'expected_salary': forms.TextInput(attrs={'class': 'form-control'}),
            'negotiable': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'entry_time': forms.TextInput(attrs={'class': 'form-control'}),
            'result': forms.Select(attrs={'class': 'form-select'}),
            'final_opinion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'interviewer_signature': forms.TextInput(attrs={'class': 'form-control'}),
            'next_round': forms.Select(attrs={'class': 'form-select'}),
            'next_suggestion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        labels = {
            'interview_schedule': '面试安排',
            'interview_date': '实际面试日期',
            'interview_duration': '面试时长(分钟)',
            'overall_impression': '整体印象',
            'strengths': '优势',
            'weaknesses': '不足',
            'expected_salary': '期望薪资',
            'negotiable': '薪资可谈',
            'entry_time': '到岗时间',
            'result': '面试结果',
            'final_opinion': '最终意见',
            'interviewer_signature': '面试官签字',
            'next_round': '下一轮次',
            'next_suggestion': '下一步建议',
            'remark': '备注',
        }


class InterviewScoreForm(forms.ModelForm):
    class Meta:
        model = InterviewScore
        fields = ['interviewer', 'dimension', 'score', 'comment']
        widgets = {
            'interviewer': forms.Select(attrs={'class': 'form-select'}),
            'dimension': forms.Select(attrs={'class': 'form-select'}),
            'score': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'interviewer': '面试官',
            'dimension': '评价维度',
            'score': '得分',
            'comment': '评价说明',
        }
