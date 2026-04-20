from django.contrib import admin
from django.utils.html import format_html
from .models import (
    HiringApplication, HiringApproval, OfferLetter, OnboardingPreparation
)


class HiringApprovalInline(admin.TabularInline):
    model = HiringApproval
    extra = 0
    fields = ('approval_level', 'approver', 'approver_position', 'approval_result', 'approval_opinion', 'approval_date')


@admin.register(HiringApplication)
class HiringApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'application_no', 'resume_name', 'resume_phone', 'position',
        'employment_type_display', 'total_salary', 'expected_entry_date',
        'status_display', 'application_date', 'created_at'
    )
    list_filter = (
        'employment_type', 'status', 'position__department',
        'application_date'
    )
    search_fields = (
        'application_no', 'resume__name', 'resume__phone',
        'position__position_name', 'job_title', 'hiring_reason', 'remark'
    )
    readonly_fields = (
        'application_no', 'total_salary', 'created_at', 'updated_at'
    )
    inlines = [HiringApprovalInline]
    ordering = ['-created_at']
    date_hierarchy = 'application_date'
    raw_id_fields = (
        'resume', 'position', 'recruitment_request', 'interview_record'
    )

    fieldsets = (
        ('基本信息', {
            'fields': (
                'application_no', 'resume', 'position', 
                'recruitment_request', 'interview_record'
            )
        }),
        ('录用信息', {
            'fields': (
                'employment_type', 'department', 'job_title', 
                'job_level', 'report_to'
            )
        }),
        ('薪资福利', {
            'fields': (
                'basic_salary', 'performance_bonus', 'allowance',
                'total_salary', 'salary_currency', 'salary_payment_cycle'
            )
        }),
        ('社保福利', {
            'fields': (
                'social_insurance_base', 'housing_fund_base',
                'housing_fund_ratio', 'other_benefits'
            )
        }),
        ('合同信息', {
            'fields': (
                'contract_duration', 'probation_period', 
                'probation_unit', 'probation_salary'
            )
        }),
        ('工作信息', {
            'fields': (
                'work_location', 'work_time', 'expected_entry_date'
            )
        }),
        ('状态和审批', {
            'fields': (
                'status', 'hiring_reason', 'remark',
                'application_date', 'approval_date', 'approver', 'approval_opinion'
            )
        }),
        ('Offer 相关', {
            'fields': (
                'offer_sent_date', 'offer_valid_until',
                'offer_response_date', 'actual_entry_date'
            )
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def resume_name(self, obj):
        return obj.resume.name
    resume_name.short_description = '候选人姓名'

    def resume_phone(self, obj):
        return obj.resume.phone
    resume_phone.short_description = '联系电话'

    def employment_type_display(self, obj):
        return obj.get_employment_type_display()
    employment_type_display.short_description = '用工类型'

    def status_display(self, obj):
        status_colors = {
            'draft': '#6c757d',
            'pending': '#ffc107',
            'approved': '#28a745',
            'rejected': '#dc3545',
            'offer_sent': '#17a2b8',
            'accepted': '#28a745',
            'declined': '#dc3545',
            'completed': '#28a745',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '状态'


@admin.register(HiringApproval)
class HiringApprovalAdmin(admin.ModelAdmin):
    list_display = (
        'hiring_application', 'approval_level', 'approver',
        'approver_position', 'approval_result_display', 
        'approval_date', 'is_current'
    )
    list_filter = ('approval_result', 'is_current', 'approval_level')
    search_fields = (
        'hiring_application__application_no', 'approver',
        'approver_position', 'approval_opinion'
    )
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['hiring_application', 'approval_level']
    raw_id_fields = ('hiring_application',)

    def approval_result_display(self, obj):
        result_colors = {
            'pending': '#ffc107',
            'approved': '#28a745',
            'rejected': '#dc3545',
            'returned': '#ffc107',
        }
        color = result_colors.get(obj.approval_result, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_approval_result_display()
        )
    approval_result_display.short_description = '审批结果'


@admin.register(OfferLetter)
class OfferLetterAdmin(admin.ModelAdmin):
    list_display = (
        'offer_no', 'hiring_application', 'resume_name',
        'status_display', 'sent_date', 'offer_valid_until',
        'response_date', 'created_at'
    )
    list_filter = ('status', 'sent_date')
    search_fields = (
        'offer_no', 'hiring_application__application_no',
        'hiring_application__resume__name', 'offer_content',
        'response_content'
    )
    readonly_fields = ('offer_no', 'created_at', 'updated_at')
    ordering = ['-created_at']
    date_hierarchy = 'sent_date'
    raw_id_fields = ('hiring_application',)

    fieldsets = (
        ('基本信息', {
            'fields': ('offer_no', 'hiring_application')
        }),
        ('Offer内容', {
            'fields': ('offer_template', 'offer_content', 'offer_attachment')
        }),
        ('发送信息', {
            'fields': (
                'sent_date', 'sent_method', 'recipient_email'
            )
        }),
        ('回复信息', {
            'fields': (
                'response_date', 'response_result', 'response_content'
            )
        }),
        ('状态和备注', {
            'fields': ('status', 'remark')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def resume_name(self, obj):
        return obj.hiring_application.resume.name
    resume_name.short_description = '候选人姓名'

    def status_display(self, obj):
        status_colors = {
            'draft': '#6c757d',
            'sent': '#007bff',
            'accepted': '#28a745',
            'declined': '#dc3545',
            'expired': '#6c757d',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '状态'


@admin.register(OnboardingPreparation)
class OnboardingPreparationAdmin(admin.ModelAdmin):
    list_display = (
        'preparation_no', 'hiring_application', 'resume_name',
        'status_display', 'planned_completion_date',
        'actual_completion_date', 'created_at'
    )
    list_filter = (
        'status', 'desk_prepared', 'computer_prepared',
        'account_prepared', 'badge_prepared', 'welcome_kit_prepared'
    )
    search_fields = (
        'preparation_no', 'hiring_application__application_no',
        'hiring_application__resume__name', 'other_preparations', 'remark'
    )
    readonly_fields = ('preparation_no', 'created_at', 'updated_at')
    ordering = ['-created_at']
    date_hierarchy = 'planned_completion_date'
    raw_id_fields = ('hiring_application',)

    fieldsets = (
        ('基本信息', {
            'fields': ('preparation_no', 'hiring_application', 'status')
        }),
        ('入职准备事项', {
            'fields': (
                'desk_prepared', 'computer_prepared', 'account_prepared',
                'badge_prepared', 'welcome_kit_prepared', 'other_preparations'
            )
        }),
        ('负责人', {
            'fields': (
                'hr_contact', 'it_contact', 'admin_contact', 'department_contact'
            )
        }),
        ('时间安排', {
            'fields': ('planned_completion_date', 'actual_completion_date')
        }),
        ('备注', {
            'fields': ('remark',)
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def resume_name(self, obj):
        return obj.hiring_application.resume.name
    resume_name.short_description = '候选人姓名'

    def status_display(self, obj):
        status_colors = {
            'pending': '#ffc107',
            'in_progress': '#007bff',
            'completed': '#28a745',
            'cancelled': '#dc3545',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '状态'
