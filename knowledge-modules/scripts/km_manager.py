#!/usr/bin/env python3
"""
Knowledge Modules Manager - 知识模块管理脚本
支持提取、管理、搜索和导出知识模块
"""

import sys
import json
import argparse
import os
import re
from pathlib import Path
from datetime import datetime

# 模块存储位置
MODULES_DIR = Path.home() / ".knowledge-modules" / "modules"
INDEX_FILE = Path.home() / ".knowledge-modules" / "index.json"

def init_storage():
    """初始化存储目录"""
    MODULES_DIR.mkdir(parents=True, exist_ok=True)
    if not INDEX_FILE.exists():
        with open(INDEX_FILE, 'w') as f:
            json.dump({"modules": [], "next_id": 1}, f)

def load_index():
    """加载模块索引"""
    init_storage()
    with open(INDEX_FILE, 'r') as f:
        return json.load(f)

def save_index(index):
    """保存模块索引"""
    with open(INDEX_FILE, 'w') as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

def get_next_id(index):
    """获取下一个模块ID"""
    next_id = index.get("next_id", 1)
    index["next_id"] = next_id + 1
    return f"M{next_id:03d}"

def extract_modules_from_text(text, mode="all"):
    """
    从文本中提取知识模块
    mode: concept, method, viewpoint, data, all
    """
    modules = []

    # 简化的模块提取逻辑（实际需要更复杂的NLP）
    if mode in ["concept", "all"]:
        # 提取概念定义（通常包含"定义"、"是指"、"可以定义为"等关键词）
        concept_patterns = [
            r'([^。！？]+[是定义][^。！？]+[。！？])',
            r'([^。！？]+是指[^。！？]+[。！？])',
            r'([^。！？]+可以定义为[^。！？]+[。！？])',
        ]
        for pattern in concept_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                if len(match.strip()) > 10:
                    modules.append({
                        "type": "concept",
                        "content": match.strip()
                    })

    if mode in ["method", "all"]:
        # 提取方法描述（包含"方法"、"采用"、"使用"等关键词）
        method_patterns = [
            r'([^。！？]+采用[^。！？]+方法[^。！？]+[。！？])',
            r'([^。！？]+使用[^。！？]+方法[^。！？]+[。！？])',
            r'([^。！？]+通过[^。！？]+[^。！？]+[。！？])',
        ]
        for pattern in method_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                if len(match.strip()) > 15:
                    modules.append({
                        "type": "method",
                        "content": match.strip()
                    })

    if mode in ["viewpoint", "all"]:
        viewpoint_patterns = [
            r'([^。！？]+(?:认为|指出|主张|表明)[^。！？]+[。！？])',
            r'([^。！？]+(?:结论是|研究发现)[^。！？]+[。！？])',
        ]
        for pattern in viewpoint_patterns:
            for match in re.findall(pattern, text):
                if len(match.strip()) > 15:
                    modules.append({
                        "type": "viewpoint",
                        "content": match.strip(),
                    })

    if mode in ["data", "all"]:
        data_patterns = [
            r'([^。！？]*(?:\d+(?:\.\d+)?%|样本量|受访者|参与者)[^。！？]+[。！？])',
            r'([^。！？]+(?:数据表明|结果显示)[^。！？]+[。！？])',
        ]
        for pattern in data_patterns:
            for match in re.findall(pattern, text):
                if len(match.strip()) > 15:
                    modules.append({
                        "type": "data",
                        "content": match.strip(),
                    })

    return modules

def create_module(module_id, module_type, title, content, related_papers=None, tags=None):
    """创建新模块"""
    now = datetime.now().strftime("%Y-%m-%d")
    module = {
        "module_id": module_id,
        "type": module_type,
        "title": title,
        "content": content,
        "related_papers": related_papers or [],
        "tags": tags or [],
        "dependencies": [],
        "used_in": [],
        "created_at": now,
        "updated_at": now
    }

    # 保存模块文件
    filename = f"{module_id}-{module_type}-{slugify(title)[:20]}.md"
    filepath = MODULES_DIR / filename

    # 生成Markdown内容
    md_content = f"""# {module_id}: {title}

**类型**: {module_type}
**创建时间**: {now}

## 核心内容

{content}

## 相关文献
{chr(10).join(f"- {paper}" for paper in (related_papers or []))}

## 标签
{', '.join(tags or [])}

---

*此模块由 knowledge-modules 自动生成*
"""

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(md_content)

    return module

def slugify(text):
    """将文本转换为URL友好的格式"""
    text = text.lower()
    text = re.sub(r'[\s\-–—]+', '-', text)
    text = re.sub(r'[^\w一-鿿\-]+', '', text)
    return text[:50]

def command_extract(file_path, mode):
    """提取模块命令"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        return {"error": f"无法读取文件: {e}"}

    # 提取模块
    extracted = extract_modules_from_text(text, mode)

    if not extracted:
        return {"message": "未检测到可提取的知识模块", "extracted": 0}

    # 保存模块
    index = load_index()
    results = []

    for item in extracted:
        module_id = get_next_id(index)
        title = item["content"][:30] + "..." if len(item["content"]) > 30 else item["content"]
        module = create_module(
            module_id=module_id,
            module_type=item["type"],
            title=title,
            content=item["content"]
        )
        index["modules"].append({
            "id": module_id,
            "type": item["type"],
            "title": title,
            "created_at": module["created_at"]
        })
        results.append(module)

    save_index(index)

    return {
        "message": f"成功提取 {len(results)} 个知识模块",
        "extracted": len(results),
        "modules": results
    }

def command_list():
    """列出所有模块"""
    index = load_index()
    return {
        "total": len(index["modules"]),
        "modules": index["modules"]
    }

def command_map(format="text"):
    """生成模块关系图"""
    index = load_index()

    if format == "mermaid":
        lines = ["graph TD"]
        for mod in index["modules"]:
            lines.append(f"    {mod['id']}[{mod['title'][:15]}...]")
        return {"graph": "\n".join(lines)}
    elif format == "json":
        return {"modules": index["modules"]}
    else:
        # 文本格式
        lines = ["# 知识模块关系图\n"]
        for mod in index["modules"]:
            lines.append(f"## {mod['id']}: {mod['title']}")
            lines.append(f"- 类型: {mod['type']}")
            lines.append(f"- 创建: {mod.get('created_at', 'N/A')}\n")
        return {"map": "\n".join(lines)}

def command_export(module_ids, output_format="markdown"):
    """导出模块"""
    index = load_index()
    module_ids = module_ids.split(",")

    results = []
    for module_id in module_ids:
        module_id = module_id.strip()
        # 查找模块文件
        for filepath in MODULES_DIR.glob(f"{module_id}-*.md"):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            results.append({
                "id": module_id,
                "content": content
            })
            break

    if not results:
        return {"error": "未找到指定的模块"}

    if output_format == "json":
        return {"modules": results}
    else:
        # Markdown 格式
        output = "# 知识模块导出\n\n"
        for r in results:
            output += r["content"] + "\n\n---\n\n"
        return {"markdown": output}

def command_search(keyword, module_type=None):
    """搜索模块"""
    index = load_index()
    results = []

    for mod in index["modules"]:
        # 搜索标题和类型
        if keyword.lower() in mod["title"].lower():
            if module_type is None or mod["type"] == module_type:
                results.append(mod)

    return {
        "keyword": keyword,
        "type": module_type,
        "count": len(results),
        "results": results
    }

def main():
    parser = argparse.ArgumentParser(description="Knowledge Modules Manager")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # extract
    extract_parser = subparsers.add_parser("extract", help="从文件提取知识模块")
    extract_parser.add_argument("--file", required=True, help="文件路径")
    extract_parser.add_argument("--mode", default="all",
                               choices=["concept", "method", "viewpoint", "data", "all"],
                               help="提取模式")

    # list
    subparsers.add_parser("list", help="列出所有模块")

    # map
    map_parser = subparsers.add_parser("map", help="生成模块关系图")
    map_parser.add_argument("--format", default="text",
                           choices=["text", "mermaid", "json"],
                           help="输出格式")

    # export
    export_parser = subparsers.add_parser("export", help="导出模块")
    export_parser.add_argument("--module-id", required=True, help="模块ID（逗号分隔）")
    export_parser.add_argument("--format", default="markdown",
                              choices=["markdown", "json"],
                              help="输出格式")

    # search
    search_parser = subparsers.add_parser("search", help="搜索模块")
    search_parser.add_argument("--keyword", required=True, help="搜索关键词")
    search_parser.add_argument("--type", choices=["concept", "method", "viewpoint", "data"],
                              help="模块类型")

    args = parser.parse_args()

    if args.command == "extract":
        result = command_extract(args.file, args.mode)
    elif args.command == "list":
        result = command_list()
    elif args.command == "map":
        result = command_map(args.format)
    elif args.command == "export":
        result = command_export(args.module_id, args.format)
    elif args.command == "search":
        result = command_search(args.keyword, args.type)
    else:
        parser.print_help()
        return

    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
