from django.db import models
from django.utils import timezone


class Department(models.Model):
    name = models.CharField('部门名称', max_length=100, unique=True)
    description = models.TextField('部门描述', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '部门'
        verbose_name_plural = '部门管理'
        ordering = ['name']

    def __str__(self):
        return self.name


class Position(models.Model):
    STATUS_CHOICES = [
        ('active', '在职'),
        ('inactive', '离职'),
    ]

    department = models.ForeignKey(
        Department, 
        on_delete=models.CASCADE, 
        verbose_name='所属部门',
        related_name='positions'
    )
    position_name = models.CharField('岗位名称', max_length=100)
    position_code = models.CharField('岗位编码', max_length=50, unique=True)
    position_level = models.CharField('岗位级别', max_length=50, blank=True, null=True)
    job_description = models.TextField('岗位职责', blank=True, null=True)
    requirements = models.TextField('任职要求', blank=True, null=True)
    salary_range = models.CharField('薪资范围', max_length=100, blank=True, null=True)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '岗位'
        verbose_name_plural = '岗位管理'
        ordering = ['department', 'position_name']

    def __str__(self):
        return f"{self.department.name} - {self.position_name}"


class PositionQuota(models.Model):
    ADJUSTMENT_TYPE_CHOICES = [
        ('add', '新增编制'),
        ('adjust', '调整编制'),
        ('reduce', '减少编制'),
    ]

    position = models.OneToOneField(
        Position, 
        on_delete=models.CASCADE, 
        verbose_name='岗位',
        related_name='quota'
    )
    current_quota = models.IntegerField('当前编制人数', default=0)
    actual_people = models.IntegerField('实际在岗人数', default=0)
    vacancy = models.IntegerField('空缺人数', default=0)
    last_adjustment_date = models.DateField('最后调整日期', blank=True, null=True)
    last_adjustment_type = models.CharField(
        '最后调整类型', 
        max_length=20, 
        choices=ADJUSTMENT_TYPE_CHOICES, 
        blank=True, 
        null=True
    )
    last_adjustment_reason = models.TextField('最后调整原因', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '岗位编制'
        verbose_name_plural = '岗位编制档案'
        ordering = ['position__department', 'position__position_name']

    def save(self, *args, **kwargs):
        self.vacancy = self.current_quota - self.actual_people
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.position.position_name} - 编制: {self.current_quota}人"


class PositionAdjustment(models.Model):
    ADJUSTMENT_TYPE_CHOICES = [
        ('add', '新增编制'),
        ('adjust', '调整编制'),
        ('reduce', '减少编制'),
    ]

    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('pending', '待审批'),
        ('approved', '已批准'),
        ('rejected', '已拒绝'),
    ]

    position = models.ForeignKey(
        Position, 
        on_delete=models.CASCADE, 
        verbose_name='岗位',
        related_name='adjustments'
    )
    adjustment_type = models.CharField('调整类型', max_length=20, choices=ADJUSTMENT_TYPE_CHOICES)
    original_quota = models.IntegerField('原编制人数')
    new_quota = models.IntegerField('新编制人数')
    adjustment_amount = models.IntegerField('调整数量')
    reason = models.TextField('调整原因')
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='draft')
    application_date = models.DateField('申请日期', default=timezone.now)
    approval_date = models.DateField('批准日期', blank=True, null=True)
    remark = models.TextField('备注', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '岗位编制调整'
        verbose_name_plural = '岗位编制调整记录'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        self.adjustment_amount = self.new_quota - self.original_quota
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.position.position_name} - {self.get_adjustment_type_display()} - {self.adjustment_amount}人"
