import os
import sys

print("=== 诊断 ship.py 文件 ===")
print(f"当前工作目录: {os.getcwd()}")
print(f"文件是否存在: {os.path.exists('ship.py')}")

if os.path.exists('ship.py'):
    print("\n=== ship.py 文件内容 ===")
    with open('ship.py', 'r', encoding='utf-8') as f:
        content = f.read()
        print(repr(content))  # 显示原始内容，包括特殊字符
    
    print("\n=== 尝试分析文件 ===")
    # 检查文件中的类定义
    lines = content.split('\n')
    class_lines = [line for line in lines if 'class' in line]
    print(f"找到的类定义行: {class_lines}")
    
    # 尝试导入并检查属性
    try:
        # 动态执行文件内容来检查可用的名称
        exec_globals = {}
        exec(content, exec_globals)
        print(f"文件中定义的名称: {[name for name in exec_globals if not name.startswith('_')]}")
        
        if 'Ship' in exec_globals:
            print("✓ Ship 类在文件中定义")
            ship_class = exec_globals['Ship']
            print(f"Ship 类型: {type(ship_class)}")
        else:
            print("✗ Ship 类未在文件中定义")
            
    except Exception as e:
        print(f"执行文件时出错: {e}")

print("\n=== 目录中的文件 ===")
for file in os.listdir('.'):
    print(file)