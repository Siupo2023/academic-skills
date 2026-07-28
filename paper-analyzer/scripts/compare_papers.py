#!/usr/bin/env python3
"""
Paper Comparison Tool - 跨文档对比分析工具
对比多篇论文在指定维度上的异同
"""

import sys
import json
import argparse
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

# 引用现有的导出模块
sys.path.insert(0, str(Path(__file__).parent))
from export_excel import ELEMENT_NAMES, ELEMENT_KEYS, HEADER_FONT, HEADER_FILL, ELEMENT_FONT, ELEMENT_FILL, CONTENT_FONT, THIN_BORDER, WRAP_ALIGNMENT, style_cell

def create_comparison_sheet(wb, papers, focus_area=None):
    """
    创建跨文档对比工作表

    Args:
        wb: Excel Workbook对象
        papers: 论文列表，每个论文包含title, author, elements
        focus_area: 重点关注领域（可选）
    """
    ws = wb.create_sheet(title="跨文档对比")

    n_papers = len(papers)

    # 设置列宽
    ws.column_dimensions["A"].width = 20  # 维度名称
    for i in range(n_papers):
        col_letter = get_column_letter(2 + i)
        ws.column_dimensions[col_letter].width = 50

    # 标题行
    end_col = get_column_letter(1 + n_papers)
    ws.merge_cells(f"A1:{end_col}1")
    title_cell = ws["A1"]
    title = f"论文对比分析"
    if focus_area:
        title += f" - 重点关注: {focus_area}"
    title_cell.value = title
    style_cell(title_cell, font=Font(name="Microsoft YaHei", bold=True, size=14),
               alignment=Alignment(horizontal="center", vertical="center"))
    ws.row_dimensions[1].height = 30

    # 论文标题行
    row = 3
    ws.cell(row=row, column=1, value="维度 / 论文")
    style_cell(ws.cell(row=row, column=1), font=HEADER_FONT, fill=HEADER_FILL,
               alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"),
               border=THIN_BORDER)

    for i, paper in enumerate(papers):
        cell = ws.cell(row=row, column=2 + i)
        # 使用简短标题
        short_title = paper.get("title", f"论文{i+1}")
        cell.value = f"{short_title}\n({paper.get('author', '')})"
        style_cell(cell, font=Font(name="Microsoft YaHei", bold=True, size=10),
                   fill=PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid"),
                   alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"),
                   border=THIN_BORDER)
    ws.row_dimensions[row].height = 40

    # 12要素对比行
    row = 4
    for elem_name, elem_key in zip(ELEMENT_NAMES, ELEMENT_KEYS):
        # 维度名称
        cell_a = ws.cell(row=row, column=1, value=elem_name)
        style_cell(cell_a, font=ELEMENT_FONT, fill=ELEMENT_FILL,
                   alignment=Alignment(wrap_text=True, vertical="top"),
                   border=THIN_BORDER)

        # 各论文的对应内容
        max_len = 0
        for i, paper in enumerate(papers):
            elements = paper.get("elements", {})
            content = elements.get(elem_key, "")

            # 如果指定了关注领域，高亮相关内容
            if focus_area and focus_area.lower() in content.lower():
                cell = ws.cell(row=row, column=2 + i, value=f"⭐ {content}")
                style_cell(cell, font=CONTENT_FONT,
                           fill=PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid"),
                           alignment=WRAP_ALIGNMENT, border=THIN_BORDER)
            else:
                cell = ws.cell(row=row, column=2 + i, value=content)
                style_cell(cell, font=CONTENT_FONT,
                           alignment=WRAP_ALIGNMENT, border=THIN_BORDER)

            max_len = max(max_len, len(content))

        ws.row_dimensions[row].height = max(45, min(150, max_len * 0.5))
        row += 1

    # 添加对比总结行
    row += 1
    ws.merge_cells(f"A{row}:{end_col}{row}")
    summary_cell = ws.cell(row=row, column=1, value="对比总结")
    style_cell(summary_cell, font=Font(name="Microsoft YaHei", bold=True, size=12),
               alignment=Alignment(horizontal="center", vertical="center"))
    ws.row_dimensions[row].height = 25

    # 一致性分析
    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.cell(row=row, column=1, value="一致性发现")
    style_cell(ws.cell(row=row, column=1), font=Font(name="Microsoft YaHei", bold=True, size=11),
               fill=PatternFill(start_color="D5E8D4", end_color="D5E8D4", fill_type="solid"))

    row += 1
    ws.merge_cells(f"A{row}:{end_col}{row}")
    ws.cell(row=row, column=1, value="[自动分析] 各论文在以下方面具有一致性：")
    style_cell(ws.cell(row=row, column=1), font=CONTENT_FONT,
               alignment=Alignment(wrap_text=True, vertical="top"))
    ws.row_dimensions[row].height = 30

    # 差异性分析
    row += 1
    ws.merge_cells(f"A{row}:B{row}")
    ws.cell(row=row, column=1, value="差异性发现")
    style_cell(ws.cell(row=row, column=1), font=Font(name="Microsoft YaHei", bold=True, size=11),
               fill=PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid"))

    row += 1
    ws.merge_cells(f"A{row}:{end_col}{row}")
    ws.cell(row=row, column=1, value="[自动分析] 各论文在以下方面存在差异：")
    style_cell(ws.cell(row=row, column=1), font=CONTENT_FONT,
               alignment=Alignment(wrap_text=True, vertical="top"))
    ws.row_dimensions[row].height = 30


def create_method_comparison_sheet(wb, papers):
    """创建研究方法专项对比表"""
    ws = wb.create_sheet(title="研究方法对比")

    # 设置列宽
    ws.column_dimensions["A"].width = 25
    ws.column_dimensions["B"].width = 20
    for i in range(len(papers)):
        ws.column_dimensions[get_column_letter(3 + i)].width = 40

    # 标题
    n_papers = len(papers)
    end_col = get_column_letter(2 + n_papers)
    ws.merge_cells(f"A1:{end_col}1")
    title_cell = ws["A1"]
    title_cell.value = "研究方法专项对比"
    style_cell(title_cell, font=Font(name="Microsoft YaHei", bold=True, size=14),
               alignment=Alignment(horizontal="center", vertical="center"))
    ws.row_dimensions[1].height = 30

    # 表头
    row = 3
    headers = ["方法维度", "说明"] + [f"论文{i+1}" for i in range(n_papers)]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col, value=header)
        style_cell(cell, font=HEADER_FONT, fill=HEADER_FILL,
                   alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"),
                   border=THIN_BORDER)
    ws.row_dimensions[row].height = 25

    # 方法维度行
    method_dimensions = [
        ("研究类型", "如: 实证研究/理论研究/案例研究/综述"),
        ("数据收集方法", "如: 问卷/访谈/实验/文献分析"),
        ("样本特征", "如: 样本量、抽样方法"),
        ("数据分析方法", "如: 统计分析/内容分析/扎根理论"),
        ("理论框架", "使用的理论基础或分析框架"),
        ("研究设计", "如: 横断面/纵向/混合方法"),
    ]

    row = 4
    for dim_name, dim_desc in method_dimensions:
        cell_a = ws.cell(row=row, column=1, value=dim_name)
        style_cell(cell_a, font=ELEMENT_FONT, fill=ELEMENT_FILL,
                   alignment=Alignment(wrap_text=True, vertical="top"),
                   border=THIN_BORDER)

        cell_b = ws.cell(row=row, column=2, value=dim_desc)
        style_cell(cell_b, font=Font(name="Microsoft YaHei", size=9, italic=True, color="666666"),
                   alignment=Alignment(wrap_text=True, vertical="top"),
                   border=THIN_BORDER)

        # 提取各论文对应的方法信息
        for i, paper in enumerate(papers):
            elements = paper.get("elements", {})
            method_text = elements.get("研究方法", "")

            # 根据维度关键词提取相关内容
            relevant_content = extract_relevant_content(method_text, dim_name)

            cell = ws.cell(row=row, column=3 + i, value=relevant_content)
            style_cell(cell, font=CONTENT_FONT,
                       alignment=Alignment(wrap_text=True, vertical="top"),
                       border=THIN_BORDER)

        ws.row_dimensions[row].height = 40
        row += 1


def create_findings_comparison_sheet(wb, papers):
    """创建研究发现专项对比表"""
    ws = wb.create_sheet(title="研究发现对比")

    n_papers = len(papers)
    end_col = get_column_letter(1 + n_papers)

    # 标题
    ws.merge_cells(f"A1:{end_col}1")
    title_cell = ws["A1"]
    title_cell.value = "研究发现专项对比"
    style_cell(title_cell, font=Font(name="Microsoft YaHei", bold=True, size=14),
               alignment=Alignment(horizontal="center", vertical="center"))
    ws.row_dimensions[1].height = 30

    # 表头
    row = 3
    ws.cell(row=row, column=1, value="发现类型")
    style_cell(ws.cell(row=row, column=1), font=HEADER_FONT, fill=HEADER_FILL,
               alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"),
               border=THIN_BORDER)

    for i, paper in enumerate(papers):
        cell = ws.cell(row=row, column=2 + i, value=paper.get("title", f"论文{i+1}"))
        style_cell(cell, font=HEADER_FONT, fill=HEADER_FILL,
                   alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"),
                   border=THIN_BORDER)
    ws.row_dimensions[row].height = 25

    # 发现类型行
    finding_types = [
        ("核心结论", "研究结论"),
        ("一致性发现", "一致性发现"),
        ("不一致性发现", "不一致性发现"),
        ("研究贡献", "研究贡献"),
        ("理论贡献", "研究贡献"),  # 从研究贡献中提取
        ("实践贡献", "研究贡献"),  # 从研究贡献中提取
    ]

    row = 4
    for display_name, element_key in finding_types:
        cell_a = ws.cell(row=row, column=1, value=display_name)
        style_cell(cell_a, font=ELEMENT_FONT, fill=ELEMENT_FILL,
                   alignment=Alignment(wrap_text=True, vertical="top"),
                   border=THIN_BORDER)

        for i, paper in enumerate(papers):
            elements = paper.get("elements", {})
            content = elements.get(element_key, "")

            cell = ws.cell(row=row, column=2 + i, value=content)
            style_cell(cell, font=CONTENT_FONT,
                       alignment=Alignment(wrap_text=True, vertical="top"),
                       border=THIN_BORDER)

        ws.row_dimensions[row].height = 50
        row += 1


def extract_relevant_content(text, dimension):
    """从文本中提取与维度相关的内容"""
    if not text:
        return ""

    # 关键词映射
    keywords_map = {
        "研究类型": ["研究", "类型", "设计", "定量", "定性", "实证", "理论"],
        "数据收集方法": ["问卷", "访谈", "实验", "观察", "文献", "数据", "收集"],
        "样本特征": ["样本", "参与者", "被试", "受访者", "对象", "人数"],
        "数据分析方法": ["分析", "统计", "回归", "因子", "聚类", "内容分析"],
        "理论框架": ["理论", "框架", "模型", "范式", "视角"],
        "研究设计": ["设计", "横断面", "纵向", "混合", "实验"],
    }

    keywords = keywords_map.get(dimension, [])

    # 简单提取：查找包含关键词的句子
    sentences = text.split("。")
    relevant = [s.strip() for s in sentences if any(kw in s for kw in keywords)]

    if relevant:
        return "。".join(relevant[:2])  # 返回前两句
    else:
        # 如果没有找到特定关键词，返回前两句作为概览
        return text[:100] + "..." if len(text) > 100 else text


def compare_papers(input_json, output_path, focus_area=None):
    """
    对比多篇论文

    Args:
        input_json: 输入JSON文件路径或JSON字符串
        output_path: 输出Excel文件路径
        focus_area: 重点关注领域（可选）
    """
    # 读取输入数据
    import os
    if os.path.exists(input_json):
        with open(input_json, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = json.loads(input_json)

    papers = data.get("papers", [])

    if len(papers) < 2:
        print("错误: 至少需要2篇论文进行对比")
        return False
    if not all(isinstance(paper, dict) for paper in papers):
        print("错误: papers 中的每一项都必须是对象")
        return False

    # 创建工作簿
    wb = Workbook()
    wb.remove(wb.active)  # 删除默认工作表

    # 创建各个对比工作表
    create_comparison_sheet(wb, papers, focus_area)
    create_method_comparison_sheet(wb, papers)
    create_findings_comparison_sheet(wb, papers)

    # 保存
    output_file = Path(output_path).expanduser()
    output_file.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_file)
    print(f"✅ 对比分析已保存: {output_file}")
    print(f"   - 包含 {len(papers)} 篇论文的对比")
    print(f"   - 共3个工作表: 跨文档对比 / 研究方法对比 / 研究发现对比")
    if focus_area:
        print(f"   - 重点关注: {focus_area}")

    return True


def main():
    parser = argparse.ArgumentParser(description="跨文档论文对比分析")
    parser.add_argument("--input", required=True, help="输入JSON文件路径或JSON字符串")
    parser.add_argument("--output", required=True, help="输出Excel文件路径")
    parser.add_argument("--focus", help="重点关注领域（高亮显示）")

    args = parser.parse_args()

    compare_papers(args.input, args.output, args.focus)


if __name__ == "__main__":
    main()
