import pymysql

print("=" * 60)
print("MySQL 数据库连接测试")
print("=" * 60)

try:
    print("\n[1/3] 连接到 MySQL 服务器...")
    conn = pymysql.connect(
        host='localhost',
        port=3306,
        user='root',
        password='Sj@147258',
        charset='utf8mb4'
    )
    print("  ✓ 连接成功！")
    
    cursor = conn.cursor()
    
    print("\n[2/3] 创建数据库 hr_management...")
    cursor.execute('CREATE DATABASE IF NOT EXISTS hr_management DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
    print("  ✓ 数据库创建成功（或已存在）")
    
    print("\n[3/3] 验证数据库...")
    cursor.execute('SHOW DATABASES')
    databases = cursor.fetchall()
    found = False
    for db in databases:
        if db[0] == 'hr_management':
            found = True
            print(f"  ✓ 数据库确认存在: {db[0]}")
    
    if not found:
        print("  ✗ 数据库未找到！")
    
    cursor.close()
    conn.close()
    
    print("\n" + "=" * 60)
    print("数据库连接测试成功！")
    print("=" * 60)
    
except Exception as e:
    print(f"\n  ✗ 连接失败: {e}")
    print("\n可能的原因：")
    print("  1. MySQL root 用户密码不是空")
    print("  2. MySQL 端口不是 3306")
    print("  3. MySQL 用户权限问题")
    print("\n请检查 MySQL 的连接配置：")
    print("  - 主机: localhost")
    print("  - 端口: 3306")
    print("  - 用户名: root")
    print("  - 密码: (空)")
