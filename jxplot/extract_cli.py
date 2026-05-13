import sys
import os
from pathlib import Path

def get_doc_path(keyword):
    """像老 junction 一样，通过物理路径直接找 docs 文件夹"""
    # 获取当前文件所在目录 (jxplot)
    base_dir = Path(__file__).parent
    # 向上退一级，找到和 jxplot 平级的 docs 目录
    docs_dir = base_dir.parent / 'docs'
    
    if not docs_dir.exists():
        print(f"[-] 找不到 docs 文件夹: {docs_dir}")
        return

    for doc_file in docs_dir.glob('*.md'):
        if keyword in doc_file.name:
            print(f"\n{'='*20} {doc_file.name} {'='*20}\n")
            with open(doc_file, 'r', encoding='utf-8') as f:
                print(f.read())
            print(f"\n{'='*55}\n")
            return
            
    print(f"[-] 在 docs 文件夹中没有找到包含 '{keyword}' 的说明书。")

def main():
    args = sys.argv[1:]
    
    # 交互模式 (参考你老 cli.py 的风格)
    if not args:
        print("\n============================================================")
        print("  jxeplot - 集群数据提取端")
        print("============================================================")
        module_id = input("[?] 请输入需要运行的脚本序号 (如 101): ").strip()
        if not module_id:
            return
        target_path = input(f"[?] 请输入 {module_id} 的目标文件夹路径 (如 ./): ").strip()
        if not target_path:
            return
            
    # 快捷命令模式
    else:
        command = args[0]
        # 分支 1：查说明书
        if command == "doc":
            if len(args) < 2:
                print("[-] 请输入要查询的编号。例如：jxeplot doc 101")
            else:
                get_doc_path(keyword=args[1])
            return

        # 分支 2：一气呵成提取数据
        module_id = command
        if len(args) >= 2:
            target_path = args[1]
        else:
            target_path = input(f"[?] 请输入 {module_id} 的目标文件夹路径: ").strip()

    # 这里的底层逻辑依然通顺，下一步就可以对接提取脚本
    print(f"\n🚀 [提取端] 准备启动提取模块: {module_id}")
    print(f"📂 目标数据目录: {target_path}")

if __name__ == "__main__":
    main()