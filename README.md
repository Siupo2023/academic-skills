# Academic Skills Collection

这是一个学术论文相关的 OpenClaw Skills 集合，包含以下 7 个技能：

## Skills 列表

### 1. academic-pre-review-committee
学术预审委员会 - 由五位资深审稿人组成的审稿系统，支持全面审稿和指定维度审稿。

**触发关键词**：审稿、预审、论文审查、理论贡献、方法论、文献对话、逻辑链条、主编预筛、desk reject

**功能**：
- 理论贡献审查
- 方法论审查
- 文献对话审查
- 逻辑链条审查
- 主编预筛

---

### 2. aymmo-academic-polish
学术写作润色与批判性框架搭建，支持中英文双语。

**功能**：
- 中文润色：去除AI痕迹、逻辑缺陷审查、戴锦华式批判/汪民安式理论阐述
- 英文润色：地道学术英语表达、hedging策略、IMRAD结构优化、期刊风格适配
- 逻辑审查：逻辑踏空、结论过重、稻草人谬误识别
- 追问与反方观点回应框架

**适用领域**：人文社科领域

---

### 3. literature-review
文献综述辅助工具，通过 Semantic Scholar、OpenAlex、Crossref 和 PubMed API 搜索学术资源。

**功能**：
- 按主题搜索论文
- 获取特定 DOI 的论文详情
- 起草文献综述章节
- 生成正确引用格式

---

### 4. literature-synthesis
文献综述综合分析工具。

**功能**：
- 多篇文献综合分析
- 主题聚类
- 研究趋势识别
- 研究缺口发现

---

### 5. paper-analyzer
学术论文结构化阅读、拆解与分析工具。

**12个阅读要素**：
1. 研究背景
2. 研究问题
3. 研究结论
4. 文献综合
5. 文献批评
6. 研究方法
7. 理论视角与理论框架
8. 一致性发现
9. 不一致性发现
10. 研究贡献
11. 研究不足
12. 未来研究展望

**输出**：结构化 Excel 文件

---

### 6. paperdown
学术论文自然重写工具，保留原始含义、术语、数据和引用。

**功能**：
- 深度润色
- 重组结构
- 自然学术重写
- 提高可读性和逻辑性

---

### 7. songge-academic-search
学术论文检索小助手（松哥版）。

**功能**：
- 多源检索（OpenAlex/Semantic Scholar/Crossref/arXiv/PubMed）
- 自动补全论文元数据
- 输出 BibTeX/RIS/JSON/Markdown 引用格式

---

## 安装方法

每个 skill 都可以独立安装：

```bash
# 安装单个 skill
npx skills install <skill-name>

# 例如：
npx skills install academic-pre-review-committee
npx skills install literature-review
```

或者从 GitHub 克隆后手动安装：

```bash
git clone https://github.com/yourusername/academic-skills.git
cd academic-skills
cp -r <skill-name> ~/.openclaw/workspace/skills/
```

## 使用方法

每个 skill 都有自己的触发词和文档（SKILL.md），查看对应目录下的 SKILL.md 文件了解详细使用方法。

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

## 作者

- academic-pre-review-committee
- aymmo-academic-polish
- literature-review
- literature-synthesis
- paper-analyzer
- paperdown
- songge-academic-search

---

**注意**：这些 skills 是为 OpenClaw 智能体系统设计的，需要在 OpenClaw 环境中使用。
