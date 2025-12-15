import ast
import sys

try:
    with open('ship.py', 'r', encoding='utf-8') as f:
        content = f.read()
        print("文件内容:")
        print(content)
        print("\n文件中的类:")
        tree = ast.parse(content)
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                print(f"找到类: {node.name}")
except Exception as e:
    print(f"读取文件时出错: {e}")