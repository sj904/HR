from django.db import models
from django.utils import timezone


class InterviewRound(models.Model):
    round_name = models.CharField('轮次名称', max_length=50, unique=True)
    round_order = models.IntegerField('轮次顺序', unique=True)
    description = models.TextField('描述', blank=True, null=True)
    is_active = models.BooleanField('是否启用', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '面试轮次'
        verbose_name_plural = '面试轮次管理'
        ordering = ['round_order']

    def __str__(self):
        return self.round_name


class Interviewer(models.Model):
    name = models.CharField('面试官姓名', max_length=50)
    department = models.CharField('所属部门', max_length=100, blank=True, null=True)
    position = models.CharField('职位', max_length=100, blank=True, null=True)
    phone = models.CharField('联系电话', max_length=20, blank=True, null=True)
    email = models.EmailField('电子邮箱', blank=True, null=True)
    is_active = models.BooleanField('是否在职', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '面试官'
        verbose_name_plural = '面试官管理'
        ordering = ['department', 'name']

    def __str__(self):
        return f"{self.name} - {self.department or '未分配部门'}"


class InterviewDimension(models.Model):
    dimension_name = models.CharField('评价维度', max_length=100)
    dimension_code = models.CharField('维度编码', max_length=50, unique=True)
    description = models.TextField('维度说明', blank=True, null=True)
    max_score = models.IntegerField('满分', default=100)
    weight = models.DecimalField('权重', max_digits=5, decimal_places=2, default=1.00)
    is_active = models.BooleanField('是否启用', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '面试评价维度'
        verbose_name_plural = '面试评价维度管理'
        ordering = ['weight']

    def __str__(self):
        return self.dimension_name


class InterviewSchedule(models.Model):
    STATUS_CHOICES = [
        ('scheduled', '已安排'),
        ('confirmed', '已确认'),
        ('in_progress', '进行中'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
        ('rescheduled', '已改期'),
    ]

    INTERVIEW_METHOD_CHOICES = [
        ('on_site', '现场面试'),
        ('online', '线上视频'),
        ('phone', '电话面试'),
    ]

    # 关联信息
    recruitment_request = models.ForeignKey(
        'recruitment.RecruitmentRequest',
        on_delete=models.CASCADE,
        verbose_name='招聘申请',
        related_name='interview_schedules',
        blank=True,
        null=True
    )
    resume = models.ForeignKey(
        'resumes.Resume',
        on_delete=models.CASCADE,
        verbose_name='简历',
        related_name='interview_schedules'
    )

    # 面试基本信息
    schedule_no = models.CharField('面试单号', max_length=50, unique=True, blank=True, null=True)
    interview_round = models.ForeignKey(
        InterviewRound,
        on_delete=models.SET_NULL,
        verbose_name='面试轮次',
        related_name='interview_schedules',
        blank=True,
        null=True
    )
    interview_method = models.CharField('面试方式', max_length=20, choices=INTERVIEW_METHOD_CHOICES, default='on_site')
    
    # 时间和地点
    interview_date = models.DateField('面试日期')
    interview_time = models.TimeField('面试时间')
    interview_location = models.CharField('面试地点', max_length=200, blank=True, null=True)
    online_link = models.URLField('线上链接', blank=True, null=True)
    
    # 面试官
    interviewers = models.ManyToManyField(
        Interviewer,
        verbose_name='面试官',
        related_name='interview_schedules',
        blank=True
    )
    main_interviewer = models.ForeignKey(
        Interviewer,
        on_delete=models.SET_NULL,
        verbose_name='主面试官',
        related_name='main_interview_schedules',
        blank=True,
        null=True
    )

    # 状态
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='scheduled')

    # 通知信息
    candidate_notified = models.BooleanField('候选人已通知', default=False)
    candidate_notify_time = models.DateTimeField('候选人通知时间', blank=True, null=True)
    interviewers_notified = models.BooleanField('面试官已通知', default=False)
    interviewers_notify_time = models.DateTimeField('面试官通知时间', blank=True, null=True)

    # 备注
    preparation = models.TextField('面试准备', blank=True, null=True)
    remark = models.TextField('备注', blank=True, null=True)

    # 时间戳
    scheduled_time = models.DateTimeField('安排时间', auto_now_add=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '面试安排'
        verbose_name_plural = '面试安排管理'
        ordering = ['-interview_date', '-interview_time']

    def save(self, *args, **kwargs):
        # 自动生成面试单号
        if not self.schedule_no:
            today = timezone.now().strftime('%Y%m%d')
            count = InterviewSchedule.objects.filter(
                created_at__date=timezone.now().date()
            ).count() + 1
            self.schedule_no = f"IV{today}{count:04d}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.schedule_no or '未生成单号'} - {self.resume.name}"


class InterviewRecord(models.Model):
    RESULT_CHOICES = [
        ('pass', '通过'),
        ('fail', '未通过'),
        ('pending', '待定'),
        ('re_interview', '需复试'),
    ]

    interview_schedule = models.OneToOneField(
        InterviewSchedule,
        on_delete=models.CASCADE,
        verbose_name='面试安排',
        related_name='record'
    )
    interview_date = models.DateField('实际面试日期', default=timezone.now)
    interview_duration = models.IntegerField('面试时长(分钟)', blank=True, null=True)
    
    # 面试结果
    overall_impression = models.TextField('整体印象', blank=True, null=True)
    strengths = models.TextField('优势', blank=True, null=True)
    weaknesses = models.TextField('不足', blank=True, null=True)
    
    # 薪资和到岗
    expected_salary = models.CharField('期望薪资', max_length=50, blank=True, null=True)
    negotiable = models.BooleanField('薪资可谈', default=False)
    entry_time = models.CharField('到岗时间', max_length=100, blank=True, null=True)
    
    # 结果
    result = models.CharField('面试结果', max_length=20, choices=RESULT_CHOICES, default='pending')
    final_opinion = models.TextField('最终意见', blank=True, null=True)
    interviewer_signature = models.CharField('面试官签字', max_length=50, blank=True, null=True)
    
    # 下一步安排
    next_round = models.ForeignKey(
        InterviewRound,
        on_delete=models.SET_NULL,
        verbose_name='下一轮次',
        related_name='next_round_records',
        blank=True,
        null=True
    )
    next_suggestion = models.TextField('下一步建议', blank=True, null=True)

    # 备注
    remark = models.TextField('备注', blank=True, null=True)

    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '面试记录'
        verbose_name_plural = '面试记录管理'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.interview_schedule.resume.name} - {self.get_result_display()}"


class InterviewScore(models.Model):
    interview_record = models.ForeignKey(
        InterviewRecord,
        on_delete=models.CASCADE,
        verbose_name='面试记录',
        related_name='scores'
    )
    interviewer = models.ForeignKey(
        Interviewer,
        on_delete=models.SET_NULL,
        verbose_name='面试官',
        related_name='scores',
        blank=True,
        null=True
    )
    dimension = models.ForeignKey(
        InterviewDimension,
        on_delete=models.CASCADE,
        verbose_name='评价维度',
        related_name='scores'
    )
    score = models.DecimalField('得分', max_digits=5, decimal_places=2)
    comment = models.TextField('评价说明', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '面试评分'
        verbose_name_plural = '面试评分记录'
        ordering = ['interview_record', 'dimension']
        unique_together = ['interview_record', 'interviewer', 'dimension']

    def __str__(self):
        return f"{self.interview_record.interview_schedule.resume.name} - {self.dimension.dimension_name}: {self.score}分"
