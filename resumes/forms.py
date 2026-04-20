from django import forms
from .models import Resume, WorkExperience, EducationExperience, ProjectExperience


class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = [
            'name', 'gender', 'birthday', 'id_card', 'marital_status',
            'phone', 'email', 'address', 'emergency_contact', 'emergency_phone',
            'highest_education', 'major', 'graduation_school', 'graduation_date',
            'work_years', 'current_company', 'current_position', 'current_salary',
            'expected_salary', 'expected_position', 'expected_city', 'entry_time',
            'skills', 'certificates', 'languages', 'self_evaluation',
            'source', 'status', 'applied_position', 'resume_file', 'photo',
            'received_date', 'last_contact_date'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'birthday': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'id_card': forms.TextInput(attrs={'class': 'form-control'}),
            'marital_status': forms.Select(attrs={'class': 'form-select'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'emergency_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'emergency_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'highest_education': forms.Select(attrs={'class': 'form-select'}),
            'major': forms.TextInput(attrs={'class': 'form-control'}),
            'graduation_school': forms.TextInput(attrs={'class': 'form-control'}),
            'graduation_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'work_years': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'current_company': forms.TextInput(attrs={'class': 'form-control'}),
            'current_position': forms.TextInput(attrs={'class': 'form-control'}),
            'current_salary': forms.TextInput(attrs={'class': 'form-control'}),
            'expected_salary': forms.TextInput(attrs={'class': 'form-control'}),
            'expected_position': forms.TextInput(attrs={'class': 'form-control'}),
            'expected_city': forms.TextInput(attrs={'class': 'form-control'}),
            'entry_time': forms.TextInput(attrs={'class': 'form-control'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'certificates': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'languages': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'self_evaluation': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'source': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'applied_position': forms.Select(attrs={'class': 'form-select'}),
            'resume_file': forms.FileInput(attrs={'class': 'form-control'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'received_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'last_contact_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'name': '姓名',
            'gender': '性别',
            'birthday': '出生日期',
            'id_card': '身份证号',
            'marital_status': '婚姻状况',
            'phone': '手机号码',
            'email': '电子邮箱',
            'address': '现居地址',
            'emergency_contact': '紧急联系人',
            'emergency_phone': '紧急联系电话',
            'highest_education': '最高学历',
            'major': '专业',
            'graduation_school': '毕业院校',
            'graduation_date': '毕业日期',
            'work_years': '工作年限',
            'current_company': '当前公司',
            'current_position': '当前职位',
            'current_salary': '当前薪资',
            'expected_salary': '期望薪资',
            'expected_position': '期望职位',
            'expected_city': '期望城市',
            'entry_time': '到岗时间',
            'skills': '技能特长',
            'certificates': '证书资质',
            'languages': '语言能力',
            'self_evaluation': '自我评价',
            'source': '简历来源',
            'status': '状态',
            'applied_position': '应聘岗位',
            'resume_file': '简历附件',
            'photo': '照片',
            'received_date': '收到日期',
            'last_contact_date': '最后联系日期',
        }


class WorkExperienceForm(forms.ModelForm):
    class Meta:
        model = WorkExperience
        fields = [
            'company_name', 'position', 'start_date', 'end_date',
            'is_current', 'department', 'salary', 'responsibilities', 'achievements'
        ]
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'is_current': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'salary': forms.TextInput(attrs={'class': 'form-control'}),
            'responsibilities': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'achievements': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
        labels = {
            'company_name': '公司名称',
            'position': '职位',
            'start_date': '开始日期',
            'end_date': '结束日期',
            'is_current': '是否当前在职',
            'department': '部门',
            'salary': '薪资',
            'responsibilities': '工作职责',
            'achievements': '工作业绩',
        }


class EducationExperienceForm(forms.ModelForm):
    class Meta:
        model = EducationExperience
        fields = [
            'school_name', 'education_level', 'major', 'start_date',
            'end_date', 'degree', 'is_highest', 'achievements'
        ]
        widgets = {
            'school_name': forms.TextInput(attrs={'class': 'form-control'}),
            'education_level': forms.Select(attrs={'class': 'form-select'}),
            'major': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'degree': forms.TextInput(attrs={'class': 'form-control'}),
            'is_highest': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'achievements': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'school_name': '学校名称',
            'education_level': '学历层次',
            'major': '专业',
            'start_date': '开始日期',
            'end_date': '结束日期',
            'degree': '学位',
            'is_highest': '是否最高学历',
            'achievements': '在校表现',
        }


class ProjectExperienceForm(forms.ModelForm):
    class Meta:
        model = ProjectExperience
        fields = [
            'project_name', 'role', 'start_date', 'end_date',
            'project_description', 'responsibilities', 'achievements'
        ]
        widgets = {
            'project_name': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'project_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'responsibilities': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'achievements': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'project_name': '项目名称',
            'role': '担任角色',
            'start_date': '开始日期',
            'end_date': '结束日期',
            'project_description': '项目描述',
            'responsibilities': '职责描述',
            'achievements': '项目成果',
        }
