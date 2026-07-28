---
name: academic-workflow
version: 1.0.0
description: 学术写作工作流元技能 - 整合文献搜索、论文分析、知识模块、引用验证、文献合成等子技能，提供从零开始撰写综述和优化现有综述的完整工作流。
---

# Academic Workflow - 学术写作工作流

整合所有学术子技能，提供端到端的学术写作工作流支持。

当前编排器负责搜索、基础检查、知识模块提取和过程报告；论文筛选、
全文分析与综述成稿仍需人工确认或调用对应子技能完成。

## 核心能力

### 🚀 从零开始撰写综述
从关键词校准到引用检查的分步工作流编排；需要人工筛选文献并审核关键输出

### 🔧 优化现有综述
诊断问题、识别缺口、补充文献、验证引用

### 📚 知识模块复用
从多篇文献中提取可复用的知识模块

### ✅ 引用质量保证
验证引用格式、完整性和 DOI 有效性

## 使用场景

**触发条件**：
- 用户说"从零开始写综述"
- 用户说"帮我优化这篇综述"
- 用户说"写一篇关于XXX的综述"
- 用户说"检查我的综述有没有问题"

**不适用于**：
- 单独搜索文献（用 literature-review）
- 单独分析一篇论文（用 paper-analyzer）
- 单独验证引用（用 citation-verify）

## 工作流命令

### 1. 从零开始撰写综述

```bash
academic-workflow +from-scratch --topic "<研究主题>" --output <输出路径> [--style <引用格式>]
```

**参数**：
- `--topic`: 研究主题或关键词（必需）
- `--output`: 输出文件路径（必需）
- `--style`: 引用格式（可选，默认 apa）
- `--max-papers`: 最大分析论文数（可选，默认10）

**执行步骤**：
1. **关键词校准** - 使用 literature-review keyword-calibrate 验证关键词
2. **文献搜索** - 使用 literature-review search 多源搜索
3. **添加到 Zotero** - 使用 zotero add-doi 保存文献
4. **论文分析** - 使用 paper-analyzer 分析每篇论文
5. **提取知识模块** - 使用 knowledge-modules extract 提取模块
6. **模块映射** - 使用 knowledge-modules map 生成知识图谱
7. **生成综述** - 使用 literature-synthesis rewrite 生成综述
8. **验证引用** - 使用 citation-verify check-all 验证引用

**示例**：
```bash
academic-workflow +from-scratch --topic "AI privacy" --output ~/论文/review.md --style apa
```

---

### 2. 优化现有综述

```bash
academic-workflow +optimize --file <综述文件路径> [--style <引用格式>]
```

**参数**：
- `--file`: 现有综述文件路径（必需）
- `--style`: 引用格式（可选，默认 apa）
- `--focus`: 重点关注领域（可选）

**执行步骤**：
1. **诊断综述** - 使用 literature-synthesis diagnose 识别问题
2. **识别缺口** - 使用 literature-synthesis find-gaps 找到缺口
3. **补充文献** - 使用 literature-review search 搜索缺口相关文献
4. **验证引用** - 使用 citation-verify check-all 验证现有引用
5. **重构综述** - 使用 literature-synthesis rewrite 优化综述结构

**示例**：
```bash
academic-workflow +optimize --file ~/论文/chapter2.md --style apa
```

---

### 3. 快速文献分析包

```bash
academic-workflow +analyze-papers --files <论文文件列表> --output <输出目录>
```

**参数**：
- `--files`: 论文文件路径列表（逗号分隔，必需）
- `--output`: 输出目录（必需）
- `--compare`: 是否生成对比表（可选，默认 true）

**执行步骤**：
1. **批量分析** - 使用 paper-analyzer 分析每篇论文
2. **跨文档对比** - 使用 paper-analyzer compare 生成对比表
3. **提取知识模块** - 使用 knowledge-modules extract 提取模块
4. **生成模块映射** - 使用 knowledge-modules map 生成知识图谱

**示例**：
```bash
academic-workflow +analyze-papers --files paper1.pdf,paper2.pdf,paper3.pdf --output ~/论文/分析结果/
```

---

### 4. 引用质量检查包

```bash
academic-workflow +check-citations --file <综述文件路径> [--style <引用格式>]
```

**参数**：
- `--file`: 综述文件路径（必需）
- `--style`: 引用格式（可选，默认 apa）
- `--fix`: 是否自动修复可修复的问题（可选）

**执行步骤**：
1. **格式检查** - citation-verify format
2. **完整性检查** - citation-verify completeness
3. **DOI 验证** - citation-verify doi
4. **生成报告** - 综合评分和修复建议

**示例**：
```bash
academic-workflow +check-citations --file ~/论文/chapter2.md --style apa
```

---

### 5. 知识模块提取包

```bash
academic-workflow +extract-modules --files <论文文件列表> --output <输出目录> [--mode <模式>]
```

**参数**：
- `--files`: 论文文件路径列表（必需）
- `--output`: 输出目录（必需）
- `--mode`: 提取模式（all/concept/method/viewpoint/data，默认 all）

**执行步骤**：
1. **论文分析** - paper-analyzer
2. **模块提取** - knowledge-modules extract
3. **模块映射** - knowledge-modules map
4. **导出模块** - knowledge-modules export

**示例**：
```bash
academic-workflow +extract-modules --files paper1.pdf,paper2.pdf --output ~/论文/知识模块/ --mode all
```

---

## 完整工作流图

```
┌─────────────────────────────────────────────────────────────────┐
│                    学术写作工作流                                │
└─────────────────────────────────────────────────────────────────┘
                              │
         ┌────────────────────┴────────────────────┐
         │                                         │
    ┌────▼─────┐                           ┌──────▼──────┐
    │从零开始  │                           │ 优化现有    │
    │撰写综述  │                           │   综述      │
    └────┬─────┘                           └──────┬──────┘
         │                                        │
         │ 1. 关键词校准           1. 诊断综述问题  │
         │ 2. 文献搜索             2. 识别缺口     │
         │ 3. 添加到Zotero         3. 补充文献     │
         │ 4. 论文分析             4. 验证引用     │
         │ 5. 提取知识模块         5. 重构综述     │
         │ 6. 生成综述                              │
         │ 7. 验证引用                              │
         │                                        │
         └────────────────────┬───────────────────┘
                              │
                    ┌─────────▼─────────┐
                    │   输出结果        │
                    │ - 完整综述        │
                    │ - 引用验证报告    │
                    │ - 知识模块映射    │
                    │ - Excel分析表     │
                    └───────────────────┘
```

---

## 子技能调用关系

| 子技能 | 触发命令 | 用途 |
|--------|---------|------|
| **literature-review** | `+search`, `+keyword-calibrate` | 文献搜索、关键词校准 |
| **paper-analyzer** | `+analyze`, `+compare` | 单篇/多篇论文分析 |
| **zotero** | `+add-doi`, `+search` | 文献库管理 |
| **knowledge-modules** | `+extract`, `+map`, `+export` | 知识模块管理 |
| **literature-synthesis** | `+diagnose`, `+rewrite`, `+find-gaps` | 综述合成 |
| **citation-verify** | `+format`, `+completeness`, `+doi`, `+check-all` | 引用验证 |

---

## 使用技巧

### ✅ 最佳实践

1. **逐步执行**
   - 不要一次性执行整个工作流
   - 每步检查输出质量后再继续

2. **保存中间结果**
   - 每步的输出都保存到独立文件
   - 便于回溯和调整

3. **人工审核关键节点**
   - 关键词校准结果需人工确认
   - 文献筛选需人工判断相关性
   - 综述生成需人工润色

### ❌ 常见错误

1. **跳过文献筛选**
   - 自动搜索的结果需要人工筛选
   - 不是所有相关文献都需要纳入

2. **忽视引用验证**
   - 生成的综述必须验证引用
   - 引用错误会严重影响学术质量

3. **过度依赖自动生成**
   - 自动生成是辅助工具
   - 最终质量取决于人工审核和修改

---

## 相关技能

- **literature-review**：文献搜索
- **paper-analyzer**：论文分析
- **zotero**：文献库管理
- **knowledge-modules**：知识模块管理
- **literature-synthesis**：综述合成
- **citation-verify**：引用验证

---

## 版本历史

- **v1.0.0** (2026-05-13)：初始版本，整合6个子技能的工作流
