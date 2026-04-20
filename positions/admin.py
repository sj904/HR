from django.contrib import admin
from django.utils.html import format_html
from .models import Department, Position, PositionQuota, PositionAdjustment


class PositionInline(admin.TabularInline):
    model = Position
    extra = 0
    fields = ('position_name', 'position_code', 'position_level', 'status')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'position_count', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    inlines = [PositionInline]
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['name']

    def position_count(self, obj):
        return obj.positions.count()
    position_count.short_description = '岗位数量'


class PositionQuotaInline(admin.StackedInline):
    model = PositionQuota
    can_delete = False
    readonly_fields = ('vacancy',)


class PositionAdjustmentInline(admin.TabularInline):
    model = PositionAdjustment
    extra = 0
    fields = ('adjustment_type', 'original_quota', 'new_quota', 'adjustment_amount', 'status', 'application_date')
    readonly_fields = ('adjustment_amount',)


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = (
        'position_name', 'position_code', 'department', 'position_level', 
        'salary_range', 'status', 'quota_info', 'created_at'
    )
    list_filter = ('department', 'status', 'position_level')
    search_fields = ('position_name', 'position_code', 'job_description')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [PositionQuotaInline, PositionAdjustmentInline]
    ordering = ['department', 'position_name']

    def quota_info(self, obj):
        try:
            quota = obj.quota
            return format_html(
                '<b>编制:</b> {}人<br/><b>在岗:</b> {}人<br/><b>空缺:</b> {}人',
                quota.current_quota, quota.actual_people, quota.vacancy
            )
        except:
            return '-'
    quota_info.short_description = '编制信息'


@admin.register(PositionQuota)
class PositionQuotaAdmin(admin.ModelAdmin):
    list_display = (
        'position', 'current_quota', 'actual_people', 'vacancy',
        'last_adjustment_date', 'last_adjustment_type'
    )
    list_filter = ('last_adjustment_type',)
    search_fields = ('position__position_name', 'position__position_code')
    readonly_fields = ('vacancy', 'created_at', 'updated_at')
    ordering = ['position__department', 'position__position_name']

    fieldsets = (
        ('基本信息', {
            'fields': ('position',)
        }),
        ('编制信息', {
            'fields': ('current_quota', 'actual_people', 'vacancy')
        }),
        ('调整记录', {
            'fields': ('last_adjustment_date', 'last_adjustment_type', 'last_adjustment_reason')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PositionAdjustment)
class PositionAdjustmentAdmin(admin.ModelAdmin):
    list_display = (
        'position', 'adjustment_type', 'original_quota', 'new_quota',
        'adjustment_amount_display', 'status', 'application_date', 'approval_date'
    )
    list_filter = ('adjustment_type', 'status')
    search_fields = ('position__position_name', 'reason', 'remark')
    readonly_fields = ('adjustment_amount', 'created_at', 'updated_at')
    ordering = ['-created_at']
    date_hierarchy = 'application_date'

    fieldsets = (
        ('基本信息', {
            'fields': ('position', 'adjustment_type')
        }),
        ('调整详情', {
            'fields': ('original_quota', 'new_quota', 'adjustment_amount', 'reason')
        }),
        ('审批信息', {
            'fields': ('status', 'application_date', 'approval_date', 'remark')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def adjustment_amount_display(self, obj):
        amount = obj.adjustment_amount
        if amount > 0:
            return format_html('<span style="color: green;">+{}</span>', amount)
        elif amount < 0:
            return format_html('<span style="color: red;">{}</span>', amount)
        return amount
    adjustment_amount_display.short_description = '调整数量'
