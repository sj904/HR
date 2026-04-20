from django.contrib import admin
from django.utils.html import format_html
from .models import (
    InterviewRound, Interviewer, InterviewDimension,
    InterviewSchedule, InterviewRecord, InterviewScore
)


class InterviewScoreInline(admin.TabularInline):
    model = InterviewScore
    extra = 0
    fields = ('interviewer', 'dimension', 'score', 'comment')


@admin.register(InterviewRound)
class InterviewRoundAdmin(admin.ModelAdmin):
    list_display = ('round_name', 'round_order', 'description', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('round_name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['round_order']


@admin.register(Interviewer)
class InterviewerAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'position', 'phone', 'email', 'is_active', 'interview_count')
    list_filter = ('department', 'is_active')
    search_fields = ('name', 'department', 'position', 'phone', 'email')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['department', 'name']

    def interview_count(self, obj):
        return obj.interview_schedules.count()
    interview_count.short_description = '面试次数'


@admin.register(InterviewDimension)
class InterviewDimensionAdmin(admin.ModelAdmin):
    list_display = (
        'dimension_name', 'dimension_code', 'description', 
        'max_score', 'weight', 'is_active', 'created_at'
    )
    list_filter = ('is_active',)
    search_fields = ('dimension_name', 'dimension_code', 'description')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['weight']


@admin.register(InterviewSchedule)
class InterviewScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'schedule_no', 'resume_name', 'resume_phone', 'interview_round',
        'interview_method_display', 'interview_date', 'interview_time',
        'interview_location', 'status_display', 'created_at'
    )
    list_filter = (
        'interview_round', 'interview_method', 'status', 
        'interview_date'
    )
    search_fields = (
        'schedule_no', 'resume__name', 'resume__phone', 
        'interview_location', 'preparation', 'remark'
    )
    readonly_fields = (
        'schedule_no', 'scheduled_time', 'created_at', 'updated_at'
    )
    filter_horizontal = ('interviewers',)
    ordering = ['-interview_date', '-interview_time']
    date_hierarchy = 'interview_date'
    raw_id_fields = ('recruitment_request', 'resume', 'interview_round', 'main_interviewer')

    fieldsets = (
        ('基本信息', {
            'fields': ('schedule_no', 'recruitment_request', 'resume')
        }),
        ('面试安排', {
            'fields': (
                'interview_round', 'interview_method', 
                'interview_date', 'interview_time', 
                'interview_location', 'online_link'
            )
        }),
        ('面试官', {
            'fields': ('interviewers', 'main_interviewer')
        }),
        ('状态', {
            'fields': ('status',)
        }),
        ('通知记录', {
            'fields': (
                'candidate_notified', 'candidate_notify_time',
                'interviewers_notified', 'interviewers_notify_time'
            )
        }),
        ('备注', {
            'fields': ('preparation', 'remark')
        }),
        ('时间信息', {
            'fields': ('scheduled_time', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def resume_name(self, obj):
        return obj.resume.name
    resume_name.short_description = '候选人姓名'

    def resume_phone(self, obj):
        return obj.resume.phone
    resume_phone.short_description = '联系电话'

    def interview_method_display(self, obj):
        return obj.get_interview_method_display()
    interview_method_display.short_description = '面试方式'

    def status_display(self, obj):
        status_colors = {
            'scheduled': '#007bff',
            'confirmed': '#17a2b8',
            'in_progress': '#ffc107',
            'completed': '#28a745',
            'cancelled': '#dc3545',
            'rescheduled': '#6c757d',
        }
        color = status_colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_status_display()
        )
    status_display.short_description = '状态'


@admin.register(InterviewRecord)
class InterviewRecordAdmin(admin.ModelAdmin):
    list_display = (
        'interview_schedule', 'resume_name', 'interview_date',
        'interview_duration', 'result_display', 'created_at'
    )
    list_filter = ('result', 'interview_date')
    search_fields = (
        'interview_schedule__schedule_no', 'interview_schedule__resume__name',
        'overall_impression', 'strengths', 'weaknesses', 'final_opinion'
    )
    readonly_fields = ('created_at', 'updated_at')
    inlines = [InterviewScoreInline]
    ordering = ['-created_at']
    date_hierarchy = 'interview_date'
    raw_id_fields = ('interview_schedule', 'next_round')

    fieldsets = (
        ('基本信息', {
            'fields': ('interview_schedule', 'interview_date', 'interview_duration')
        }),
        ('面试评价', {
            'fields': ('overall_impression', 'strengths', 'weaknesses')
        }),
        ('薪资和到岗', {
            'fields': ('expected_salary', 'negotiable', 'entry_time')
        }),
        ('面试结果', {
            'fields': ('result', 'final_opinion', 'interviewer_signature')
        }),
        ('下一步安排', {
            'fields': ('next_round', 'next_suggestion')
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
        return obj.interview_schedule.resume.name
    resume_name.short_description = '候选人姓名'

    def result_display(self, obj):
        result_colors = {
            'pass': '#28a745',
            'fail': '#dc3545',
            'pending': '#ffc107',
            're_interview': '#17a2b8',
        }
        color = result_colors.get(obj.result, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px;">{}</span>',
            color, obj.get_result_display()
        )
    result_display.short_description = '面试结果'


@admin.register(InterviewScore)
class InterviewScoreAdmin(admin.ModelAdmin):
    list_display = (
        'interview_record', 'interviewer', 'dimension', 
        'score_display', 'comment_preview', 'created_at'
    )
    list_filter = ('dimension',)
    search_fields = (
        'interview_record__interview_schedule__schedule_no',
        'interview_record__interview_schedule__resume__name',
        'interviewer__name', 'dimension__dimension_name', 'comment'
    )
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['interview_record', 'dimension']
    raw_id_fields = ('interview_record', 'interviewer', 'dimension')

    def score_display(self, obj):
        percentage = (obj.score / obj.dimension.max_score) * 100
        color = '#28a745' if percentage >= 80 else '#ffc107' if percentage >= 60 else '#dc3545'
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}/{} ({:.0f}%)</span>',
            color, obj.score, obj.dimension.max_score, percentage
        )
    score_display.short_description = '得分'

    def comment_preview(self, obj):
        return obj.comment[:30] + '...' if obj.comment and len(obj.comment) > 30 else obj.comment or '-'
    comment_preview.short_description = '评价说明'
