from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Resume, WorkExperience, EducationExperience, 
    ProjectExperience, ResumeTag, ResumeTagRelation
)


class WorkExperienceInline(admin.TabularInline):
    model = WorkExperience
    extra = 0
    fields = ('company_name', 'position', 'start_date', 'end_date', 'is_current', 'salary')


class EducationExperienceInline(admin.TabularInline):
    model = EducationExperience
    extra = 0
    fields = ('school_name', 'education_level', 'major', 'start_date', 'end_date', 'is_highest')


class ProjectExperienceInline(admin.TabularInline):
    model = ProjectExperience
    extra = 0
    fields = ('project_name', 'role', 'start_date', 'end_date')


class ResumeTagRelationInline(admin.TabularInline):
    model = ResumeTagRelation
    extra = 0
    fields = ('tag',)


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'gender_display', 'age', 'phone', 'email', 
        'highest_education_display', 'major', 'expected_salary',
        'status_display', 'source_display', 'applied_position',
        'received_date', 'photo_thumbnail'
    )
    list_filter = (
        'gender', 'highest_education', 'status', 'source',
        'applied_position', 'received_date'
    )
    search_fields = (
        'name', 'phone', 'email', 'id_card', 'major', 
        'graduation_school', 'current_company', 'skills'
    )
    readonly_fields = ('created_at', 'updated_at', 'age')
    inlines = [WorkExperienceInline, EducationExperienceInline, ProjectExperienceInline, ResumeTagRelationInline]
    ordering = ['-created_at']
    date_hierarchy = 'received_date'
    filter_horizontal = ('applied_position',)

    fieldsets = (
        ('基本信息', {
            'fields': (
                'name', 'gender', 'birthday', 'age', 'id_card', 
                'marital_status', 'phone', 'email', 'address',
                'emergency_contact', 'emergency_phone', 'photo'
            )
        }),
        ('教育背景', {
            'fields': (
                'highest_education', 'major', 'graduation_school', 
                'graduation_date'
            )
        }),
        ('工作经历', {
            'fields': (
                'work_years', 'current_company', 'current_position',
                'current_salary', 'expected_salary'
            )
        }),
        ('求职意向', {
            'fields': (
                'expected_position', 'expected_city', 'entry_time'
            )
        }),
        ('技能和评价', {
            'fields': (
                'skills', 'certificates', 'languages', 'self_evaluation'
            )
        }),
        ('简历状态', {
            'fields': (
                'source', 'status', 'applied_position', 'resume_file',
                'received_date', 'last_contact_date'
            )
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def gender_display(self, obj):
        color = '#007bff' if obj.gender == 'male' else '#ff69b4' if obj.gender == 'female' else '#6c757d'
        return format_html('<span style="color: {};">{}</span>', color, obj.get_gender_display())
    gender_display.short_description = '性别'

    def highest_education_display(self, obj):
        return obj.get_highest_education_display()
    highest_education_display.short_description = '最高学历'

    def status_display(self, obj):
        status_colors = {
            'new': '#28a745',
            'screening': '#007bff',
            'interview': '#ffc107',
            'hired': '#17a2b8',
            'rejected': '#dc3545',
            'on_hold': '#6c757d',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '状态'

    def source_display(self, obj):
        return obj.get_source_display()
    source_display.short_description = '简历来源'

    def photo_thumbnail(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="width: 40px; height: 40px; border-radius: 50%;" />', obj.photo.url)
        return '-'
    photo_thumbnail.short_description = '照片'


@admin.register(WorkExperience)
class WorkExperienceAdmin(admin.ModelAdmin):
    list_display = (
        'resume', 'company_name', 'position', 'start_date', 
        'end_date', 'is_current', 'salary'
    )
    list_filter = ('is_current', 'start_date')
    search_fields = ('resume__name', 'company_name', 'position')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-start_date']


@admin.register(EducationExperience)
class EducationExperienceAdmin(admin.ModelAdmin):
    list_display = (
        'resume', 'school_name', 'education_level_display', 
        'major', 'start_date', 'end_date', 'is_highest'
    )
    list_filter = ('education_level', 'is_highest')
    search_fields = ('resume__name', 'school_name', 'major')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-start_date']

    def education_level_display(self, obj):
        return obj.get_education_level_display()
    education_level_display.short_description = '学历层次'


@admin.register(ProjectExperience)
class ProjectExperienceAdmin(admin.ModelAdmin):
    list_display = (
        'resume', 'project_name', 'role', 'start_date', 'end_date'
    )
    search_fields = ('resume__name', 'project_name', 'role')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-start_date']


@admin.register(ResumeTag)
class ResumeTagAdmin(admin.ModelAdmin):
    list_display = ('name', 'color_display', 'description', 'resume_count', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)
    ordering = ['name']

    def color_display(self, obj):
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            obj.color, obj.name
        )
    color_display.short_description = '标签颜色'

    def resume_count(self, obj):
        return obj.resume_relations.count()
    resume_count.short_description = '关联简历数'
