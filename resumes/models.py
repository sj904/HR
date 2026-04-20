from django.db import models
from django.utils import timezone
from positions.models import Position


class Resume(models.Model):
    GENDER_CHOICES = [
        ('male', '男'),
        ('female', '女'),
        ('unknown', '未知'),
    ]

    MARITAL_STATUS_CHOICES = [
        ('single', '未婚'),
        ('married', '已婚'),
        ('divorced', '离异'),
        ('unknown', '未知'),
    ]

    EDUCATION_CHOICES = [
        ('high_school', '高中'),
        ('college', '大专'),
        ('bachelor', '本科'),
        ('master', '硕士'),
        ('doctor', '博士'),
        ('other', '其他'),
    ]

    STATUS_CHOICES = [
        ('new', '新入库'),
        ('screening', '筛选中'),
        ('interview', '面试中'),
        ('hired', '已录用'),
        ('rejected', '已淘汰'),
        ('on_hold', '待定'),
    ]

    SOURCE_CHOICES = [
        ('zhaopin', '智联招聘'),
        ('liepin', '猎聘'),
        ('boss', 'BOSS直聘'),
        ('51job', '前程无忧'),
        ('internal', '内部推荐'),
        ('campus', '校园招聘'),
        ('social', '社会招聘'),
        ('other', '其他'),
    ]

    # 基本信息
    name = models.CharField('姓名', max_length=50)
    gender = models.CharField('性别', max_length=10, choices=GENDER_CHOICES, default='unknown')
    birthday = models.DateField('出生日期', blank=True, null=True)
    age = models.IntegerField('年龄', blank=True, null=True)
    id_card = models.CharField('身份证号', max_length=18, blank=True, null=True)
    marital_status = models.CharField('婚姻状况', max_length=20, choices=MARITAL_STATUS_CHOICES, default='unknown')
    phone = models.CharField('手机号码', max_length=20)
    email = models.EmailField('电子邮箱', blank=True, null=True)
    address = models.CharField('现居地址', max_length=200, blank=True, null=True)
    emergency_contact = models.CharField('紧急联系人', max_length=50, blank=True, null=True)
    emergency_phone = models.CharField('紧急联系电话', max_length=20, blank=True, null=True)

    # 教育背景
    highest_education = models.CharField('最高学历', max_length=20, choices=EDUCATION_CHOICES, default='bachelor')
    major = models.CharField('专业', max_length=100, blank=True, null=True)
    graduation_school = models.CharField('毕业院校', max_length=100, blank=True, null=True)
    graduation_date = models.DateField('毕业日期', blank=True, null=True)

    # 工作经历
    work_years = models.DecimalField('工作年限', max_digits=3, decimal_places=1, blank=True, null=True)
    current_company = models.CharField('当前公司', max_length=100, blank=True, null=True)
    current_position = models.CharField('当前职位', max_length=100, blank=True, null=True)
    current_salary = models.CharField('当前薪资', max_length=50, blank=True, null=True)
    expected_salary = models.CharField('期望薪资', max_length=50, blank=True, null=True)

    # 求职意向
    expected_position = models.CharField('期望职位', max_length=100, blank=True, null=True)
    expected_city = models.CharField('期望城市', max_length=100, blank=True, null=True)
    entry_time = models.CharField('到岗时间', max_length=50, blank=True, null=True)

    # 技能和证书
    skills = models.TextField('技能特长', blank=True, null=True)
    certificates = models.TextField('证书资质', blank=True, null=True)
    languages = models.TextField('语言能力', blank=True, null=True)

    # 自我评价
    self_evaluation = models.TextField('自我评价', blank=True, null=True)

    # 简历来源和状态
    source = models.CharField('简历来源', max_length=20, choices=SOURCE_CHOICES, default='other')
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='new')
    applied_position = models.ForeignKey(
        Position,
        on_delete=models.SET_NULL,
        verbose_name='应聘岗位',
        related_name='resumes',
        blank=True,
        null=True
    )

    # 附件
    resume_file = models.FileField('简历附件', upload_to='resumes/', blank=True, null=True)
    photo = models.ImageField('照片', upload_to='photos/', blank=True, null=True)

    # 时间信息
    received_date = models.DateField('收到日期', default=timezone.now)
    last_contact_date = models.DateField('最后联系日期', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '简历'
        verbose_name_plural = '简历库'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.phone}"


class WorkExperience(models.Model):
    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        verbose_name='所属简历',
        related_name='work_experiences'
    )
    company_name = models.CharField('公司名称', max_length=100)
    position = models.CharField('职位', max_length=100)
    start_date = models.DateField('开始日期')
    end_date = models.DateField('结束日期', blank=True, null=True)
    is_current = models.BooleanField('是否当前在职', default=False)
    department = models.CharField('部门', max_length=100, blank=True, null=True)
    salary = models.CharField('薪资', max_length=50, blank=True, null=True)
    responsibilities = models.TextField('工作职责', blank=True, null=True)
    achievements = models.TextField('工作业绩', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '工作经历'
        verbose_name_plural = '工作经历'
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.company_name} - {self.position}"


class EducationExperience(models.Model):
    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        verbose_name='所属简历',
        related_name='education_experiences'
    )
    school_name = models.CharField('学校名称', max_length=100)
    education_level = models.CharField('学历层次', max_length=20, choices=Resume.EDUCATION_CHOICES)
    major = models.CharField('专业', max_length=100)
    start_date = models.DateField('开始日期')
    end_date = models.DateField('结束日期')
    degree = models.CharField('学位', max_length=50, blank=True, null=True)
    is_highest = models.BooleanField('是否最高学历', default=False)
    achievements = models.TextField('在校表现', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '教育经历'
        verbose_name_plural = '教育经历'
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.school_name} - {self.major}"


class ProjectExperience(models.Model):
    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        verbose_name='所属简历',
        related_name='project_experiences'
    )
    project_name = models.CharField('项目名称', max_length=100)
    role = models.CharField('担任角色', max_length=100, blank=True, null=True)
    start_date = models.DateField('开始日期')
    end_date = models.DateField('结束日期', blank=True, null=True)
    project_description = models.TextField('项目描述', blank=True, null=True)
    responsibilities = models.TextField('职责描述', blank=True, null=True)
    achievements = models.TextField('项目成果', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '项目经历'
        verbose_name_plural = '项目经历'
        ordering = ['-start_date']

    def __str__(self):
        return self.project_name


class ResumeTag(models.Model):
    name = models.CharField('标签名称', max_length=50, unique=True)
    color = models.CharField('标签颜色', max_length=20, default='#007bff')
    description = models.TextField('标签描述', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '简历标签'
        verbose_name_plural = '简历标签管理'
        ordering = ['name']

    def __str__(self):
        return self.name


class ResumeTagRelation(models.Model):
    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        verbose_name='简历',
        related_name='tag_relations'
    )
    tag = models.ForeignKey(
        ResumeTag,
        on_delete=models.CASCADE,
        verbose_name='标签',
        related_name='resume_relations'
    )
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '简历标签关联'
        verbose_name_plural = '简历标签关联'
        unique_together = ['resume', 'tag']

    def __str__(self):
        return f"{self.resume.name} - {self.tag.name}"
