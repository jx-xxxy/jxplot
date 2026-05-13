import sys
import os
from pathlib import Path

def get_doc_path(keyword):
    """通过物理路径直接找 docs 文件夹，支持穿透子目录扫描"""
    # 获取当前文件所在目录 (jxplot)
    base_dir = Path(__file__).parent
    # 向上退一级，找到和 jxplot 平级的 docs 目录
    docs_dir = base_dir.parent / 'docs'
    
    if not docs_dir.exists():
        print(f"[-] 找不到 docs 文件夹: {docs_dir}")
        return

    # 使用 rglob 递归遍历 docs 及其所有子文件夹（如 docs/basic）下的 md 文件
    for doc_file in docs_dir.rglob('*.md'):
        if keyword in doc_file.name:
            print(f"\n{'='*20} {doc_file.name} {'='*20}\n")
            with open(doc_file, 'r', encoding='utf-8') as f:
                print(f.read())
            print(f"\n{'='*55}\n")
            return
            
    print(f"[-] 在 docs 文件夹树中没有找到包含 '{keyword}' 的说明书。")

def main():
    args = sys.argv[1:]
    
    # 交互模式
    if not args:
        print("\n============================================================")
        print("  jxvplot - 本地数据渲染端")
        print("============================================================")
        module_id = input("[?] 请输入需要运行的画图脚本序号 (如 101): ").strip()
        if not module_id:
            return
        target_path = input(f"[?] 请输入 {module_id} 的 .npz 数据文件路径 (如 ./data.npz): ").strip()
        if not target_path:
            return
            
    # 快捷命令模式
    else:
        command = args[0]
        # 分支 1：查说明书
        if command == "doc":
            if len(args) < 2:
                print("[-] 请输入要查询的编号。例如：jxvplot doc 101")
            else:
                get_doc_path(keyword=args[1])
            return

        # 分支 2：一气呵成渲染数据
        module_id = command
        if len(args) >= 2:
            target_path = args[1]
        else:
            target_path = input(f"[?] 请输入 {module_id} 的 .npz 数据文件路径: ").strip()

    # 底层逻辑交接处，后续对接具体画图脚本
    print(f"\n🎨 [画图端] 准备启动渲染模块: {module_id}")
    print(f"📄 加载数据文件: {target_path}")

if __name__ == "__main__":
    main()