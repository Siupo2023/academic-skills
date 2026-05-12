---
name: literature-synthesis
version: 0.1.0
description: 文献综述合成与重构技能 - 诊断、重构、改写和优化学术文献综述内容。适用于正在修改论文阶段的研究者，帮助理清逻辑、重组结构、补充缺失论证。
---

# Literature Synthesis - 文献综述合成与重构

帮助诊断、重构和改写学术文献综述内容，特别适用于论文修改阶段。

## 核心能力

### 🔍 逻辑诊断 (Diagnose)
- 识别逻辑断层、重复内容、缺少论证的论点
- 分析段落间的连贯性和过渡
- 输出诊断报告 + 修改建议

### 📝 结构重构 (Restructure)
- 按主题（thematic）、方法（methodological）、时间（chronological）维度重组内容
- 生成"逻辑关系图"（可视化论点间的连接）
- 输出重构后的结构大纲

### ✍️ 内容改写 (Rewrite)
- 基于重构大纲，重新撰写段落
- 保留核心论点，优化表达
- 生成带 `[引用]` 标记的初稿

### 🔗 缺失点识别 (Find Gaps)
- 找出需要补充文献支撑的地方
- 生成"文献缺口清单"
- 输出需要搜索的关键词

## 使用场景

**触发条件**：
- 用户说"帮我看看这段综述的逻辑"
- 用户说"这段综述太乱了，帮我整理一下"
- 用户说"帮我改写这段综述"
- 用户说"这段综述还缺什么文献"
- 用户说"我的综述逻辑不清楚"
- 用户说"帮我优化论文的文献综述部分"

**不适用于**：
- 从零开始写综述（用 literature-review）
- 搜索文献（用 literature-review）
- 拆解单篇论文（用 paper-analyzer）

## 命令说明

### 1. 逻辑诊断

```bash
literature-synthesis +diagnose --file <文件路径> [--section <章节号>]
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--section`：指定章节（可选，如 `2` 表示第2章）

**输出**：
- 逻辑断层列表
- 重复内容提示
- 缺少论证的论点
- 修改建议

**示例**：
```bash
literature-synthesis +diagnose --file ~/论文/chapter2.md
```

---

### 2. 结构重构

```bash
literature-synthesis +restructure --file <文件路径> --mode <模式>
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--mode`：重构模式（必需）
  - `thematic`：按主题重构（推荐）
  - `methodological`：按方法重构
  - `chronological`：按时间重构

**输出**：
- 重构后的结构大纲
- 逻辑关系图（可选）
- 段落迁移建议

**示例**：
```bash
literature-synthesis +restructure --file ~/论文/chapter2.md --mode thematic
```

---

### 3. 内容改写

```bash
literature-synthesis +rewrite --file <文件路径> [--section <章节号>] [--focus <重点>]
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--section`：指定章节（可选）
- `--focus`：改写重点（可选）
  - `logic`：优化逻辑（默认）
  - `expression`：优化表达
  - `both`：同时优化逻辑和表达

**输出**：
- 改写后的内容
- 变更说明
- 引用标记位置

**示例**：
```bash
literature-synthesis +rewrite --file ~/论文/chapter2.md --section 2 --focus logic
```

---

### 4. 缺失点识别

```bash
literature-synthesis +find-gaps --file <文件路径> [--topic <主题>]
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--topic`：指定主题（可选）

**输出**：
- 文献缺口清单
- 需要搜索的关键词
- 推荐补充的文献类型

**示例**：
```bash
literature-synthesis +find-gaps --file ~/论文/chapter2.md --topic "attention mechanism"
```

---

## 工作流

### 工作流 1：完整重构流程

适用于综述逻辑混乱、需要整体重构的情况。

```bash
# Step 1: 诊断现有内容
literature-synthesis +diagnose --file my-review.md

# Step 2: 重构结构
literature-synthesis +restructure --file my-review.md --mode thematic

# Step 3: 改写内容
literature-synthesis +rewrite --file my-review.md --focus both

# Step 4: 识别缺失点
literature-synthesis +find-gaps --file my-review.md
```

---

### 工作流 2：局部优化流程

适用于综述整体结构尚可，需要局部优化。

```bash
# 诊断特定章节
literature-synthesis +diagnose --file my-review.md --section 2

# 改写特定章节
literature-synthesis +rewrite --file my-review.md --section 2 --focus expression
```

---

### 工作流 3：文献补充流程

适用于综述内容完整，但缺少支撑文献。

```bash
# 识别缺口
literature-synthesis +find-gaps --file my-review.md

# 用 literature-review 搜索文献
literature-review +keyword-calibrate --keywords "AI,attention mechanism"
literature-review +fill-gaps --gaps "neural networks" --sources arxiv

# 手动筛选并添加到综述
# 再次运行 gap 检查，确认是否已补充完整
```

---

## 输出格式

### 诊断报告格式

```markdown
## 逻辑诊断报告

### 🔴 逻辑断层
1. **位置**：第2章第3段
   - **问题**：从"注意力机制"直接跳到"Transformer"，缺少中间连接
   - **建议**：补充"注意力机制如何演变为Transformer"的过渡

### 🟡 重复内容
1. **位置**：第2章第1段 和 第2章第5段
   - **内容**：都提到了"BERT预训练方法"
   - **建议**：合并到第1段，删除第5段的重复部分

### 🟢 缺少论证
1. **位置**：第2章第4段
   - **论点**："自注意力机制优于传统注意力"
   - **问题**：缺少对比实验或文献支撑
   - **建议**：补充相关文献（如 Vaswani et al., 2017）
```

---

### 结构重构格式

```markdown
## 重构后的结构大纲

### 1. 引言
- 研究背景
- 研究问题

### 2. 注意力机制（按主题重构）
#### 2.1 传统注意力机制
- [原第2章第1段]
- [原第2章第2段]

#### 2.2 自注意力机制
- [原第2章第3段]
- [原第2章第4段]

#### 2.3 Transformer架构
- [原第2章第5段]

### 逻辑关系图
```
传统注意力 → 自注意力 → Transformer → 应用
```
```

---

## 使用技巧

### ✅ 最佳实践

1. **先诊断，再行动**
   - 运行 `+diagnose` 了解问题
   - 根据诊断结果决定使用哪个命令

2. **保留原始版本**
   - 改写前备份原文件
   - 或者用 `git` 管理版本

3. **人工审核**
   - AI 改写后，人工检查是否保留原意
   - 特别注意引用的准确性

4. **迭代优化**
   - 一次运行可能不完美
   - 多次迭代，逐步优化

### ❌ 避免的误区

1. **不要盲目信任 AI**
   - AI 可能误解你的意图
   - 必须人工审核所有输出

2. **不要一次性改写太多**
   - 建议按章节逐步改写
   - 避免一次性改写整个文档

3. **不要忽略引用**
   - 改写时注意保留引用标记
   - 验证引用的准确性

---

## 示例对话

### 示例 1：诊断综述逻辑

**用户**：帮我看看我的论文综述逻辑怎么样？

**AI**：好的，我先读取你的综述内容，然后进行逻辑诊断。

[读取文件...]

**AI**：诊断完成！发现以下问题：

**🔴 逻辑断层**：
- 第2章第3段：从"传统注意力"直接跳到"Transformer"，缺少"自注意力"的过渡

**🟡 重复内容**：
- 第2章第1段和第5段都提到了"BERT预训练方法"

**🟢 缺少论证**：
- 第2章第4段："自注意力机制优于传统注意力"缺少对比实验支撑

**建议**：
1. 补充"自注意力机制"的介绍
2. 删除第5段的重复内容
3. 补充 Vaswani et al. (2017) 的对比实验

需要我帮你改写吗？

---

### 示例 2：重构综述结构

**用户**：帮我按主题重构一下第2章的内容。

**AI**：好的，我先读取第2章的内容，然后按主题重构。

[读取文件...]

**AI**：重构完成！新的结构如下：

```
### 2. 注意力机制的发展

#### 2.1 传统注意力机制
- Seq2Seq 模型中的注意力
- 编码器-解码器注意力

#### 2.2 自注意力机制
- Self-Attention 的概念
- 与传统注意力的区别

#### 2.3 Transformer 架构
- 多头注意力
- 位置编码
- 应用案例
```

需要我按照这个结构改写内容吗？

---

## 技术实现

本技能基于 LLM 的文本理解能力，通过以下步骤实现：

1. **文本分析**：识别段落、论点、引用
2. **逻辑推理**：分析段落间的逻辑关系
3. **结构优化**：按指定维度重组内容
4. **内容生成**：基于重构大纲生成新内容
5. **引用追踪**：保留并标记所有引用

---

## 相关技能

- **literature-review**：文献搜索（补充缺失文献）
- **paper-analyzer**：论文拆解（提取知识模块）
- **knowledge-modules**：知识模块管理（复用内容）
- **citation-verify**：引用验证（验证准确性）

---

## 版本历史

- **v0.1.0** (2026-05-12)：初始版本，支持诊断、重构、改写、缺口识别
