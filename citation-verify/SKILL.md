---
name: citation-verify
version: 1.0.0
description: 学术引用验证技能 - 检查引用格式、完整性、准确性，生成验证报告。支持 APA/MLA/GB/T 7714 等格式，可对照原文验证引用内容是否正确。
---

# Citation Verify - 学术引用验证

帮助初步检查学术文献综述中的引用格式、字段完整性和 DOI 可访问性。
结果是启发式提示，不能替代对照原文和目标期刊规范的人工复核。

## 核心能力

### 📋 格式检查 (Format Check)
- 自动规则目前以 APA 的基础结构为主
- 可接受 MLA、GB/T 7714 和 Chicago 参数，但仅执行通用字段检查

### ✅ 完整性检查 (Completeness Check)
- 启发式检查作者、年份和标题/来源信息
- 输出疑似不完整条目，供人工复核

### 🔍 准确性验证 (Accuracy Verification)
- DOI 链接可访问性检查
- 生成对照原文的人工核验步骤

### 📊 验证报告 (Verification Report)
- 问题列表和启发式评分
- DOI 检查结果

## 使用场景

**触发条件**：
- 用户说"帮我检查引用格式"
- 用户说"验证这些引用是否正确"
- 用户说"引用有没有问题"
- 用户说"检查参考文献格式"

**不适用于**：
- 搜索文献（用 literature-review）
- 添加文献到 Zotero（用 zotero）
- 生成引用（用 literature-review 的引用生成功能）

## 命令说明

### 1. 格式检查

```bash
citation-verify +format --file <文件路径> --style <格式>
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--style`：引用格式（必需）
  - `apa`：APA 第7版（默认）
  - `mla`：MLA 第9版
  - `gbt`：GB/T 7714-2015
  - `chicago`：Chicago 格式

**输出**：
- 格式问题列表
- 每条引用的检查状态

**示例**：
```bash
citation-verify +format --file ~/论文/references.md --style apa
```

---

### 2. 完整性检查

```bash
citation-verify +completeness --file <文件路径>
```

**参数**：
- `--file`：文献综述文件路径（必需）

**输出**：
- 缺失字段的引用列表
- 已检查条目数量

**示例**：
```bash
citation-verify +completeness --file ~/论文/chapter2.md
```

---

### 3. 对照原文验证

```bash
citation-verify +verify --file <文件路径> --source <原文路径>
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--source`：原文文件路径（PDF/Markdown/文本）（必需）
- `--citation`：指定要验证的引用（可选，格式如 "Smith, 2020"）

**输出**：
- 原文核验步骤和待核验对象
- 该命令不会自动解析 PDF 或判定语义一致性

**示例**：
```bash
# 验证所有引用
citation-verify +verify --file ~/论文/chapter2.md --source ~/references/papers/

# 验证特定引用
citation-verify +verify --file ~/论文/chapter2.md --source ~/references/Smith2020.pdf --citation "Smith, 2020"
```

---

### 4. DOI 验证

```bash
citation-verify +doi --file <文件路径>
```

**参数**：
- `--file`：文献综述文件路径（必需）

**输出**：
- DOI 有效性检查
- DOI HTTP 状态和缺失提示

**示例**：
```bash
citation-verify +doi --file ~/论文/references.md
```

---

### 5. 一键全检

```bash
citation-verify +check-all --file <文件路径> [--style <格式>]
```

**参数**：
- `--file`：文献综述文件路径（必需）
- `--style`：引用格式（可选，默认 apa）

**输出**：
- 综合验证报告
- 启发式评分和各检查项明细

**示例**：
```bash
citation-verify +check-all --file ~/论文/chapter2.md --style apa
```

---

## 工作流

### 工作流 1：完整验证流程

```bash
# Step 1: 格式检查
citation-verify +format --file chapter2.md --style apa

# Step 2: 完整性检查
citation-verify +completeness --file chapter2.md

# Step 3: DOI 验证
citation-verify +doi --file chapter2.md

# Step 4: 对照原文验证（需要原文）
citation-verify +verify --file chapter2.md --source /path/to/papers/
```

---

### 工作流 2：快速验证

```bash
# 一键全检
citation-verify +check-all --file chapter2.md
```

---

## 输出格式

### 验证报告格式

```markdown
# 引用验证报告

## 📊 总体评分：85/100

### ✅ 通过项
- 格式符合 APA 规范
- 所有文内引用都有对应参考文献
- DOI 有效率：95%

### 🔴 严重问题（需立即修复）

1. **引用 3 (Wang et al., 2019)**
   - 问题：作者姓名拼写错误
   - 原文：Wang, L. → 你的引用：Wng, L.
   - 建议：修正作者拼写

### 🟡 警告问题（建议修复）

1. **引用 7 (Li, 2021)**
   - 问题：缺少卷号信息
   - 建议：补充卷号

2. **引用 12**
   - 问题：DOI 链接无效
   - 建议：检查 DOI 或移除

### 🔵 信息提示

1. 有 3 个引用可以从原文获取更多信息
2. 建议统一使用 DOI 链接
```

---

## 使用技巧

### ✅ 最佳实践

1. **逐节验证**
   - 不要一次验证整篇论文
   - 按章节逐步验证和修正

2. **保留原文**
   - 将参考文献的原文保存到本地
   - 便于对照验证

3. **使用 Perplexity/Google Scholar**
   - 用于查找原文和 DOI
   - 用于验证引用元数据

4. **建立引用模板**
   - 根据目标格式建立模板
   - 减少格式错误

### ❌ 常见错误

1. **作者姓名格式错误**
   - APA: 姓, 名字首字母.
   - 错误示例：Smith John → 正确：Smith, J.

2. **标题大小写错误**
   - APA: 只有第一个单词和专有名词首字母大写
   - MLA: 所有主要单词首字母大写

3. **期刊名缩写错误**
   - 应使用标准的 ISO 4 缩写
   - 或使用全称

4. **DOI 格式错误**
   - 正确：https://doi.org/10.xxx/xxx
   - 旧格式：doi:10.xxx/xxx（仍可用但不推荐）

---

## 格式规范速查

### APA 第7版（书籍）

```
作者, A. A. (年份). 书名（版本号）. 出版社.
```

### APA 第7版（期刊文章）

```
作者, A. A. (年份). 文章标题. 期刊名, 卷号(期号), 页码范围. https://doi.org/xxx
```

### APA 第7版（会议论文）

```
作者, A. A. (年份, 月). 论文标题. 论文集名称, 页码. 出版社.
```

### GB/T 7714-2015（期刊）

```
作者. 文章标题[J]. 期刊名, 年份, 卷号(期号): 起始页码-结束页码.
```

---

## 相关技能

- **literature-review**：文献搜索（获取完整引用信息）
- **zotero**：文献库管理（导出标准格式引用）
- **literature-synthesis**：综述合成（使用验证后的引用）

---

## 版本历史

- **v1.0.0** (2026-05-13)：初始版本，支持格式、完整性、准确性验证
