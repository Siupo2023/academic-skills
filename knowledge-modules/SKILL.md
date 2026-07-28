---
name: knowledge-modules
version: 1.0.0
description: 知识模块管理技能 - 提取、组织、管理和复用学术研究中的知识模块。支持跨文档知识提取、模块关系映射、模块化写作和导出。
---

# Knowledge Modules - 知识模块管理

帮助从多篇文献中提取可复用的知识模块，建立模块化的知识体系，支持论文写作中的内容复用。

## 核心概念

**知识模块** = "知识积木"
- 围绕一个概念或论点
- 从多篇文献提取相关论述
- 组成一个可复用的知识单元
- 可在不同章节/论文中复用

示例模块：
- M1: sociotechnical imaginaries 概念定义与演变（3 篇文献）
- M2: AI 叙述的 performative politics（4 篇文献）
- M3: 知识工作者与 AI：信任、效率、批判性思维（4 篇文献）

## 核心能力

### 📦 模块提取 (Extract)
- 从文献中识别可复用的知识单元
- 按类型分类：概念、方法、观点、数据
- 自动生成模块编号和标签

### 🔗 关系映射 (Map)
- 生成模块清单或 Mermaid 节点图
- 便于后续人工补充模块关系

### 💾 模块管理 (Manage)
- 本地保存模块 Markdown 和 JSON 索引
- 支持列出和检索已提取模块

### 📤 导出功能 (Export)
- 导出到 Markdown（用于论文写作）
- 导出模块清单
- 生成引用清单

## 命令说明

### 1. 提取模块

```bash
knowledge-modules +extract --file <文件路径> --mode <模式>
```

**参数**：
- `--file`：文献综述/论文文件路径（必需）
- `--mode`：提取模式（每次选择一种）
  - `concept`：概念定义
  - `method`：研究方法
  - `viewpoint`：核心观点
  - `data`：实证数据
  - `all`：全部类型

**输出**：
- 模块编号（M001, M002, ...）
- 模块类型
- 模块内容
- 相关文献引用

**示例**：
```bash
knowledge-modules +extract --file ~/论文/chapter2.md --mode concept,method
```

---

### 2. 查看模块关系

```bash
knowledge-modules +map [--format <格式>]
```

**参数**：
- `--format`：输出格式（可选）
  - `text`：文本格式（默认）
  - `mermaid`：Mermaid 图表
  - `json`：JSON 格式

**输出**：
- 模块清单或 Mermaid 节点图

**示例**：
```bash
knowledge-modules +map --format mermaid
```

---

### 3. 导出模块

```bash
knowledge-modules +export --module-id <模块ID> --format <格式>
```

**参数**：
- `--module-id`：模块ID（必需，如 M001 或 M001,M002,M003）
- `--format`：输出格式（必需）
  - `markdown`：Markdown 格式
  - `json`：JSON 格式

**输出**：
- 模块内容
- 相关引用
- 使用建议

**示例**：
```bash
knowledge-modules +export --module-id M001,M003 --format markdown
```

---

### 4. 搜索模块

```bash
knowledge-modules +search --keyword <关键词>
```

**参数**：
- `--keyword`：搜索关键词（必需）
- `--type`：模块类型（可选）

**输出**：
- 匹配的模块列表
- 模块摘要
- 相关度评分

**示例**：
```bash
knowledge-modules +search --keyword "attention" --type concept
```

---

## 工作流

### 工作流 1：从零开始建立知识库

```bash
# Step 1: 从论文中提取模块
knowledge-modules +extract --file 论文集.md --mode all

# Step 2: 查看模块关系
knowledge-modules +map --format mermaid

# Step 3: 人工检查模块关系后，导出用于写作
knowledge-modules +export --module-id M001,M003 --format markdown
```

---

### 工作流 2：补充现有综述

```bash
# Step 1: 识别需要补充的模块
knowledge-modules +search --keyword "自注意力"

# Step 2: 从新文献中提取补充模块
knowledge-modules +extract --file 新文献.pdf --mode concept

# Step 3: 人工整理并导出所需模块
knowledge-modules +export --module-id M001,M005 --format markdown
```

---

### 工作流 3：基于模块写作

```bash
# Step 1: 选择需要的模块
knowledge-modules +search --keyword "Transformer"

# Step 2: 导出模块内容
knowledge-modules +export --module-id M001,M002,M003 --format markdown

# Step 3: 用 literature-synthesis 组装
literature-synthesis +rewrite --file 综述.md --use-modules M001,M002,M003
```

---

## 模块结构

每个知识模块包含：

```yaml
module_id: M001
type: concept  # concept, method, viewpoint, data
title: "自注意力机制的定义与演变"
content: |
  自注意力机制（Self-Attention）是一种...
related_papers:
  - "Vaswani et al., 2017, Attention is All You Need"
  - "Devlin et al., 2018, BERT"
tags: ["attention", "self-attention", "transformer"]
dependencies: []  # 依赖的其他模块
used_in: ["chapter2", "chapter3"]  # 使用位置
created_at: "2026-05-12"
updated_at: "2026-05-12"
```

---

## 存储位置

知识模块存储在：
```
~/.knowledge-modules/
├── modules/
│   ├── M001-concept-self-attention.md
│   ├── M002-method-fine-tuning.md
│   └── M003-viewpoint-ai-ethics.md
├── index.json  # 模块索引
└── config.yaml  # 配置文件
```

---

## 输出格式

### 模块清单格式

```markdown
# 知识模块清单

## M001: 自注意力机制（概念）

**类型**: 概念定义
**来源文献**: 3 篇
**使用位置**: 第2章第2节、第3章第1节

### 核心内容
自注意力机制是一种...

### 关键引用
- Vaswani et al. (2017): Attention is All You Need
- Devlin et al. (2018): BERT

---

## M002: BERT 预训练（方法）

**类型**: 研究方法
**来源文献**: 2 篇
**使用位置**: 第2章第3节

### 核心内容
BERT 使用两种预训练任务...

### 关键引用
- Devlin et al. (2018): BERT
```

---

### 关系图格式（Mermaid）

```mermaid
graph TD
    M001[自注意力机制]
    M002[BERT预训练]
    M003[Transformer架构]

    M001 --> M002
    M001 --> M003
    M002 --> M003
```

---

## 使用技巧

### ✅ 最佳实践

1. **模块粒度适中**
   - 太小：管理成本高
   - 太大：复用困难
   - 建议：一个模块 = 一个段落的核心内容

2. **及时更新**
   - 读到新文献时，及时提取模块
   - 发现模块过时，及时更新

3. **标签管理**
   - 用标签组织模块
   - 便于搜索和复用

4. **版本控制**
   - 用 git 管理模块目录
   - 记录模块演变历史

### ❌ 避免的误区

1. **不要过度模块化**
   - 不是所有内容都需要模块化
   - 只模块化可复用的内容

2. **不要忽略引用**
   - 模块必须标注来源
   - 便于后续验证

3. **不要模块化过渡内容**
   - 连接词、过渡句不适合模块化
   - 模块应该是"实质性内容"

---

## 示例对话

### 示例 1：提取知识模块

**用户**：帮我把这几篇论文里的核心概念提取成模块。

**AI**：好的，我来提取知识模块。

[分析文献...]

**AI**：已提取 5 个知识模块：

**M001: Self-Attention 机制**
- 类型：概念定义
- 来源：3 篇文献
- 内容：自注意力是一种...

**M002: Transformer 架构**
- 类型：概念定义
- 来源：2 篇文献
- 内容：Transformer 使用...

需要我查看模块关系吗？

---

### 示例 2：合并模块

**用户**：M001 和 M003 内容有重复，帮我合并一下。

**AI**：好的，我来合并 M001 和 M003。

[读取模块...]

**AI**：合并完成！

新模块 M001 包含：
- M001 的核心内容
- M003 的补充内容
- 合并后的引用列表

需要我查看合并结果吗？

---

## 相关技能

- **paper-analyzer**：论文拆解（提供模块来源）
- **literature-review**：文献搜索（补充模块内容）
- **literature-synthesis**：综述合成（使用模块）
- **citation-verify**：引用验证（验证模块引用）

---

## 版本历史

- **v1.0.0** (2026-05-12)：初始版本，支持提取、映射、管理、导出
