# Literature Synthesis - 快速开始指南

## 安装

本技能已安装在你的工作空间中，无需额外安装。

## 快速开始

### 1. 诊断文献综述逻辑

```bash
python3 scripts/lit_synthesis.py diagnose --file ~/论文/chapter2.md
```

这会输出一个 JSON 格式的诊断任务，发送给 LLM 处理。

### 2. 重构综述结构

```bash
python3 scripts/lit_synthesis.py restructure --file ~/论文/chapter2.md --mode thematic
```

按主题重构，输出结构大纲。

### 3. 改写综述内容

```bash
python3 scripts/lit_synthesis.py rewrite --file ~/论文/chapter2.md --focus both
```

同时优化逻辑和表达。

### 4. 识别文献缺口

```bash
python3 scripts/lit_synthesis.py find-gaps --file ~/论文/chapter2.md
```

找出缺少文献支撑的地方。

## 使用方式

### 方式 1：直接命令（推荐）

直接告诉我你需要什么，例如：

- "帮我诊断一下我的论文综述逻辑"
- "帮我按主题重构第2章"
- "帮我改写这段综述，优化逻辑"
- "看看我的综述还缺什么文献"

我会自动调用相应的命令。

### 方式 2：手动运行脚本

你也可以手动运行脚本，然后输出 JSON 结果给 LLM 处理。

## 工作流示例

### 完整重构流程

```
1. 诊断现有内容
   → literature-synthesis +diagnose --file my-review.md

2. 重构结构
   → literature-synthesis +restructure --file my-review.md --mode thematic

3. 改写内容
   → literature-synthesis +rewrite --file my-review.md --focus both

4. 识别缺失点
   → literature-synthesis +find-gaps --file my-review.md
```

### 局部优化流程

```
1. 诊断特定章节
   → literature-synthesis +diagnose --file my-review.md --section 2

2. 改写特定章节
   → literature-synthesis +rewrite --file my-review.md --section 2 --focus expression
```

## 注意事项

⚠️ **重要**：
- 本技能依赖 LLM 的理解能力，结果可能不完美
- 所有改写内容必须人工审核
- 保留原始文件，用 git 管理版本
- 引用准确性需要人工验证

## 相关文档

- [SKILL.md](SKILL.md) - 完整技能文档
- [示例对话](SKILL.md#示例对话) - 使用示例

## 反馈

如果有问题或建议，请告诉我！
