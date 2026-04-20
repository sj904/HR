from django import forms
from .models import Department, Position, PositionQuota, PositionAdjustment


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'name': '部门名称',
            'description': '部门描述',
        }


class PositionForm(forms.ModelForm):
    class Meta:
        model = Position
        fields = [
            'department', 'position_name', 'position_code', 
            'position_level', 'job_description', 'requirements',
            'salary_range', 'status'
        ]
        widgets = {
            'department': forms.Select(attrs={'class': 'form-select'}),
            'position_name': forms.TextInput(attrs={'class': 'form-control'}),
            'position_code': forms.TextInput(attrs={'class': 'form-control'}),
            'position_level': forms.TextInput(attrs={'class': 'form-control'}),
            'job_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'salary_range': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'department': '所属部门',
            'position_name': '岗位名称',
            'position_code': '岗位编码',
            'position_level': '岗位级别',
            'job_description': '岗位职责',
            'requirements': '任职要求',
            'salary_range': '薪资范围',
            'status': '状态',
        }


class PositionQuotaForm(forms.ModelForm):
    class Meta:
        model = PositionQuota
        fields = [
            'position', 'current_quota', 'actual_people',
            'last_adjustment_date', 'last_adjustment_type',
            'last_adjustment_reason'
        ]
        widgets = {
            'position': forms.Select(attrs={'class': 'form-select'}),
            'current_quota': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'actual_people': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'last_adjustment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'last_adjustment_type': forms.Select(attrs={'class': 'form-select'}),
            'last_adjustment_reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'position': '岗位',
            'current_quota': '当前编制人数',
            'actual_people': '实际在岗人数',
            'last_adjustment_date': '最后调整日期',
            'last_adjustment_type': '最后调整类型',
            'last_adjustment_reason': '最后调整原因',
        }

    def clean(self):
        cleaned_data = super().clean()
        current_quota = cleaned_data.get('current_quota')
        actual_people = cleaned_data.get('actual_people')
        
        if current_quota is not None and actual_people is not None:
            if actual_people > current_quota:
                raise forms.ValidationError('实际在岗人数不能超过当前编制人数')
        
        return cleaned_data


class PositionAdjustmentForm(forms.ModelForm):
    class Meta:
        model = PositionAdjustment
        fields = [
            'position', 'adjustment_type', 'original_quota',
            'new_quota', 'reason', 'status', 'application_date',
            'approval_date', 'remark'
        ]
        widgets = {
            'position': forms.Select(attrs={'class': 'form-select'}),
            'adjustment_type': forms.Select(attrs={'class': 'form-select'}),
            'original_quota': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'readonly': 'readonly'}),
            'new_quota': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'required': 'required'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'application_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'approval_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'position': '岗位',
            'adjustment_type': '调整类型',
            'original_quota': '原编制人数',
            'new_quota': '新编制人数',
            'reason': '调整原因',
            'status': '状态',
            'application_date': '申请日期',
            'approval_date': '批准日期',
            'remark': '备注',
        }

    def clean(self):
        cleaned_data = super().clean()
        adjustment_type = cleaned_data.get('adjustment_type')
        original_quota = cleaned_data.get('original_quota')
        new_quota = cleaned_data.get('new_quota')
        
        if adjustment_type and original_quota is not None and new_quota is not None:
            if adjustment_type == 'add' and new_quota <= original_quota:
                raise forms.ValidationError('新增编制时，新编制人数必须大于原编制人数')
            elif adjustment_type == 'reduce' and new_quota >= original_quota:
                raise forms.ValidationError('减少编制时，新编制人数必须小于原编制人数')
            elif adjustment_type == 'adjust' and new_quota == original_quota:
                raise forms.ValidationError('调整编制时，新编制人数必须与原编制人数不同')
        
        status = cleaned_data.get('status')
        approval_date = cleaned_data.get('approval_date')
        
        if status == 'approved' and not approval_date:
            raise forms.ValidationError('批准状态需要填写批准日期')
        
        return cleaned_data
