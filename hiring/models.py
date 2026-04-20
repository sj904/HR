from django.db import models
from django.utils import timezone


class HiringApplication(models.Model):
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('pending', '待审批'),
        ('approved', '已批准'),
        ('rejected', '已拒绝'),
        ('offer_sent', '已发Offer'),
        ('accepted', '已接受'),
        ('declined', '已拒绝'),
        ('completed', '已完成'),
    ]

    EMPLOYMENT_TYPE_CHOICES = [
        ('full_time', '全职'),
        ('part_time', '兼职'),
        ('intern', '实习'),
        ('contract', '合同工'),
    ]

    PROBATION_UNIT_CHOICES = [
        ('day', '天'),
        ('week', '周'),
        ('month', '月'),
    ]

    # 基本信息
    application_no = models.CharField('录用申请单号', max_length=50, unique=True, blank=True, null=True)
    
    # 关联信息
    resume = models.ForeignKey(
        'resumes.Resume',
        on_delete=models.CASCADE,
        verbose_name='简历',
        related_name='hiring_applications'
    )
    position = models.ForeignKey(
        'positions.Position',
        on_delete=models.CASCADE,
        verbose_name='录用岗位',
        related_name='hiring_applications'
    )
    recruitment_request = models.ForeignKey(
        'recruitment.RecruitmentRequest',
        on_delete=models.SET_NULL,
        verbose_name='招聘申请',
        related_name='hiring_applications',
        blank=True,
        null=True
    )
    interview_record = models.ForeignKey(
        'interviews.InterviewRecord',
        on_delete=models.SET_NULL,
        verbose_name='面试记录',
        related_name='hiring_application',
        blank=True,
        null=True
    )

    # 录用信息
    employment_type = models.CharField('用工类型', max_length=20, choices=EMPLOYMENT_TYPE_CHOICES, default='full_time')
    department = models.CharField('所属部门', max_length=100, blank=True, null=True)
    job_title = models.CharField('职位名称', max_length=100)
    job_level = models.CharField('职位级别', max_length=50, blank=True, null=True)
    report_to = models.CharField('直接上级', max_length=100, blank=True, null=True)
    
    # 薪资福利
    basic_salary = models.DecimalField('基本工资', max_digits=12, decimal_places=2, blank=True, null=True)
    performance_bonus = models.DecimalField('绩效奖金', max_digits=12, decimal_places=2, blank=True, null=True)
    allowance = models.DecimalField('津贴', max_digits=12, decimal_places=2, blank=True, null=True)
    total_salary = models.DecimalField('薪资总额', max_digits=12, decimal_places=2, blank=True, null=True)
    salary_currency = models.CharField('薪资币种', max_length=10, default='RMB')
    salary_payment_cycle = models.CharField('薪资发放周期', max_length=20, default='月度')
    
    # 社保福利
    social_insurance_base = models.DecimalField('社保基数', max_digits=12, decimal_places=2, blank=True, null=True)
    housing_fund_base = models.DecimalField('公积金基数', max_digits=12, decimal_places=2, blank=True, null=True)
    housing_fund_ratio = models.DecimalField('公积金比例', max_digits=5, decimal_places=2, blank=True, null=True)
    other_benefits = models.TextField('其他福利', blank=True, null=True)

    # 合同信息
    contract_duration = models.IntegerField('合同期限(年)', blank=True, null=True)
    probation_period = models.IntegerField('试用期', blank=True, null=True)
    probation_unit = models.CharField('试用期单位', max_length=10, choices=PROBATION_UNIT_CHOICES, default='month')
    probation_salary = models.DecimalField('试用期薪资', max_digits=12, decimal_places=2, blank=True, null=True)

    # 工作信息
    work_location = models.CharField('工作地点', max_length=200, blank=True, null=True)
    work_time = models.CharField('工作时间', max_length=100, blank=True, null=True)
    expected_entry_date = models.DateField('预计入职日期', blank=True, null=True)

    # 审批状态
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # 原因和备注
    hiring_reason = models.TextField('录用原因', blank=True, null=True)
    remark = models.TextField('备注', blank=True, null=True)

    # Offer 相关
    offer_sent_date = models.DateField('Offer发送日期', blank=True, null=True)
    offer_valid_until = models.DateField('Offer有效期至', blank=True, null=True)
    offer_response_date = models.DateField('候选人回复日期', blank=True, null=True)
    actual_entry_date = models.DateField('实际入职日期', blank=True, null=True)

    # 审批信息
    application_date = models.DateField('申请日期', default=timezone.now)
    approval_date = models.DateField('审批日期', blank=True, null=True)
    approver = models.CharField('审批人', max_length=50, blank=True, null=True)
    approval_opinion = models.TextField('审批意见', blank=True, null=True)

    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '录用申请'
        verbose_name_plural = '录用申请管理'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        # 自动计算薪资总额
        if self.basic_salary is not None:
            total = self.basic_salary
            if self.performance_bonus is not None:
                total += self.performance_bonus
            if self.allowance is not None:
                total += self.allowance
            self.total_salary = total
        
        # 自动生成录用申请单号
        if not self.application_no:
            today = timezone.now().strftime('%Y%m%d')
            count = HiringApplication.objects.filter(
                created_at__date=timezone.now().date()
            ).count() + 1
            self.application_no = f"HA{today}{count:04d}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.application_no or '未生成单号'} - {self.resume.name}"


class HiringApproval(models.Model):
    APPROVAL_RESULT_CHOICES = [
        ('pending', '待审批'),
        ('approved', '已批准'),
        ('rejected', '已拒绝'),
        ('returned', '已退回'),
    ]

    hiring_application = models.ForeignKey(
        HiringApplication,
        on_delete=models.CASCADE,
        verbose_name='录用申请',
        related_name='approvals'
    )
    approval_level = models.IntegerField('审批层级', default=1)
    approver = models.CharField('审批人', max_length=50)
    approver_position = models.CharField('审批人职位', max_length=100, blank=True, null=True)
    approval_result = models.CharField('审批结果', max_length=20, choices=APPROVAL_RESULT_CHOICES, default='pending')
    approval_opinion = models.TextField('审批意见', blank=True, null=True)
    approval_date = models.DateTimeField('审批日期', blank=True, null=True)
    is_current = models.BooleanField('当前审批节点', default=False)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '录用审批'
        verbose_name_plural = '录用审批记录'
        ordering = ['hiring_application', 'approval_level']

    def __str__(self):
        return f"{self.hiring_application.application_no} - 第{self.approval_level}级审批"


class OfferLetter(models.Model):
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('sent', '已发送'),
        ('accepted', '已接受'),
        ('declined', '已拒绝'),
        ('expired', '已过期'),
    ]

    hiring_application = models.OneToOneField(
        HiringApplication,
        on_delete=models.CASCADE,
        verbose_name='录用申请',
        related_name='offer_letter'
    )
    offer_no = models.CharField('Offer编号', max_length=50, unique=True, blank=True, null=True)
    offer_template = models.TextField('Offer模板内容', blank=True, null=True)
    offer_content = models.TextField('Offer内容', blank=True, null=True)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # 发送信息
    sent_date = models.DateField('发送日期', blank=True, null=True)
    sent_method = models.CharField('发送方式', max_length=50, blank=True, null=True)
    recipient_email = models.EmailField('收件人邮箱', blank=True, null=True)
    
    # 回复信息
    response_date = models.DateField('回复日期', blank=True, null=True)
    response_result = models.CharField('回复结果', max_length=20, blank=True, null=True)
    response_content = models.TextField('回复内容', blank=True, null=True)

    # 附件
    offer_attachment = models.FileField('Offer附件', upload_to='offers/', blank=True, null=True)

    # 备注
    remark = models.TextField('备注', blank=True, null=True)

    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '录用通知'
        verbose_name_plural = '录用通知管理'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        # 自动生成Offer编号
        if not self.offer_no:
            today = timezone.now().strftime('%Y%m%d')
            count = OfferLetter.objects.filter(
                created_at__date=timezone.now().date()
            ).count() + 1
            self.offer_no = f"OF{today}{count:04d}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.offer_no or '未生成编号'} - {self.hiring_application.resume.name}"


class OnboardingPreparation(models.Model):
    STATUS_CHOICES = [
        ('pending', '待准备'),
        ('in_progress', '准备中'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    hiring_application = models.OneToOneField(
        HiringApplication,
        on_delete=models.CASCADE,
        verbose_name='录用申请',
        related_name='onboarding_preparation'
    )
    preparation_no = models.CharField('入职准备单号', max_length=50, unique=True, blank=True, null=True)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='pending')

    # 入职准备事项
    desk_prepared = models.BooleanField('工位准备', default=False)
    computer_prepared = models.BooleanField('电脑准备', default=False)
    account_prepared = models.BooleanField('账号开通', default=False)
    badge_prepared = models.BooleanField('工牌制作', default=False)
    welcome_kit_prepared = models.BooleanField('入职礼包', default=False)
    other_preparations = models.TextField('其他准备', blank=True, null=True)

    # 负责人
    hr_contact = models.CharField('HR联系人', max_length=50, blank=True, null=True)
    it_contact = models.CharField('IT联系人', max_length=50, blank=True, null=True)
    admin_contact = models.CharField('行政联系人', max_length=50, blank=True, null=True)
    department_contact = models.CharField('部门联系人', max_length=50, blank=True, null=True)

    # 计划和实际
    planned_completion_date = models.DateField('计划完成日期', blank=True, null=True)
    actual_completion_date = models.DateField('实际完成日期', blank=True, null=True)

    # 备注
    remark = models.TextField('备注', blank=True, null=True)

    # 时间戳
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '入职准备'
        verbose_name_plural = '入职准备管理'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        # 自动生成入职准备单号
        if not self.preparation_no:
            today = timezone.now().strftime('%Y%m%d')
            count = OnboardingPreparation.objects.filter(
                created_at__date=timezone.now().date()
            ).count() + 1
            self.preparation_no = f"OB{today}{count:04d}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.preparation_no or '未生成单号'} - {self.hiring_application.resume.name}"
