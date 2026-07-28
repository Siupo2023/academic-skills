#!/usr/bin/env python3
"""
Academic Workflow Orchestrator - 学术写作工作流编排器
整合各子技能，提供端到端的学术写作支持
"""

import sys
import json
import argparse
import subprocess
import os
from pathlib import Path
from datetime import datetime

# 技能路径
SKILLS_BASE = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ACADEMIC_SKILLS = SKILLS_BASE.parent

def get_skill_path(skill_name):
    """获取技能路径"""
    return ACADEMIC_SKILLS / skill_name

def run_command(cmd, description=""):
    """运行命令并返回结果"""
    print(f"\n🔄 {description}")
    print(f"   命令: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if result.returncode == 0:
            print(f"   ✅ 成功")
            return result.stdout
        else:
            print(f"   ⚠️  失败: {result.stderr}")
            return result.stdout
    except Exception as e:
        print(f"   ❌ 错误: {e}")
        return None

def workflow_from_scratch(topic, output_path, style="apa", max_papers=10):
    """从零开始撰写综述工作流"""
    print(f"\n{'='*60}")
    print(f"🚀 从零开始撰写综述")
    print(f"   主题: {topic}")
    print(f"   输出: {output_path}")
    print(f"   格式: {style}")
    print(f"{'='*60}")

    results = {
        "workflow": "from-scratch",
        "topic": topic,
        "steps": []
    }

    # Step 1: 关键词校准
    print(f"\n【步骤 1/7】关键词校准")
    keywords = topic.replace(",", " ").split()
    keywords_str = ",".join(keywords[:3])  # 取前3个关键词
    cmd = ["python3", f"{get_skill_path('literature-review')}/scripts/lit_search.py",
           "keyword-calibrate", "--keywords", keywords_str]
    result = run_command(cmd, "验证学术关键词表达")
    step1 = {"step": 1, "name": "关键词校准", "result": result}
    results["steps"].append(step1)

    # Step 2: 文献搜索
    print(f"\n【步骤 2/7】文献搜索")
    cmd = ["python3", f"{get_skill_path('literature-review')}/scripts/lit_search.py",
           "search", topic, "--source", "all", "--limit", str(max_papers)]
    result = run_command(cmd, f"搜索相关文献 (最多{max_papers}篇)")
    step2 = {"step": 2, "name": "文献搜索", "result": result}
    results["steps"].append(step2)

    # Step 3: 论文分析（需要用户提供PDF文件）
    print(f"\n【步骤 3/7】论文分析")
    print("   💡 提示: 请提供已下载的PDF文件路径")
    print("   或使用 literature-review 的搜索结果中的DOI获取论文")
    step3 = {"step": 3, "name": "论文分析", "result": "需要PDF文件"}
    results["steps"].append(step3)

    # Step 4: 提取知识模块
    print(f"\n【步骤 4/7】提取知识模块")
    cmd = ["python3", f"{get_skill_path('knowledge-modules')}/scripts/km_manager.py",
           "extract", "--help"]
    result = run_command(cmd, "查看知识模块提取命令")
    step4 = {"step": 4, "name": "知识模块提取", "result": result}
    results["steps"].append(step4)

    # Step 5: 生成综述
    print(f"\n【步骤 5/7】生成综述")
    cmd = ["python3", f"{get_skill_path('literature-synthesis')}/scripts/lit_synthesis.py",
           "rewrite", "--help"]
    result = run_command(cmd, "查看综述生成命令")
    step5 = {"step": 5, "name": "生成综述", "result": result}
    results["steps"].append(step5)

    # Step 6: 验证引用
    print(f"\n【步骤 6/7】验证引用")
    if os.path.exists(output_path):
        cmd = ["python3", f"{get_skill_path('citation-verify')}/scripts/citation_verify.py",
               "check-all", "--file", output_path, "--style", style]
        result = run_command(cmd, "验证引用格式和完整性")
        step6 = {"step": 6, "name": "验证引用", "result": result}
    else:
        step6 = {"step": 6, "name": "验证引用", "result": "文件不存在，跳过"}
    results["steps"].append(step6)

    # Step 7: 生成工作流报告
    print(f"\n【步骤 7/7】生成工作流报告")
    results["timestamp"] = datetime.now().isoformat()
    results["output"] = output_path

    report_dir = Path(output_path).expanduser().parent
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"workflow_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n📊 工作流报告已保存: {report_path}")

    return results

def workflow_optimize(file_path, style="apa", focus=None):
    """优化现有综述工作流"""
    print(f"\n{'='*60}")
    print(f"🔧 优化现有综述")
    print(f"   文件: {file_path}")
    print(f"   格式: {style}")
    if focus:
        print(f"   重点关注: {focus}")
    print(f"{'='*60}")

    results = {
        "workflow": "optimize",
        "file": file_path,
        "steps": []
    }

    if not os.path.exists(file_path):
        print(f"❌ 文件不存在: {file_path}")
        return None

    # Step 1: 诊断综述
    print(f"\n【步骤 1/5】诊断综述")
    cmd = ["python3", f"{get_skill_path('literature-synthesis')}/scripts/lit_synthesis.py",
           "diagnose", "--file", file_path]
    result = run_command(cmd, "分析综述结构和问题")
    step1 = {"step": 1, "name": "诊断综述", "result": result}
    results["steps"].append(step1)

    # Step 2: 识别缺口
    print(f"\n【步骤 2/5】识别研究缺口")
    cmd = ["python3", f"{get_skill_path('literature-synthesis')}/scripts/lit_synthesis.py",
           "find-gaps", "--file", file_path]
    result = run_command(cmd, "识别文献缺口")
    step2 = {"step": 2, "name": "识别缺口", "result": result}
    results["steps"].append(step2)

    # Step 3: 验证引用
    print(f"\n【步骤 3/5】验证引用")
    cmd = ["python3", f"{get_skill_path('citation-verify')}/scripts/citation_verify.py",
           "check-all", "--file", file_path, "--style", style]
    result = run_command(cmd, "全面验证引用")
    step3 = {"step": 3, "name": "验证引用", "result": result}
    results["steps"].append(step3)

    # Step 4: 重构综述
    print(f"\n【步骤 4/5】重构综述")
    cmd = ["python3", f"{get_skill_path('literature-synthesis')}/scripts/lit_synthesis.py",
           "rewrite", "--file", file_path, "--help"]
    result = run_command(cmd, "查看重构命令")
    step4 = {"step": 4, "name": "重构综述", "result": result}
    results["steps"].append(step4)

    # Step 5: 生成报告
    print(f"\n【步骤 5/5】生成优化报告")
    results["timestamp"] = datetime.now().isoformat()

    report_path = Path(file_path).parent / f"optimize_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n📊 优化报告已保存: {report_path}")

    return results

def workflow_analyze_papers(files, output_dir, compare=True):
    """快速文献分析包"""
    print(f"\n{'='*60}")
    print(f"📚 批量分析论文")
    print(f"   文件数: {len(files)}")
    print(f"   输出目录: {output_dir}")
    print(f"   生成对比: {compare}")
    print(f"{'='*60}")

    results = {
        "workflow": "analyze-papers",
        "files": files,
        "output_dir": output_dir,
        "steps": []
    }

    os.makedirs(output_dir, exist_ok=True)

    # 分析每篇论文
    for i, file_path in enumerate(files, 1):
        print(f"\n【分析论文 {i}/{len(files)}】{file_path}")
        if not os.path.exists(file_path):
            print(f"   ⚠️  文件不存在，跳过")
            continue

        # 这里可以调用 paper-analyzer
        step = {
            "step": i,
            "name": f"分析论文 {Path(file_path).name}",
            "file": file_path,
            "result": "需要使用 paper-analyzer 技能进行分析"
        }
        results["steps"].append(step)

    # 跨文档对比
    if compare and len(files) > 1:
        print(f"\n【跨文档对比】生成对比表")
        step = {
            "step": len(files) + 1,
            "name": "跨文档对比",
            "result": "需要使用 paper-analyzer compare 功能"
        }
        results["steps"].append(step)

    results["timestamp"] = datetime.now().isoformat()

    report_path = Path(output_dir) / f"analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n📊 分析报告已保存: {report_path}")

    return results

def workflow_check_citations(file_path, style="apa", fix=False):
    """引用质量检查包"""
    print(f"\n{'='*60}")
    print(f"✅ 引用质量检查")
    print(f"   文件: {file_path}")
    print(f"   格式: {style}")
    print(f"   自动修复: {fix}")
    print(f"{'='*60}")

    if not os.path.exists(file_path):
        print(f"❌ 文件不存在: {file_path}")
        return None

    cmd = ["python3", f"{get_skill_path('citation-verify')}/scripts/citation_verify.py",
           "check-all", "--file", file_path, "--style", style]

    result = run_command(cmd, "执行全面引用检查")
    print(f"\n{result}")

    return result

def workflow_extract_modules(files, output_dir, mode="all"):
    """知识模块提取包"""
    print(f"\n{'='*60}")
    print(f"🧩 提取知识模块")
    print(f"   文件数: {len(files)}")
    print(f"   输出目录: {output_dir}")
    print(f"   提取模式: {mode}")
    print(f"{'='*60}")

    os.makedirs(output_dir, exist_ok=True)

    results = {
        "workflow": "extract-modules",
        "files": files,
        "output_dir": output_dir,
        "mode": mode,
        "steps": []
    }

    # 从文本文件中提取模块
    for i, file_path in enumerate(files, 1):
        print(f"\n【处理 {i}/{len(files)}】{Path(file_path).name}")

        if not os.path.exists(file_path):
            result = "文件不存在，跳过"
        else:
            cmd = [
                "python3",
                f"{get_skill_path('knowledge-modules')}/scripts/km_manager.py",
                "extract",
                "--file",
                file_path,
                "--mode",
                mode,
            ]
            result = run_command(cmd, "提取知识模块")

        step = {
            "step": i,
            "name": f"处理 {Path(file_path).name}",
            "file": file_path,
            "result": result,
        }
        results["steps"].append(step)

    # 生成模块映射
    print(f"\n【生成模块映射】")
    cmd = ["python3", f"{get_skill_path('knowledge-modules')}/scripts/km_manager.py",
           "map", "--format", "mermaid"]
    result = run_command(cmd, "生成模块映射")
    results["module_map"] = result

    results["timestamp"] = datetime.now().isoformat()

    report_path = Path(output_dir) / f"modules_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n📊 模块报告已保存: {report_path}")

    return results

def main():
    parser = argparse.ArgumentParser(description="Academic Workflow Orchestrator")
    subparsers = parser.add_subparsers(dest="command", help="可用工作流")

    # from-scratch
    scratch_parser = subparsers.add_parser("from-scratch", help="从零开始撰写综述")
    scratch_parser.add_argument("--topic", required=True, help="研究主题")
    scratch_parser.add_argument("--output", required=True, help="输出文件路径")
    scratch_parser.add_argument("--style", default="apa", choices=["apa", "mla", "gbt", "chicago"])
    scratch_parser.add_argument("--max-papers", type=int, default=10, help="最大分析论文数")

    # optimize
    optimize_parser = subparsers.add_parser("optimize", help="优化现有综述")
    optimize_parser.add_argument("--file", required=True, help="综述文件路径")
    optimize_parser.add_argument("--style", default="apa", choices=["apa", "mla", "gbt", "chicago"])
    optimize_parser.add_argument("--focus", help="重点关注领域")

    # analyze-papers
    analyze_parser = subparsers.add_parser("analyze-papers", help="批量分析论文")
    analyze_parser.add_argument("--files", required=True, help="论文文件路径(逗号分隔)")
    analyze_parser.add_argument("--output", required=True, help="输出目录")
    analyze_parser.add_argument("--compare", action="store_true", default=True, help="生成对比表")

    # check-citations
    check_parser = subparsers.add_parser("check-citations", help="检查引用质量")
    check_parser.add_argument("--file", required=True, help="综述文件路径")
    check_parser.add_argument("--style", default="apa", choices=["apa", "mla", "gbt", "chicago"])
    check_parser.add_argument("--fix", action="store_true", help="自动修复可修复的问题")

    # extract-modules
    modules_parser = subparsers.add_parser("extract-modules", help="提取知识模块")
    modules_parser.add_argument("--files", required=True, help="论文文件路径(逗号分隔)")
    modules_parser.add_argument("--output", required=True, help="输出目录")
    modules_parser.add_argument(
        "--mode",
        default="all",
        choices=["all", "concept", "method", "viewpoint", "data"],
    )

    args = parser.parse_args()

    if args.command == "from-scratch":
        workflow_from_scratch(args.topic, args.output, args.style, args.max_papers)
    elif args.command == "optimize":
        workflow_optimize(args.file, args.style, args.focus)
    elif args.command == "analyze-papers":
        files = args.files.split(",")
        workflow_analyze_papers(files, args.output, args.compare)
    elif args.command == "check-citations":
        workflow_check_citations(args.file, args.style, args.fix)
    elif args.command == "extract-modules":
        files = args.files.split(",")
        workflow_extract_modules(files, args.output, args.mode)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
