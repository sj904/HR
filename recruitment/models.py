from django.db import models
from django.utils import timezone
from positions.models import Position, PositionQuota


class RecruitmentRequest(models.Model):
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('pending', '待审批'),
        ('approved', '已批准'),
        ('rejected', '已拒绝'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    URGENCY_CHOICES = [
        ('normal', '普通'),
        ('urgent', '紧急'),
        ('very_urgent', '非常紧急'),
    ]

    RECRUITMENT_TYPE_CHOICES = [
        ('internal', '内部招聘'),
        ('external', '外部招聘'),
        ('campus', '校园招聘'),
    ]

    # 基本信息
    request_no = models.CharField('申请单号', max_length=50, unique=True, blank=True, null=True)
    position = models.ForeignKey(
        Position,
        on_delete=models.CASCADE,
        verbose_name='招聘岗位',
        related_name='recruitment_requests'
    )
    position_quota = models.ForeignKey(
        PositionQuota,
        on_delete=models.SET_NULL,
        verbose_name='岗位编制',
        related_name='recruitment_requests',
        blank=True,
        null=True
    )

    # 招聘信息
    recruitment_type = models.CharField('招聘类型', max_length=20, choices=RECRUITMENT_TYPE_CHOICES, default='external')
    urgency = models.CharField('紧急程度', max_length=20, choices=URGENCY_CHOICES, default='normal')
    required_count = models.IntegerField('需求人数', default=1)
    recruited_count = models.IntegerField('已招人数', default=0)
    remaining_count = models.IntegerField('剩余需求', default=0)

    # 招聘要求
    reason = models.TextField('招聘原因')
    education_requirement = models.CharField('学历要求', max_length=50, blank=True, null=True)
    experience_requirement = models.CharField('工作经验要求', max_length=50, blank=True, null=True)
    skill_requirement = models.TextField('技能要求', blank=True, null=True)
    age_requirement = models.CharField('年龄要求', max_length=50, blank=True, null=True)
    gender_requirement = models.CharField('性别要求', max_length=20, blank=True, null=True, help_text='可选：男、女、不限')

    # 薪资和福利
    salary_range = models.CharField('薪资范围', max_length=100, blank=True, null=True)
    benefits = models.TextField('福利待遇', blank=True, null=True)

    # 时间要求
    expected_entry_date = models.DateField('期望到岗日期', blank=True, null=True)

    # 招聘渠道
    recruitment_channels = models.TextField('招聘渠道建议', blank=True, null=True)

    # 审批状态
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='draft')

    # 时间信息
    application_date = models.DateField('申请日期', default=timezone.now)
    approval_date = models.DateField('审批日期', blank=True, null=True)
    start_date = models.DateField('招聘开始日期', blank=True, null=True)
    end_date = models.DateField('招聘结束日期', blank=True, null=True)

    # 备注
    remark = models.TextField('备注', blank=True, null=True)

    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '招聘申请'
        verbose_name_plural = '招聘申请管理'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        # 自动计算剩余需求
        self.remaining_count = self.required_count - self.recruited_count
        
        # 自动生成申请单号
        if not self.request_no:
            today = timezone.now().strftime('%Y%m%d')
            count = RecruitmentRequest.objects.filter(
                created_at__date=timezone.now().date()
            ).count() + 1
            self.request_no = f"RP{today}{count:04d}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.request_no or '未生成单号'} - {self.position.position_name}"


class RecruitmentProgress(models.Model):
    recruitment_request = models.ForeignKey(
        RecruitmentRequest,
        on_delete=models.CASCADE,
        verbose_name='招聘申请',
        related_name='progress_records'
    )
    progress_date = models.DateField('进度日期', default=timezone.now)
    progress_content = models.TextField('进度内容')
    next_step = models.TextField('下一步计划', blank=True, null=True)
    remark = models.TextField('备注', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '招聘进度'
        verbose_name_plural = '招聘进度记录'
        ordering = ['-progress_date', '-created_at']

    def __str__(self):
        return f"{self.recruitment_request.request_no} - {self.progress_date}"


class ResumeScreening(models.Model):
    STATUS_CHOICES = [
        ('pending', '待筛选'),
        ('pass', '筛选通过'),
        ('reject', '筛选淘汰'),
    ]

    recruitment_request = models.ForeignKey(
        RecruitmentRequest,
        on_delete=models.CASCADE,
        verbose_name='招聘申请',
        related_name='resume_screenings'
    )
    resume = models.ForeignKey(
        'resumes.Resume',
        on_delete=models.CASCADE,
        verbose_name='简历',
        related_name='screening_records'
    )
    screening_date = models.DateField('筛选日期', default=timezone.now)
    status = models.CharField('筛选状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    screening_opinion = models.TextField('筛选意见', blank=True, null=True)
    screening_person = models.CharField('筛选人', max_length=50, blank=True, null=True)
    remark = models.TextField('备注', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '简历筛选'
        verbose_name_plural = '简历筛选记录'
        ordering = ['-screening_date', '-created_at']
        unique_together = ['recruitment_request', 'resume']

    def __str__(self):
        return f"{self.resume.name} - {self.get_status_display()}"
