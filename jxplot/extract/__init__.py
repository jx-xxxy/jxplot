import os

def show_doc(keyword):
    """全局共享的文档读取函数"""
    # 自动向上找两层，定位到项目的根目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(current_dir)
    docs_dir = os.path.join(root_dir, 'docs')

    if not os.path.exists(docs_dir):
        print(f"[错误] 找不到 docs 文件夹: {docs_dir}")
        return

    # 遍历 docs 文件夹，找包含关键词的 md 文件
    for filename in os.listdir(docs_dir):
        if keyword in filename and filename.endswith('.md'):
            doc_path = os.path.join(docs_dir, filename)
            print(f"\n{'='*20} {filename} {'='*20}\n")
            with open(doc_path, 'r', encoding='utf-8') as f:
                print(f.read())
            print(f"\n{'='*55}\n")
            return
            
    print(f"[提示] 在 docs 文件夹中没有找到包含 '{keyword}' 的说明书。")