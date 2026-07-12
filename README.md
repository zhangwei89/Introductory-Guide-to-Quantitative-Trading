# 量化交易入门指南 v2 · docsify 部署版

仓库已经从 **pandoc 单文件** 切换到 **docsify**。GitHub Pages 现在直接由 docsify 渲染，不再需要 GitHub Actions 跑 pandoc。

## 已生成的入口文件

```
index.html      # docsify 入口（Action-System 红色主题）
_sidebar.md     # 30 章 + 9 附录的目录
_navbar.md      # 顶部导航条
.nojekyll       # 关闭 Jekyll，让下划线开头的文件能被访问
```

## 30 章 md 文件 + 9 附录 md 文件仓库里已存在

`第1章-什么是量化交易.md` ~ `第30章-未来的发展方向.md`，以及附录 A–I，全部保留原样。docsify 按 `_sidebar.md` 里的链接去拉。

## 上线步骤

```bash
# 在本地克隆下来的仓库里
git add index.html _sidebar.md _navbar.md .nojekyll
git commit -m "chore: docsify 化，统一为 Action-System 视觉 (#c0392b)"
git push
```

GitHub Pages 会在 30 秒内重新部署。

## ⚠️ 已停掉 pandoc 流程

仓库的 `.github/workflows/` 里之前有 pandoc 重建 `index.html` 的脚本。

**docsify 接管之后，那些 workflow 必须禁用**，否则每次 push 都会把 docsify 的 `index.html` 又覆盖回 pandoc 版本。

具体做法：

```bash
# 方法 1：清空 workflow 文件（推荐）
rm -rf .github/workflows

# 方法 2：逐个禁用
# 在 .github/workflows/*.yml 里加 branches-ignore / 注释掉
```

## 与其他 10 本书的差异

这本特别加挂了 prismjs 的 python / yaml / json 组件，因为书里有大量 Python 代码片段。其他 10 本只挂了 bash + markdown。

如果其他书后面也需要更多语言高亮，把对应 `<script src="...prism-{lang}.min.js"></script>` 行复制过去就行。