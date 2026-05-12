#!/usr/bin/env python3
"""
Literature Synthesis - 文献综述合成与重构
用于诊断、重构和改写学术文献综述内容
"""

import argparse
import sys
import os
from pathlib import Path


def read_file(file_path: str) -> str:
    """读取文件内容"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"❌ 读取文件失败: {e}", file=sys.stderr)
        sys.exit(1)


def diagnose(content: str, section: str = None) -> dict:
    """
    诊断文献综述的逻辑问题

    返回诊断结果字典，供 LLM 使用
    """
    return {
        "action": "diagnose",
        "content": content,
        "section": section,
        "instructions": """
请分析这段文献综述，识别以下问题：
1. 逻辑断层 - 论点之间缺少过渡或连接
2. 重复内容 - 相同或相似的观点多次出现
3. 缺少论证 - 有论点但没有文献支撑
4. 表达不清 - 句子结构混乱、术语使用不当

输出格式：
- 🔴 逻辑断层：位置、问题、建议
- 🟡 重复内容：位置、内容、建议
- 🟢 缺少论证：位置、论点、问题、建议
- 🟠 表达不清：位置、问题、建议
"""
    }


def restructure(content: str, mode: str) -> dict:
    """
    重构文献综述的结构

    返回重构结果字典，供 LLM 使用
    """
    mode_descriptions = {
        "thematic": "按主题（thematic）重构 - 将相似主题的内容归类",
        "methodological": "按方法（methodological）重构 - 按研究方法分类",
        "chronological": "按时间（chronological）重构 - 按时间线排序"
    }

    return {
        "action": "restructure",
        "content": content,
        "mode": mode,
        "mode_description": mode_descriptions.get(mode, ""),
        "instructions": f"""
请按 {mode} 模式重构这段文献综述。

重构要求：
1. 分析原文的结构和内容
2. 识别所有主要论点和支持论据
3. 按 {mode_descriptions.get(mode, mode)} 重新组织内容
4. 生成新的结构大纲
5. 标注每个新段落对应原文的哪个部分（如 [原第2章第1段]）
6. 如果可能，生成逻辑关系图（用 ASCII 或 mermaid 格式）

输出格式：
## 重构后的结构大纲
[新的结构]

### 逻辑关系图
[可选，用文字或 mermaid 表示]

### 段落迁移建议
[标注每个新段落来自原文的哪个部分]
"""
    }


def rewrite(content: str, section: str = None, focus: str = "logic") -> dict:
    """
    改写文献综述内容

    返回改写结果字典，供 LLM 使用
    """
    focus_descriptions = {
        "logic": "优化逻辑 - 改善段落间的连贯性和论证的严密性",
        "expression": "优化表达 - 提升语言的简洁性和学术性",
        "both": "同时优化逻辑和表达"
    }

    return {
        "action": "rewrite",
        "content": content,
        "section": section,
        "focus": focus,
        "focus_description": focus_descriptions.get(focus, ""),
        "instructions": f"""
请改写这段文献综述，重点 {focus_descriptions.get(focus, focus)}。

改写要求：
1. 保留所有核心论点，不改变原意
2. 保留所有引用标记（如 [Author, Year] 或 (Author, Year)）
3. {focus_descriptions.get(focus, focus)}
4. 如果发现逻辑问题，在改写中修正
5. 保持学术写作风格
6. 提升可读性和连贯性

输出格式：
## 改写后的内容
[改写后的文本]

## 变更说明
- 修改了哪些逻辑问题
- 优化了哪些表达
- 保留了哪些原文
- 增加了什么内容（如果有）

## 引用标记位置
[列出所有引用标记的位置，方便核对]
"""
    }


def find_gaps(content: str, topic: str = None) -> dict:
    """
    识别文献综述中的缺口

    返回缺口识别结果字典，供 LLM 使用
    """
    return {
        "action": "find_gaps",
        "content": content,
        "topic": topic,
        "instructions": """
请分析这段文献综述，识别缺少文献支撑的地方。

分析维度：
1. 论点是否都有文献支撑
2. 是否有重要的相关文献被遗漏
3. 是否有最新的研究进展未涵盖
4. 是否有对比研究缺失
5. 是否有反面观点未提及

输出格式：
## 文献缺口清单
1. **位置**：[章节/段落]
   - **论点**：[论点内容]
   - **缺少什么**：[缺少的支撑文献类型]
   - **建议**：[建议搜索的关键词或文献类型]

## 推荐搜索的关键词
- [关键词1]
- [关键词2]
- ...

## 推荐补充的文献类型
- [文献类型1]
- [文献类型2]
- ...
"""
    }


def main():
    parser = argparse.ArgumentParser(
        description="Literature Synthesis - 文献综述合成与重构工具",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # diagnose 命令
    diagnose_parser = subparsers.add_parser('diagnose', help='诊断文献综述的逻辑问题')
    diagnose_parser.add_argument('--file', required=True, help='文献综述文件路径')
    diagnose_parser.add_argument('--section', help='指定章节（如 2 表示第2章）')

    # restructure 命令
    restructure_parser = subparsers.add_parser('restructure', help='重构文献综述的结构')
    restructure_parser.add_argument('--file', required=True, help='文献综述文件路径')
    restructure_parser.add_argument('--mode', required=True, choices=['thematic', 'methodological', 'chronological'],
                                     help='重构模式：thematic(主题)/methodological(方法)/chronological(时间)')

    # rewrite 命令
    rewrite_parser = subparsers.add_parser('rewrite', help='改写文献综述内容')
    rewrite_parser.add_argument('--file', required=True, help='文献综述文件路径')
    rewrite_parser.add_argument('--section', help='指定章节（如 2 表示第2章）')
    rewrite_parser.add_argument('--focus', choices=['logic', 'expression', 'both'], default='logic',
                                help='改写重点：logic(逻辑)/expression(表达)/both(同时)')

    # find-gaps 命令
    gaps_parser = subparsers.add_parser('find-gaps', help='识别文献综述中的缺口')
    gaps_parser.add_argument('--file', required=True, help='文献综述文件路径')
    gaps_parser.add_argument('--topic', help='指定主题')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # 读取文件
    content = read_file(args.file)

    # 根据命令执行相应操作
    if args.command == 'diagnose':
        result = diagnose(content, args.section)
    elif args.command == 'restructure':
        result = restructure(content, args.mode)
    elif args.command == 'rewrite':
        result = rewrite(content, args.section, args.focus)
    elif args.command == 'find-gaps':
        result = find_gaps(content, args.topic)
    else:
        parser.print_help()
        sys.exit(1)

    # 输出结果（JSON 格式，便于 LLM 处理）
    import json
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
