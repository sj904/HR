from django import forms
from .models import (
    HiringApplication, HiringApproval, OfferLetter, OnboardingPreparation
)


class HiringApplicationForm(forms.ModelForm):
    class Meta:
        model = HiringApplication
        fields = [
            'resume', 'position', 'recruitment_request', 'interview_record',
            'employment_type', 'department', 'job_title', 'job_level', 'report_to',
            'basic_salary', 'performance_bonus', 'allowance', 'total_salary',
            'salary_currency', 'salary_payment_cycle',
            'social_insurance_base', 'housing_fund_base', 'housing_fund_ratio',
            'other_benefits', 'contract_duration', 'probation_period',
            'probation_unit', 'probation_salary', 'work_location', 'work_time',
            'expected_entry_date', 'status', 'hiring_reason', 'remark',
            'application_date', 'approval_date', 'approver', 'approval_opinion',
            'offer_sent_date', 'offer_valid_until', 'offer_response_date',
            'actual_entry_date'
        ]
        widgets = {
            'resume': forms.Select(attrs={'class': 'form-select'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
            'recruitment_request': forms.Select(attrs={'class': 'form-select'}),
            'interview_record': forms.Select(attrs={'class': 'form-select'}),
            'employment_type': forms.Select(attrs={'class': 'form-select'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control'}),
            'job_level': forms.TextInput(attrs={'class': 'form-control'}),
            'report_to': forms.TextInput(attrs={'class': 'form-control'}),
            'basic_salary': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'performance_bonus': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'allowance': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'total_salary': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01', 'readonly': 'readonly'}),
            'salary_currency': forms.TextInput(attrs={'class': 'form-control'}),
            'salary_payment_cycle': forms.TextInput(attrs={'class': 'form-control'}),
            'social_insurance_base': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'housing_fund_base': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'housing_fund_ratio': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 1, 'step': '0.01'}),
            'other_benefits': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'contract_duration': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'probation_period': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'probation_unit': forms.Select(attrs={'class': 'form-select'}),
            'probation_salary': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'work_location': forms.TextInput(attrs={'class': 'form-control'}),
            'work_time': forms.TextInput(attrs={'class': 'form-control'}),
            'expected_entry_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'hiring_reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'application_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'approval_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'approver': forms.TextInput(attrs={'class': 'form-control'}),
            'approval_opinion': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'offer_sent_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'offer_valid_until': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'offer_response_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'actual_entry_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'resume': '简历',
            'position': '录用岗位',
            'recruitment_request': '招聘申请',
            'interview_record': '面试记录',
            'employment_type': '用工类型',
            'department': '所属部门',
            'job_title': '职位名称',
            'job_level': '职位级别',
            'report_to': '直接上级',
            'basic_salary': '基本工资',
            'performance_bonus': '绩效奖金',
            'allowance': '津贴',
            'total_salary': '薪资总额',
            'salary_currency': '薪资币种',
            'salary_payment_cycle': '薪资发放周期',
            'social_insurance_base': '社保基数',
            'housing_fund_base': '公积金基数',
            'housing_fund_ratio': '公积金比例',
            'other_benefits': '其他福利',
            'contract_duration': '合同期限(年)',
            'probation_period': '试用期',
            'probation_unit': '试用期单位',
            'probation_salary': '试用期薪资',
            'work_location': '工作地点',
            'work_time': '工作时间',
            'expected_entry_date': '预计入职日期',
            'status': '状态',
            'hiring_reason': '录用原因',
            'remark': '备注',
            'application_date': '申请日期',
            'approval_date': '审批日期',
            'approver': '审批人',
            'approval_opinion': '审批意见',
            'offer_sent_date': 'Offer发送日期',
            'offer_valid_until': 'Offer有效期至',
            'offer_response_date': '候选人回复日期',
            'actual_entry_date': '实际入职日期',
        }


class HiringApprovalForm(forms.ModelForm):
    class Meta:
        model = HiringApproval
        fields = [
            'approver', 'approver_position', 'approval_result',
            'approval_opinion', 'approval_date'
        ]
        widgets = {
            'approver': forms.TextInput(attrs={'class': 'form-control'}),
            'approver_position': forms.TextInput(attrs={'class': 'form-control'}),
            'approval_result': forms.Select(attrs={'class': 'form-select'}),
            'approval_opinion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'approval_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'approver': '审批人',
            'approver_position': '审批人职位',
            'approval_result': '审批结果',
            'approval_opinion': '审批意见',
            'approval_date': '审批日期',
        }


class OfferLetterForm(forms.ModelForm):
    class Meta:
        model = OfferLetter
        fields = [
            'offer_template', 'offer_content', 'status',
            'sent_date', 'sent_method', 'recipient_email',
            'response_date', 'response_result', 'response_content',
            'offer_attachment', 'remark'
        ]
        widgets = {
            'offer_template': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'offer_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 15}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'sent_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'sent_method': forms.TextInput(attrs={'class': 'form-control'}),
            'recipient_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'response_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'response_result': forms.TextInput(attrs={'class': 'form-control'}),
            'response_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'offer_attachment': forms.FileInput(attrs={'class': 'form-control'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        labels = {
            'offer_template': 'Offer模板内容',
            'offer_content': 'Offer内容',
            'status': '状态',
            'sent_date': '发送日期',
            'sent_method': '发送方式',
            'recipient_email': '收件人邮箱',
            'response_date': '回复日期',
            'response_result': '回复结果',
            'response_content': '回复内容',
            'offer_attachment': 'Offer附件',
            'remark': '备注',
        }


class OnboardingPreparationForm(forms.ModelForm):
    class Meta:
        model = OnboardingPreparation
        fields = [
            'status', 'desk_prepared', 'computer_prepared',
            'account_prepared', 'badge_prepared', 'welcome_kit_prepared',
            'other_preparations', 'hr_contact', 'it_contact',
            'admin_contact', 'department_contact', 'planned_completion_date',
            'actual_completion_date', 'remark'
        ]
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'desk_prepared': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'computer_prepared': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'account_prepared': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'badge_prepared': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'welcome_kit_prepared': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'other_preparations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'hr_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'it_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'admin_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'department_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'planned_completion_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'actual_completion_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        labels = {
            'status': '状态',
            'desk_prepared': '工位准备',
            'computer_prepared': '电脑准备',
            'account_prepared': '账号开通',
            'badge_prepared': '工牌制作',
            'welcome_kit_prepared': '入职礼包',
            'other_preparations': '其他准备',
            'hr_contact': 'HR联系人',
            'it_contact': 'IT联系人',
            'admin_contact': '行政联系人',
            'department_contact': '部门联系人',
            'planned_completion_date': '计划完成日期',
            'actual_completion_date': '实际完成日期',
            'remark': '备注',
        }
