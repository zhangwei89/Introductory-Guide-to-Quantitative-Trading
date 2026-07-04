# 贡献指南

> 感谢你愿意为《量化交易入门指南 v2》贡献。本指南会告诉你**什么情况该提什么类型**、**怎么写 PR 才容易合入**、**写作规范**是什么。

---

## 一、可以贡献什么

| 贡献类型 | 适合谁 | 怎么贡献 |
|----------|--------|----------|
| 🐛 **勘误**（错别字 / 代码 bug / 公式错） | 任何读者 | 直接发 PR（修改单行 / 单段） |
| 📖 **改进建议**（表述不清 / 结构问题） | 读过本书的读者 | Issue + 描述 |
| ✏️ **章节优化**（重写某段 / 加例子） | 有经验的读者 | 发 PR（自检清单见下） |
| ➕ **新增内容**（读者实战 / 新策略 / 习题答案） | 有实战经验的读者 | 写完整 PR |
| 🌍 **翻译**（英文版 / 其他语言） | 双语读者 | 大型 PR，先 Issue 沟通 |
| 🐍 **代码优化**（回测 / 因子 / 工具脚本） | 程序员读者 | 发 PR（含测试） |
| 🔧 **工具**（CI / 文档生成 / 部署脚本） | DevOps / 程序员 | 发 PR |

---

## 二、不建议贡献什么

- ❌ **直接卖策略 / 推荐股票 / 承诺收益**——绝不允许
- ❌ **未经验证的"圣杯"策略**——可以分享"我的策略 + 回测"，但不要宣传"必赚"
- ❌ **大量机器生成 / 抄写 AI 输出未 review 的内容**——可以**辅助生成**，但所有内容必须人工审过
- ❌ **正文以外的"商业推广"**（广告、群二维码）——可以写"经验交流群在 README"那种不动声色版的引导

---

## 三、提 Issue 的规范

### 三种 Issue 模板

仓库里有三种模板，**先选对的模板**：

1. **Bug Report**（`bug_report.md`）—— 代码 bug、章节错漏、链接失效
2. **Errata**（`errata.md`）—— 小错别字、标点、专有名词
3. **Content Suggestion**（`content_suggestion.md`）—— 改进建议、新增内容

### Issue 标题格式

```
[Ch07] 第 11 章 K 线基础，5.2.1 节 MA 公式错误
[Ch24 typo] "自监督学习" 应为 "监督学习"
[New] 建议新增"个人投资者税务章节"
```

---

## 四、提 PR 的规范

### 4.1 先开 Issue，后开 PR

- 大改动（新增章节 / 重写大段）—— **先开 Issue 讨论**，确认方向后开 PR
- 小改动（错别字 / 单段修正）—— 直接发 PR 即可

### 4.2 分支命名

格式：`<type>/<chapter-or-area>-<short-desc>`

```bash
# 例子
fix/ch11-typo-dual-ma
feat/ch24-new-llm-tool
docs/readme-typo
refactor/scripts-stats
```

### 4.3 Commit 规范（推荐 Conventional Commits）

```bash
feat: 新增第 23 章"实盘监控"中 Docker 部署小节
fix: 修复第 11 章双均线代码 off-by-one
docs: 修正 README 中安装命令错误
refactor: 重构 scripts/stats.py
test: 给 assemble.py 加单测
chore: 更新 .gitignore
```

### 4.4 自检清单（PR 里逐条勾选）

PR 模板里有这一栏，发起 PR 之前请逐条勾选：

```
- [ ] 我已读过对应章节的最新版本（main 分支）
- [ ] 章节顺序与 `目录v2.md` 一致
- [ ] 中文标点遵循《中文文案排页指北》
- [ ] 代码块标注了语言
- [ ] 没有引入未来函数、数据泄露等量化错误
- [ ] 如有数据 / API 变化，已在附录 H 或 README 中更新
- [ ] 我本地跑通 `python scripts/assemble.py`
- [ ] 我本地跑通 `python scripts/stats.py`
- [ ] CI 状态全绿
```

### 4.5 单 PR 的改动范围

- 改动 ≤ 200 行的勘误 / 修改 —— 一次 PR
- 改动 200-800 行 —— 一个章节内的多处调整
- 改动 > 800 行 —— 拆成多个 PR

### 4.6 等价长度阈值

- 单章 PR：建议 ≤ 800 行
- 大改：建议拆 PR（每个 PR 一个原子改动）

---

## 五、写作规范

### 5.1 中文标点

遵循《中文文案排版指北》：

- ✅ 中文句号用 `。`，不用 `.`
- ✅ 中文逗号用 `，`，不用 `,`
- ✅ 中文引号用 `""`，不用 `""` 或 `''`
- ✅ 数字前后有空格，**中文 / 数字之间不空格** —— 例如 `量化交易入门指南 v2`，不是 `量化交易入门指南 v2`
- ✅ 中文标点不与英文单词之间空一格
- ✅ 中英文混排时，中文与英文之间有 1 空格

### 5.2 Markdown 风格

```markdown
# 一级标题（章）
## 二级标题（节）
### 三级标题（小节）
```

代码块必须标注语言：

````markdown
```python
import pandas as pd
df = pd.read_csv("file.csv")
```

```bash
pip install pandas
```
````

### 5.3 文件命名

| 类型 | 格式 | 例子 |
|------|------|------|
| 章 | `第N章-标题.md` | `第1章-什么是量化交易.md` |
| 附录 | `附录X-标题.md` | `附录A-Python常用语法速查.md` |
| 文档 | `Title.md` | `README.md` |
| 脚本 | `snake_case.py` | `assemble.py` |

### 5.4 量化内容的"硬规范"

**绝对不能写错的 5 件事**：

1. **不要引入未来函数**：信号只能用 T-1 及之前的数据
2. **不要用不复权数据做回测**
3. **不写"年化 100%"的承诺**：可以介绍"长期 12-15% 是顶级"
4. **不写未验证的策略**：可以推荐"自己复现 + 样本外检验"
5. **不写模糊的规则**：规则必须可执行

### 5.5 代码风格

```python
# 函数必须有 docstring + 类型注解
def calc_ma(prices: list[float], n: int = 5) -> float:
    """计算 n 日简单移动均线。

    Args:
        prices: 价格序列（升序，最近的在末尾）
        n: 窗口长度，默认 5

    Returns:
        n 日均线值
    """
    if n <= 0:
        raise ValueError("n 必须大于 0")
    return sum(prices[-n:]) / n
```

---

## 六、Code Review 标准

PR 合并前，至少需要：

1. ✅ **CI 全绿**（lint / build / stats）
2. ✅ **1 位维护者 approve**
3. ✅ **解决所有 conversations**
4. ✅ **遵循风格规范**

---

## 七、合并后

合并后请：

1. 检查 GitHub Actions 的 `build` workflow 是否产出 artifact（HTML / EPUB / PDF）
2. 检查 GitHub Pages 是否更新（如果是 pages.yml 触发的）

---

## 八、不接受的贡献

以下 PR 会被直接关闭：

- ❌ 大段爬取他人内容（涉嫌抄袭）
- ❌ 与本书主题无关的内容（提问、广告等）
- ❌ 散布不实信息、夸大收益、误导读者
- ❌ 违反 CC BY-NC-SA 4.0 协议的内容
- ❌ 含有恶意代码或可疑链接

---

## 九、Code of Conduct

参考 [Contributor Covenant](https://www.contributor-covenant.org/zh-cn/version/2/1/code_of_conduct/)。

**核心准则**：

- 友善、包容、尊重不同背景的贡献者
- 接受建设性批评
- 关注对社区最有利的事
- 对其他社区成员表示同理心

违反这些准则的 PR / Issue / 评论会被警告、编辑或直接关闭，情节严重者会被封禁。

---

## 十、有问题？

- 📧 **Email**：（待补充）
- 💬 **读者群**：（待补充）
- 💡 **GitHub Discussions**：鼓励用 Discussions 提"软"问题

---

## 十一、致谢

本书的所有贡献者都会收录在 README 的"致谢"部分。
贡献类型包括：

- 📖 撰写内容
- 🐛 提 bug / 修 bug
- 📝 校对
- 🌐 翻译
- 🎨 设计 / 排版
- 💡 提建议 / 讨论

---

最后更新：2026-07-04 · v2.0

> *本贡献指南参考了 [GitHub Open Source Guides](https://opensource.guide/)、[Contributor Covenant](https://www.contributor-covenant.org/)、[*《中文文案排版指北》](https://github.com/sparanoid/chinese-copywriting-guidelines)*
