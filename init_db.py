#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hr_management.settings')
    import django
    django.setup()

    from django.contrib.auth.models import User
    from positions.models import Department, Position, PositionQuota
    from interviews.models import InterviewRound, InterviewDimension

    print("=" * 60)
    print("招聘管理系统 - 数据库初始化脚本")
    print("=" * 60)

    print("\n[1/6] 创建超级管理员...")
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123456'
        )
        print("  ✓ 超级管理员创建成功！")
        print("  - 用户名: admin")
        print("  - 密码: admin123456")
    else:
        print("  - 超级管理员已存在，跳过")

    print("\n[2/6] 创建示例部门...")
    departments_data = [
        {'name': '技术部', 'description': '负责公司技术研发工作'},
        {'name': '产品部', 'description': '负责产品规划和设计'},
        {'name': '市场部', 'description': '负责市场推广和销售'},
        {'name': '人力资源部', 'description': '负责人力资源管理'},
        {'name': '财务部', 'description': '负责财务管理'},
        {'name': '行政部', 'description': '负责行政管理工作'},
    ]

    for dept_data in departments_data:
        dept, created = Department.objects.get_or_create(
            name=dept_data['name'],
            defaults=dept_data
        )
        if created:
            print(f"  ✓ 创建部门: {dept_data['name']}")
        else:
            print(f"  - 部门已存在: {dept_data['name']}")

    print("\n[3/6] 创建示例岗位...")
    positions_data = [
        {
            'department': '技术部',
            'position_name': '高级Python开发工程师',
            'position_code': 'DEV-PY-001',
            'position_level': '高级',
            'job_description': '负责后端系统开发和维护，参与技术架构设计',
            'requirements': '5年以上Python开发经验，熟悉Django/Flask框架，有大型项目经验',
            'salary_range': '25K-40K',
        },
        {
            'department': '技术部',
            'position_name': '前端开发工程师',
            'position_code': 'DEV-FE-001',
            'position_level': '中级',
            'job_description': '负责Web前端开发，实现用户界面和交互功能',
            'requirements': '3年以上前端开发经验，熟悉Vue/React框架',
            'salary_range': '15K-25K',
        },
        {
            'department': '产品部',
            'position_name': '产品经理',
            'position_code': 'PM-001',
            'position_level': '高级',
            'job_description': '负责产品规划、需求分析和项目管理',
            'requirements': '5年以上产品经理经验，有B端产品经验优先',
            'salary_range': '20K-35K',
        },
        {
            'department': '市场部',
            'position_name': '销售经理',
            'position_code': 'SAL-001',
            'position_level': '中级',
            'job_description': '负责客户开发和销售工作，完成销售目标',
            'requirements': '3年以上销售经验，有企业客户资源优先',
            'salary_range': '15K-25K + 提成',
        },
        {
            'department': '人力资源部',
            'position_name': 'HR专员',
            'position_code': 'HR-001',
            'position_level': '初级',
            'job_description': '负责招聘、培训、员工关系等人力资源工作',
            'requirements': '1年以上HR工作经验，熟悉劳动法律法规',
            'salary_range': '8K-12K',
        },
    ]

    for pos_data in positions_data:
        dept = Department.objects.get(name=pos_data['department'])
        pos, created = Position.objects.get_or_create(
            position_code=pos_data['position_code'],
            defaults={
                'department': dept,
                'position_name': pos_data['position_name'],
                'position_level': pos_data['position_level'],
                'job_description': pos_data['job_description'],
                'requirements': pos_data['requirements'],
                'salary_range': pos_data['salary_range'],
            }
        )
        if created:
            print(f"  ✓ 创建岗位: {pos_data['position_name']}")
            PositionQuota.objects.create(
                position=pos,
                current_quota=2,
                actual_people=0
            )
        else:
            print(f"  - 岗位已存在: {pos_data['position_name']}")

    print("\n[4/6] 创建面试轮次...")
    rounds_data = [
        {'round_name': '初面', 'round_order': 1, 'description': 'HR初步筛选'},
        {'round_name': '技术面', 'round_order': 2, 'description': '技术能力评估'},
        {'round_name': '复试', 'round_order': 3, 'description': '部门负责人面试'},
        {'round_name': '终面', 'round_order': 4, 'description': '高管面试'},
    ]

    for round_data in rounds_data:
        round_obj, created = InterviewRound.objects.get_or_create(
            round_name=round_data['round_name'],
            defaults=round_data
        )
        if created:
            print(f"  ✓ 创建面试轮次: {round_data['round_name']}")
        else:
            print(f"  - 面试轮次已存在: {round_data['round_name']}")

    print("\n[5/6] 创建面试评价维度...")
    dimensions_data = [
        {'dimension_name': '专业技能', 'dimension_code': 'SKILL', 'max_score': 100, 'weight': 0.35},
        {'dimension_name': '工作经验', 'dimension_code': 'EXP', 'max_score': 100, 'weight': 0.20},
        {'dimension_name': '沟通能力', 'dimension_code': 'COMM', 'max_score': 100, 'weight': 0.15},
        {'dimension_name': '团队协作', 'dimension_code': 'TEAM', 'max_score': 100, 'weight': 0.15},
        {'dimension_name': '学习能力', 'dimension_code': 'LEARN', 'max_score': 100, 'weight': 0.15},
    ]

    for dim_data in dimensions_data:
        dim, created = InterviewDimension.objects.get_or_create(
            dimension_code=dim_data['dimension_code'],
            defaults=dim_data
        )
        if created:
            print(f"  ✓ 创建评价维度: {dim_data['dimension_name']}")
        else:
            print(f"  - 评价维度已存在: {dim_data['dimension_name']}")

    print("\n[6/6] 完成初始化！")
    print("=" * 60)
    print("\n初始化完成！请按以下步骤继续：")
    print("1. 运行 python manage.py makemigrations 生成迁移文件")
    print("2. 运行 python manage.py migrate 执行数据库迁移")
    print("3. 运行 python manage.py runserver 启动开发服务器")
    print("4. 访问 http://127.0.0.1:8000/admin 登录管理后台")
    print("5. 使用用户名 admin，密码 admin123456 登录")
    print("\n" + "=" * 60)

if __name__ == '__main__':
    main()
