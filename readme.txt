================================================================================
                          招聘管理系统 (HR Management System)
================================================================================

一、系统简介
--------------------------------------------------------------------------------
本系统是一个功能完整的招聘管理系统，基于 Django 框架开发，包含以下核心模块：

1. 岗位编制管理
   - 部门管理
   - 岗位管理
   - 岗位编制档案
   - 新增/调整岗位编制

2. 简历库管理
   - 简历列表展示
   - 简历新增、查看、编辑、删除
   - 工作经历、教育经历、项目经历管理
   - 简历状态跟踪

3. 招聘申请管理
   - 招聘申请创建、审批
   - 招聘进度跟踪
   - 简历筛选管理

4. 面试管理
   - 面试轮次配置
   - 面试官管理
   - 面试评价维度配置
   - 面试安排
   - 面试记录和评分

5. 录用申请管理
   - 录用申请创建、审批
   - Offer 管理
   - 入职准备管理


二、环境要求
--------------------------------------------------------------------------------
- Python 3.8+
- MySQL 5.7+ 或 SQLite（开发环境可选）
- Django 4.2.7+


三、安装步骤
--------------------------------------------------------------------------------

步骤 1: 安装 Python
--------------------
如果尚未安装 Python，请先安装 Python 3.8 或更高版本：
- 下载地址: https://www.python.org/downloads/
- 安装时请勾选 "Add Python to PATH" 选项

验证安装：
```
python --version
```

步骤 2: 创建虚拟环境（推荐）
------------------------------
```
python -m venv venv
```

激活虚拟环境：
- Windows:
```
venv\Scripts\activate
```
- Linux/Mac:
```
source venv/bin/activate
```

步骤 3: 安装依赖
-----------------
```
pip install -r requirements.txt
```

注意：如果安装 mysqlclient 失败，需要先安装 MySQL 客户端库：
- Windows: 下载预编译的 wheel 文件安装
- Linux: sudo apt-get install python3-dev default-libmysqlclient-dev build-essential

步骤 4: 配置数据库
-------------------
方案 A: 使用 SQLite（快速体验，无需安装 MySQL）
- 编辑 hr_management/settings.py，将 DATABASES 配置修改为：
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

方案 B: 使用 MySQL
- 确保 MySQL 服务已启动
- 创建数据库：
```sql
CREATE DATABASE hr_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
- 编辑 hr_management/settings.py，修改数据库连接信息：
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'hr_management',
        'USER': 'root',           # 修改为您的用户名
        'PASSWORD': 'your_password',  # 修改为您的密码
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

步骤 5: 执行数据库迁移
------------------------
```
python manage.py makemigrations
python manage.py migrate
```

步骤 6: 创建超级管理员
------------------------
```
python manage.py createsuperuser
```

或者运行初始化脚本（会创建示例数据）：
```
python init_db.py
```
默认管理员账号：
- 用户名: admin
- 密码: admin123456

步骤 7: 启动开发服务器
------------------------
```
python manage.py runserver
```

步骤 8: 访问系统
-----------------
- 前台主页: http://127.0.0.1:8000/
- 管理后台: http://127.0.0.1:8000/admin/


四、系统功能模块详解
--------------------------------------------------------------------------------

4.1 岗位编制管理
-----------------
路径: /positions/

功能包括：
- 部门管理：创建、编辑、删除部门
- 岗位管理：创建、编辑、删除岗位，设置岗位信息和要求
- 岗位编制档案：查看各岗位的编制情况、在岗人数、空缺人数
- 编制调整：申请新增、调整、减少岗位编制

4.2 简历库管理
---------------
路径: /resumes/

功能包括：
- 简历列表：支持按状态、来源、学历、应聘岗位筛选
- 简历详情：查看完整简历信息，包括工作经历、教育经历、项目经历
- 简历编辑：修改简历信息和状态
- 状态跟踪：新入库、筛选中、面试中、已录用、已淘汰、待定

4.3 招聘申请管理
-----------------
路径: /recruitment/

功能包括：
- 招聘申请：创建招聘申请，设置需求人数、招聘要求、薪资范围等
- 进度跟踪：记录招聘过程中的各项进展
- 简历筛选：将简历加入筛选流程，记录筛选结果

4.4 面试管理
-------------
路径: /interviews/

功能包括：
- 基础配置：面试轮次、面试官、评价维度
- 面试安排：创建面试安排，设置时间、地点、面试官
- 面试记录：记录面试过程、评价、结果
- 面试评分：按评价维度进行评分

4.5 录用申请管理
-----------------
路径: /hiring/

功能包括：
- 录用申请：创建录用申请，设置岗位、薪资、合同信息
- 审批流程：多级审批记录
- Offer 管理：生成、发送、跟踪 Offer
- 入职准备：工位、电脑、账号等入职事项准备


五、项目结构
--------------------------------------------------------------------------------
```
HR/
├── manage.py              # Django 管理脚本
├── requirements.txt       # 项目依赖
├── init_db.py             # 数据库初始化脚本
├── readme.txt             # 说明文档
│
├── hr_management/         # 项目配置目录
│   ├── __init__.py
│   ├── settings.py        # 项目配置
│   ├── urls.py            # 主路由
│   ├── wsgi.py            # WSGI 配置
│   └── asgi.py            # ASGI 配置
│
├── positions/             # 岗位编制管理应用
│   ├── __init__.py
│   ├── models.py          # 数据模型
│   ├── views.py           # 视图
│   ├── forms.py           # 表单
│   ├── urls.py            # 路由
│   └── admin.py           # 管理后台配置
│
├── resumes/               # 简历库管理应用
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── recruitment/           # 招聘申请管理应用
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── interviews/            # 面试管理应用
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── hiring/                # 录用申请管理应用
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── templates/             # 模板目录
│   └── base.html          # 基础模板
│
├── static/                # 静态文件目录
├── media/                 # 媒体文件目录（简历附件、照片等）
└── staticfiles/           # 收集后的静态文件
```


六、常用命令
--------------------------------------------------------------------------------
```bash
# 创建新应用
python manage.py startapp app_name

# 创建超级用户
python manage.py createsuperuser

# 生成迁移文件
python manage.py makemigrations

# 执行迁移
python manage.py migrate

# 查看迁移状态
python manage.py showmigrations

# 回滚迁移
python manage.py migrate app_name migration_name

# 启动开发服务器
python manage.py runserver
python manage.py runserver 0.0.0.0:8000  # 允许外部访问

# 收集静态文件
python manage.py collectstatic

# 进入 Django Shell
python manage.py shell

# 运行测试
python manage.py test
```


七、注意事项
--------------------------------------------------------------------------------
1. 生产环境部署
   - 将 settings.py 中的 DEBUG 设置为 False
   - 配置 ALLOWED_HOSTS
   - 使用正式的数据库
   - 配置静态文件服务
   - 配置 HTTPS

2. 安全性
   - 修改默认的 SECRET_KEY
   - 修改数据库密码
   - 定期修改管理员密码
   - 配置适当的权限控制

3. 数据备份
   - 定期备份数据库
   - 备份 media 目录中的文件

4. 性能优化
   - 配置数据库索引
   - 使用缓存
   - 配置 CDN 服务


八、技术支持
--------------------------------------------------------------------------------
如有问题，请检查：
1. Python 版本是否符合要求
2. 所有依赖是否正确安装
3. 数据库连接配置是否正确
4. 数据库迁移是否成功执行
5. 查看终端输出的错误信息


================================================================================
                            祝您使用愉快！
================================================================================
