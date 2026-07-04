# 《量化交易入门指南 v2》

> 一本为**零基础读者**写的量化交易入门书。从"什么是量化"到"自建系统"，覆盖量化交易的全部核心环节。

[![状态](https://img.shields.io/badge/状态-完稿-brightgreen)](#)
[![中文字数](https://img.shields.io/badge/中文字数-9.69万-blue)](#)
[![文件数](https://img.shields.io/badge/文件-41-green)](#)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-orange)](#)
[![许可](https://img.shields.io/badge/许可-CC%20BY--NC--SA%204.0-lightgrey)](#)

> 📊 **最新数据由 GitHub Actions 每周自动生成**，详见 [stats.md](stats.md)。

---

## 📖 这本书是什么

**《量化交易入门指南 v2》** 是写给"完全零基础、想系统学量化"的读者的实战手册。

不是：
- ❌ "年化 100% 稳赚秘籍"——本书不讲骗局，也不卖梦想
- ❌ 学术论文合集——公式都配了代码、能跑、能改
- ❌ 代码大全——每个代码片段都解释了"为什么这么写"

是：
- ✅ **从"感觉"到"规则"的完整路径**：思维 → 工具 → 策略 → 回测 → 风控 → 实盘
- ✅ **30 章正文 + 9 篇附录**，30 万行级内容
- ✅ **每一章都有故事 + 概念 + 代码 + 实战 + 小结**
- ✅ **附录 F、G 设计成可独立打印的 PDF 速查卡**

---

## 📂 项目结构

```
量化交易入门指南 v2/
├── README.md                       ← 你正在看
├── 序与前言.md                      ← 开篇导言（建议先读）
├── 目录v2.md                       ← 全书目录
├── stats.md / stats.json           ← 自动生成的统计报表
│
├── 第01章-什么是量化交易.md         ⬇
├── …
├── 第30章-未来的发展方向.md         ← 30 章正文
│
├── 附录A-Python常用语法速查.md      ← 翻得最多的速查手册
├── …
├── 附录I-推荐书目与论文阅读清单.md   ← 9 篇速查 / 参考
│
├── assets/
│   └── style.css                   ← HTML 输出样式
│
├── scripts/
│   ├── assemble.py                 ← 拼接所有章节成 Markdown
│   └── stats.py                    ← 统计字数 / 生成 stats.*
│
└── .github/
    ├── workflows/
    │   ├── build.yml               ← 拼 Markdown → HTML / EPUB / PDF
    │   ├── pages.yml               ← 部署到 GitHub Pages
    │   ├── lint.yml                ← markdownlint + flake8 + 链接检查
    │   └── stats.yml               ← 自动更新 stats.md / stats.json
    ├── ISSUE_TEMPLATE/             ← Issue 模板
    ├── dependabot.yml
    └── PULL_REQUEST_TEMPLATE.md
```

---

## 🎯 读者分群

### ✅ 适合你读的情况

| 读者画像 | 适合度 | 推荐读法 |
|---------|--------|----------|
| 完全零代码基础的散户 | ★★★★★ | 顺序读，从第 1 章开始 |
| 写过 Python 但没做金融的程序员 | ★★★★ | 顺序读，可跳过第 4 章基础 |
| 散户老股民（5 年 +） | ★★★★ | 顺序读，重点看第 11-19 章 |
| 想做副业的程序员 | ★★★★ | 顺序读，第 21-23 章重点 |
| 在校大学生（金融 / 计算机） | ★★★★ | 顺序读，附录 I 论文清单做研究路线 |
| AI / ML 工程师想落地金融 | ★★★ | 跳读，重点看第 11-16、24 章 |

### ❌ 不适合的情况

| 不适合 | 原因 |
|--------|------|
| 已经写过 3 年以上量化的从业者 | 内容太基础，建议直接读 López de Prado 的书 |
| 想"立刻赚钱"的人 | 本书不会教，也不会承诺 |
| 想跳到高频 / 机构量化的 | 本书仅做入门铺垫 |

---

## 🗺️ 学习路线图

### 30 天入门（零基础 → 跑通第一个回测）

```
第 1-7 天   装环境，跑通第一个程序        第 1-7 章
第 8-14 天  拉数据，画 K 线              第 8-9 章
第 15-21 天 跑双均线策略                 第 11 章
第 22-28 天 加止损 + 仓位管理            第 13、17 章
第 29-30 天 完整回测 + 写报告            第 14-16 章
```

### 90 天进阶（入门 → 搭建实盘系统）

```
第 1-30 天  上述 30 天入门路线
第 31-60 天 多因子 / 配对 / 突破 / 组合  第 10、12、19 章
第 61-90 天 模拟盘 + 监控                第 21-23 章
```

### 12 个月职业（进阶 → 可上小资金实盘）

```
前 6 个月   上述 90 天路线
第 7-9 个月 风控 + 心智                  第 17、20 章
第 10-12 月  AI 辅助 + 自建系统           第 24-28 章
                                              第一次小资金实盘
```

> 详细路线图见 [序与前言.md](序与前言.md)

---

## 📚 阅读建议

### 推荐顺序

**零基础**：序与前言 → 第 1 章 → ... → 第 30 章 → 附录（按需翻）

**写过代码**：可跳过第 4、5 章基础部分，直接从第 6 章开始。

**当手册用**：附录 A-I 已设计成"翻得最多"的速查卡，可独立打印。

### 每章结构

每章的固定结构：

```
0  开场 ← 为什么要学
1.1-1.x  内容 ← 逐个概念 + 代码
x.x 实战 ← 边看边跑
本章小结 ← 30 秒回顾
思考与练习 ← 自己动手
进一步阅读 ← 想深入看什么
本章要点速查 ← 截图保存
下一章预告 ← 衔接
```

**推荐节奏**：

1. 先读"开场"，知道这一章要解决什么问题
2. **边读边敲代码，不要"读"完再敲**
3. 实战环节一定要真跑一遍
4. 本章小结自己说一遍
5. 练习至少挑 1 题做

---

## 🛠️ 配套资源

### 必备环境

| 工具 | 版本 | 用途 |
|------|------|------|
| **Python** | 3.10+ | 主语言 |
| **Anaconda** | 最新 | 包管理 + 虚拟环境 |
| **VS Code** | 最新 | 编辑器（推荐） |
| **Jupyter Notebook** | 最新 | 探索性开发 |

### 必备 Python 包

```bash
pip install pandas numpy matplotlib akshare tushare
pip install ta-lib backtrader scipy scikit-learn statsmodels
pip install loguru streamlit
```

### 数据源

| 数据 | 推荐源 | 难度 |
|------|--------|------|
| A 股日 K | AKShare / Tushare | ★ |
| A 股分钟 K | Tushare Pro（积分） | ★★★ |
| 指数 | AKShare | ★ |
| 财务 | AKShare / 巨潮 | ★★ |
| 期货 | AKShare | ★★ |
| 美股 | yfinance | ★ |

---

## 🏗️ 本地构建

### 前置要求

- Python 3.10+
- （可选）Pandoc 3.x + TeX Live（PDF 构建用）

### 跑统计

```bash
python scripts/stats.py     # 输出 stats.json + stats.md
```

### 拼成单文件

```bash
python scripts/assemble.py  # 输出 build/assembled.md
```

### 转 HTML / EPUB / PDF（需要 Pandoc）

```bash
# 安装 Pandoc + TeX Live
# Ubuntu: sudo apt install pandoc texlive-xetex texlive-lang-chinese
# macOS:  brew install pandoc basictex

# HTML
pandoc -s build/assembled.md -o build/book.html \
  --toc --toc-depth=3 \
  --css=assets/style.css \
  --metadata title="量化交易入门指南 v2"

# EPUB
pandoc -s build/assembled.md -o build/book.epub \
  --toc --toc-depth=3 \
  --metadata title="量化交易入门指南 v2" --metadata lang="zh-CN"

# PDF
pandoc -s build/assembled.md -o build/book.pdf \
  --pdf-engine=xelatex \
  -V mainfont="Noto Serif CJK SC" \
  -V geometry:margin=2.5cm \
  --metadata title="量化交易入门指南 v2"
```

或者用 GitHub Actions 的 **`build`** workflow，所有格式全自动生成并作为 artifact 下载。

---

## 📋 可打印速查卡

下面两份附录可以**打印成 A3 大小，贴墙上**：

| 文件 | 用途 |
|------|------|
| [附录 F：策略开发检查清单](附录F-策略开发检查清单.md) | 每次开发策略前对照 |
| [附录 G：风险控制检查清单](附录G-风险控制检查清单.md) | 每日 / 每周 / 每月对照 |

PDF 化建议：用 [Pandoc](https://pandoc.org/) 转 PDF，或复制到 Word 后调整版式。

---

## 🤖 GitHub Actions

本仓库配置了 4 个 workflow，做以下事情：

| Workflow | 触发 | 做什么 |
|----------|------|--------|
| **`build.yml`** | push / PR / tag | 拼 Markdown → 生成 HTML / EPUB / PDF，作为 artifact 发布 |
| **`pages.yml`** | push 到 main | 部署到 GitHub Pages，自动生成可读站点 |
| **`lint.yml`** | push / PR | markdownlint + flake8（Python）+ 链接检查 |
| **`stats.yml`** | push / PR / 月度 | 更新 `stats.json` / `stats.md`，PR 上贴报表 |

配置详见 [`.github/workflows/`](.github/workflows/)。

---

## 🐛 勘误表

### v2.0（待读者反馈）

| 章节 | 类型 | 描述 | 修正日期 |
|------|------|------|----------|
| — | — | （暂无，等读者反馈后填入） | — |

> **发现错误？** 请通过以下任一方式反馈：
> - 提交 GitHub Issue（用 `.github/ISSUE_TEMPLATE/` 里的模板）
> - 直接发 PR（参考 `.github/PULL_REQUEST_TEMPLATE.md`）

### 已知问题

| 章节 | 问题 | 计划 |
|------|------|------|
| 全文 | 所有代码基于 2024 年 12 月之前的 API 编写，部分库（如 AKShare）API 可能已更新 | 计划每年集中更新一次 |
| 第 22 章 | 券商 API 部分代码需根据具体券商调整 | 建议结合附录 H 工具栈选型 |
| 第 24 章 | LLM 调用代码示例基于 2024 年的模型，token 价格、API 规范可能变化 | 建议参考各厂商最新文档 |

---

## 🤝 贡献指南

本书欢迎读者反馈：

### 我能贡献什么？

1. **勘误**：发现错别字、代码 bug、表述不清 → 直接提 Issue 或 PR
2. **改进建议**：觉得某个章节讲得不够好 → 写改进建议
3. **代码优化**：第 11、14、15 章的代码可优化空间很大 → 提 PR
4. **习题答案**：读者的练习答案分享 → 一起做习题集
5. **新增案例**：你的真实策略案例 → 写成"读者实战"附录

### 提 PR 的规范

- 文件命名：保持现有 `第XX章-标题.md` 格式
- 中文标点：遵循《中文文案排版指北》
- 代码块：标注语言 + 简要注释
- 章节顺序：保持与目录一致
- 长度控制：单章不超过 800 行
- 跑通 `python scripts/assemble.py` + `python scripts/stats.py`，确认数据更新

---

## 📊 全书统计

> 由 GitHub Actions 自动维护，最新报表见 [stats.md](stats.md)。

当前规模（按 GitHub Actions 最近一次运行）：

- **41** 个 Markdown 文件
- **30 章正文 + 9 篇附录**
- **5,700+** 个章节小节
- **13,675** 行总行数
- **9.69 万** 中文字符
- **12,936** 个英文 / 数字单词

各篇字数占比、章节 Top 10 等详见 [stats.md](stats.md)。

---

## 📜 版本历史

| 版本 | 日期 | 主要变更 |
|------|------|----------|
| **v2.0** | 2026-07 | 第 1-30 章正文 + 附录 A-I + 序与前言 + README，全书完稿 |
|        | 2026-07 | 新增 GitHub Actions：build / pages / lint / stats + 9 个模板 / 配置 |
| v1.x | — | 早期版本（结构不同） |

### v2 vs v1 的主要差异

| # | 位置 | 变更 |
|---|------|------|
| 1 | 第二篇 第 6 章 | 「金融数据获取」从 v1 第 6 章**前移**，让读者尽早拿到数据 |
| 2 | 第二篇 第 7 章 | **新增**「数据可视化与统计基础」 |
| 3 | 第四篇 第 12 章 | 「常见策略」从 10 类**精简**为 4 大类 |
| 4 | 第六篇 第 19 章 | 「组合管理」仅保留分散与再平衡，深内容挪到 29-30 章 |
| 5 | 第七篇 第 20 章 | **新增**「心态与预期管理」 |
| 6 | 第八篇 | ML / DL 内容**移出**主线，仅保留 LLM 工程化用法一章 |
| 7 | 第十篇 第 29 章 | 承接被精简掉的次要策略 |
| 8 | 附录 F / G | **新增** 检查清单 PDF 速查卡 |
| 9 | 全文 | 每篇开头加「调整说明」 |

---

## 📜 版权与许可

> 本书采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可协议。

**你可以**：
- ✅ 自由阅读、分享
- ✅ 引用、摘录（注明来源即可）
- ✅ 在非商业场景下使用

**你不能**：
- ❌ 商业销售本书或其中内容
- ❌ 未经授权的衍生作品

> 完整许可文本请参考：https://creativecommons.org/licenses/by-nc-sa/4.0/

---

## 📬 联系

- **作者**：待出版时补充
- **读者群**：待出版时补充
- **代码仓库**：待出版时补充
- **勘误邮箱**：待出版时补充
- **微信公众号**：待出版时补充

> 出版前反馈请联系出版社；出版后请用上面的渠道。

---

## 🙏 致谢

本书在写作过程中参考了大量前人的工作和社区资源：

- **量化社区**：聚宽、米筐、QuantConnect、BigQuant
- **开源框架**：vnpy、backtrader、vectorbt、TA-Lib
- **数据源**：AKShare、Tushare、Wind、iFinD
- **AI 辅助**：ChatGPT、Claude、DeepSeek、Cursor
- **经典教材**：见 [附录 I](附录I-推荐书目与论文阅读清单.md)
- **试读读者**：感谢在写作过程中提供反馈的所有读者

---

## ⭐ 一句话总结

> **量化交易不是"圣杯"，也不是"骗局"。它是一套工具，用纪律代替情绪，用数据代替感觉，用系统代替冲动。任何人都可以用它，但只有少数人能坚持用好。**

如果这本书帮到了你，那它就完成了它的使命。

**祝你在量化的路上跑得快、跑得稳。**

---

*最后更新：2026-07-04*
*版本：v2.0 + GitHub Actions*
