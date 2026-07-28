#!/usr/bin/env python3
"""
Citation Verification Tool - 学术引用验证工具
检查引用格式、完整性、DOI有效性
"""

import sys
import json
import argparse
import re
from pathlib import Path
from datetime import datetime
import requests

REQUEST_TIMEOUT = 10

# 正则表达式模式
APA_JOURNAL = re.compile(r'^([A-Z][a-z]+,?\s+(?:et\s+al\.?)?(?:,\s+[A-Z][a-z]+,?\s+)*\(?\d{4}\))\.?\s+.*?\.\s+.*,?\s+\d+.*?\.')
DOI_PATTERN = re.compile(
    r'(?:https?://doi\.org/)?10\.[0-9]{4,9}/[-._;()/:A-Z0-9]+',
    re.IGNORECASE,
)

def extract_citations(text):
    """从文本中提取引用"""
    citations = []

    # 提取括号内的引用 (Author, Year) 或 (Author et al., Year)
    parenthetical = re.findall(r'\(([^)]+?\s+(?:et\s+al\.?)?,?\s+\d{4}[a-z]?)\)', text)
    citations.extend(parenthetical)

    # 提取叙述性引用 Author (Year)
    narrative = re.findall(r'([A-Z][a-z]+(?:\s+et\s+al\.?)?(?:,\s+[A-Z][a-z]+)*?)\s+\(\d{4}[a-z]?\)', text)
    citations.extend(narrative)

    # 提取参考文献条目
    ref_lines = re.findall(r'^[\s]*(?:[-*]?\d+\.?\s+)?([A-Z][^-].+?)$', text, re.MULTILINE)
    refs = [ref[0] for ref in ref_lines if len(ref[0]) > 20]
    citations.extend(refs)

    return list(set(citations))

def check_apa_format(citation):
    """检查 APA 格式"""
    issues = []

    # 检查基本结构
    if not re.search(r'\(\d{4}\)', citation):
        issues.append("缺少年份")

    # 检查作者格式
    if re.search(r'[a-z]\.\s+[A-Z]', citation):
        issues.append("作者姓名首字母缩写后应有空格")

    # 检查斜体（Markdown中用 * 或 _ 表示）
    # 在纯文本中无法直接验证，提示用户

    return issues

def check_completeness(citation):
    """检查引用完整性"""
    issues = []
    missing = []

    # 检查是否有作者
    if not re.search(r'[A-Z][a-z]+', citation):
        missing.append("作者")

    # 检查是否有年份
    if not re.search(r'\d{4}', citation):
        missing.append("年份")

    # 检查是否有标题
    # 简化检查：引用长度应大于50字符
    if len(citation) < 30:
        missing.append("标题或期刊信息")

    if missing:
        issues.append(f"缺少字段: {', '.join(missing)}")

    return issues

def validate_doi(citation):
    """验证 DOI 有效性"""
    doi_match = DOI_PATTERN.search(citation)

    if not doi_match:
        return {"found": False, "message": "未找到 DOI"}

    doi = doi_match.group(0)
    if doi.startswith("10."):
        doi = "https://doi.org/" + doi

    try:
        response = requests.head(doi, timeout=REQUEST_TIMEOUT, allow_redirects=True)
        is_valid = 200 <= response.status_code < 400
        return {
            "found": True,
            "doi": doi,
            "valid": is_valid,
            "status_code": response.status_code
        }
    except Exception as e:
        return {"found": True, "doi": doi, "valid": False, "error": str(e)}

def check_format(text, style="apa"):
    """格式检查命令"""
    citations = extract_citations(text)

    results = []
    for i, citation in enumerate(citations[:20], 1):  # 限制前20个
        issues = []

        if style == "apa":
            issues.extend(check_apa_format(citation))

        results.append({
            "index": i,
            "citation": citation[:80] + "..." if len(citation) > 80 else citation,
            "issues": issues,
            "status": "OK" if not issues else "ISSUES"
        })

    return {
        "total_citations": len(citations),
        "checked": len(results),
        "style": style,
        "results": results
    }

def check_completeness_cmd(text):
    """完整性检查命令"""
    citations = extract_citations(text)

    results = []
    for i, citation in enumerate(citations[:20], 1):
        issues = check_completeness(citation)

        results.append({
            "index": i,
            "citation": citation[:80] + "..." if len(citation) > 80 else citation,
            "issues": issues,
            "status": "COMPLETE" if not issues else "INCOMPLETE"
        })

    return {
        "total_citations": len(citations),
        "checked": len(results),
        "results": results
    }

def check_doi_cmd(text):
    """DOI 验证命令"""
    citations = extract_citations(text)

    results = []
    valid_count = 0

    for i, citation in enumerate(citations[:20], 1):
        doi_result = validate_doi(citation)

        if doi_result.get("found"):
            if doi_result.get("valid"):
                valid_count += 1

        results.append({
            "index": i,
            "citation": citation[:80] + "..." if len(citation) > 80 else citation,
            "doi_result": doi_result
        })

    return {
        "total_citations": len(citations),
        "checked": len(results),
        "valid_dois": valid_count,
        "valid_rate": f"{valid_count/len(results)*100:.1f}%" if results else "N/A",
        "results": results
    }

def check_all(text, style="apa"):
    """一键全检"""
    format_result = check_format(text, style)
    completeness_result = check_completeness_cmd(text)
    doi_result = check_doi_cmd(text)

    # 计算分数
    total_issues = sum(len(r["issues"]) for r in format_result["results"])
    total_incomplete = sum(1 for r in completeness_result["results"] if r["status"] == "INCOMPLETE")
    valid_doi_rate = float(doi_result["valid_rate"].replace("%", "")) if doi_result["valid_rate"] != "N/A" else 0

    score = 100 - (total_issues * 5) - (total_incomplete * 3) - ((100 - valid_doi_rate) * 0.2)
    score = max(0, min(100, score))

    return {
        "score": f"{score:.0f}/100",
        "format_check": format_result,
        "completeness_check": completeness_result,
        "doi_check": doi_result,
        "timestamp": datetime.now().isoformat()
    }

def main():
    parser = argparse.ArgumentParser(description="Citation Verification Tool")
    subparsers = parser.add_subparsers(dest="command", help="可用命令", required=True)

    # format
    format_parser = subparsers.add_parser("format", help="检查引用格式")
    format_parser.add_argument("--file", required=True, help="文件路径")
    format_parser.add_argument("--style", default="apa", choices=["apa", "mla", "gbt", "chicago"])

    # completeness
    completeness_parser = subparsers.add_parser("completeness", help="检查引用完整性")
    completeness_parser.add_argument("--file", required=True, help="文件路径")

    # verify
    verify_parser = subparsers.add_parser("verify", help="对照原文验证")
    verify_parser.add_argument("--file", required=True, help="综述文件路径")
    verify_parser.add_argument("--source", help="原文路径")
    verify_parser.add_argument("--citation", help="指定引用")

    # doi
    doi_parser = subparsers.add_parser("doi", help="验证 DOI")
    doi_parser.add_argument("--file", required=True, help="文件路径")

    # check-all
    checkall_parser = subparsers.add_parser("check-all", help="一键全检")
    checkall_parser.add_argument("--file", required=True, help="文件路径")
    checkall_parser.add_argument("--style", default="apa", choices=["apa", "mla", "gbt", "chicago"])

    args = parser.parse_args()

    # 读取文件
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        print(json.dumps({"error": f"无法读取文件: {e}"}))
        return

    if args.command == "format":
        result = check_format(text, args.style)
    elif args.command == "completeness":
        result = check_completeness_cmd(text)
    elif args.command == "verify":
        result = {
            "message": "对照原文验证需要人工参与",
            "file": args.file,
            "source": args.source,
            "citation": args.citation,
            "instructions": [
                "1. 打开原文文件",
                "2. 对比引用内容",
                "3. 检查作者、年份、标题、页码",
                "4. 验证引用是否准确反映原文"
            ]
        }
    elif args.command == "doi":
        result = check_doi_cmd(text)
    elif args.command == "check-all":
        result = check_all(text, args.style)
    else:
        parser.print_help()
        return

    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
