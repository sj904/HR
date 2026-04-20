from django.contrib import admin
from django.utils.html import format_html
from .models import RecruitmentRequest, RecruitmentProgress, ResumeScreening


class RecruitmentProgressInline(admin.TabularInline):
    model = RecruitmentProgress
    extra = 0
    fields = ('progress_date', 'progress_content', 'next_step')


class ResumeScreeningInline(admin.TabularInline):
    model = ResumeScreening
    extra = 0
    fields = ('resume', 'screening_date', 'status', 'screening_opinion')
    readonly_fields = ('screening_date',)


@admin.register(RecruitmentRequest)
class RecruitmentRequestAdmin(admin.ModelAdmin):
    list_display = (
        'request_no', 'position', 'recruitment_type_display', 
        'urgency_display', 'required_count', 'recruited_count', 
        'remaining_count', 'status_display', 'application_date',
        'expected_entry_date'
    )
    list_filter = (
        'recruitment_type', 'urgency', 'status', 'position__department',
        'application_date'
    )
    search_fields = (
        'request_no', 'position__position_name', 'reason', 
        'education_requirement', 'skill_requirement'
    )
    readonly_fields = (
        'request_no', 'remaining_count', 'created_at', 'updated_at'
    )
    inlines = [RecruitmentProgressInline, ResumeScreeningInline]
    ordering = ['-created_at']
    date_hierarchy = 'application_date'
    raw_id_fields = ('position', 'position_quota')

    fieldsets = (
        ('基本信息', {
            'fields': ('request_no', 'position', 'position_quota')
        }),
        ('招聘信息', {
            'fields': (
                'recruitment_type', 'urgency', 'required_count', 
                'recruited_count', 'remaining_count'
            )
        }),
        ('招聘要求', {
            'fields': (
                'reason', 'education_requirement', 'experience_requirement',
                'skill_requirement', 'age_requirement', 'gender_requirement'
            )
        }),
        ('薪资福利', {
            'fields': ('salary_range', 'benefits')
        }),
        ('时间安排', {
            'fields': (
                'expected_entry_date', 'start_date', 'end_date'
            )
        }),
        ('招聘渠道', {
            'fields': ('recruitment_channels',)
        }),
        ('审批状态', {
            'fields': ('status', 'application_date', 'approval_date', 'remark')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def recruitment_type_display(self, obj):
        return obj.get_recruitment_type_display()
    recruitment_type_display.short_description = '招聘类型'

    def urgency_display(self, obj):
        urgency_colors = {
            'normal': '#6c757d',
            'urgent': '#ffc107',
            'very_urgent': '#dc3545',
        }
        color = urgency_colors.get(obj.urgency, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_urgency_display()
        )
    urgency_display.short_description = '紧急程度'

    def status_display(self, obj):
        status_colors = {
            'draft': '#6c757d',
            'pending': '#ffc107',
            'approved': '#28a745',
            'rejected': '#dc3545',
            'completed': '#17a2b8',
            'cancelled': '#6c757d',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '状态'


@admin.register(RecruitmentProgress)
class RecruitmentProgressAdmin(admin.ModelAdmin):
    list_display = (
        'recruitment_request', 'progress_date', 'progress_content_preview',
        'created_at'
    )
    list_filter = ('progress_date',)
    search_fields = (
        'recruitment_request__request_no', 'progress_content', 
        'next_step', 'remark'
    )
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-progress_date', '-created_at']
    date_hierarchy = 'progress_date'

    def progress_content_preview(self, obj):
        return obj.progress_content[:50] + '...' if len(obj.progress_content) > 50 else obj.progress_content
    progress_content_preview.short_description = '进度内容预览'


@admin.register(ResumeScreening)
class ResumeScreeningAdmin(admin.ModelAdmin):
    list_display = (
        'recruitment_request', 'resume_name', 'resume_phone',
        'screening_date', 'status_display', 'screening_person'
    )
    list_filter = ('status', 'screening_date')
    search_fields = (
        'recruitment_request__request_no', 'resume__name', 
        'resume__phone', 'screening_opinion'
    )
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-screening_date', '-created_at']
    date_hierarchy = 'screening_date'
    raw_id_fields = ('recruitment_request', 'resume')

    def resume_name(self, obj):
        return obj.resume.name
    resume_name.short_description = '候选人姓名'

    def resume_phone(self, obj):
        return obj.resume.phone
    resume_phone.short_description = '联系电话'

    def status_display(self, obj):
        status_colors = {
            'pending': '#ffc107',
            'pass': '#28a745',
            'reject': '#dc3545',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '筛选状态'
