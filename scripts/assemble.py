#!/usr/bin/env python3
"""assemble.py — 把所有章节按目录顺序拼成一个 Markdown 文件，供 Pandoc 转 HTML / EPUB / PDF。"""

import re
import sys
from datetime import datetime
from pathlib import Path

# 兼容 Windows GBK 控制台：把 stdout 切到 UTF-8
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
ASSEMBLED = BUILD / "assembled.md"

# 全书结构：顺序拼接，按"嵌入主文档"的方式调整 H1 → H2
ORDER = [
    # 序与目录
    "序与前言.md",
    "目录v2.md",
    # 第一篇 建立量化交易思维
    "第1章-什么是量化交易.md",
    "第2章-金融市场基础.md",
    "第3章-收益与风险.md",
    # 第二篇 Python 与数据基础
    "第4章-Python快速入门.md",
    "第5章-数据分析基础.md",
    "第6章-金融数据获取与存储.md",
    "第7章-数据可视化与统计基础.md",
    # 第三篇 技术分析与因子
    "第8章-K线基础.md",
    "第9章-常见技术指标.md",
    "第10章-因子入门.md",
    # 第四篇 策略开发
    "第11章-双均线策略.md",
    "第12章-常见策略.md",
    "第13章-仓位管理.md",
    # 第五篇 回测系统
    "第14章-回测基础.md",
    "第15章-Backtrader实战.md",
    "第16章-回测评价.md",
    # 第六篇 风险控制与组合
    "第17章-风险控制基础.md",
    "第18章-组合管理.md",
    "第19章-策略组合.md",
    # 第七篇 心态与实盘交易
    "第20章-心态与预期管理.md",
    "第21章-实盘架构.md",
    "第22章-自动交易.md",
    "第23章-实盘监控.md",
    # 第八篇 AI 辅助量化
    "第24章-AI辅助量化.md",
    # 第九篇 构建自己的量化系统
    "第25章-完整的量化系统.md",
    "第26章-从策略到实盘.md",
    "第27章-常见错误.md",
    # 第十篇 学习路线与进阶方向
    "第28章-如何持续提高.md",
    "第29章-经典策略解析.md",
    "第30章-未来的发展方向.md",
    # 附录
    "附录A-Python常用语法速查.md",
    "附录B-常用数学与统计公式.md",
    "附录C-技术指标计算公式.md",
    "附录D-常见金融术语.md",
    "附录E-回测结果解读指南.md",
    "附录F-策略开发检查清单.md",
    "附录G-风险控制检查清单.md",
    "附录H-国内外常用量化平台与工具.md",
    "附录I-推荐书目与论文阅读清单.md",
]


def shift_heading_level(text: str, delta: int) -> str:
    """把 Markdown 标题层级整体平移。

    delta = -1 → H1 → H2（章节嵌入主文档时用）
    delta = +1 → H1 → H0（理论上不合法，但代码不阻止）

    只匹配"行首的 # + 空格"，不影响代码块里的 # 注释。
    """

    def repl(match: re.Match) -> str:
        hashes = match.group(1)
        new_count = max(1, len(hashes) + delta)
        return "#" * new_count + match.group(2)

    return re.sub(r"^(#{1,6})(\s+)", repl, text, flags=re.MULTILINE)


def strip_first_h1(text: str) -> str:
    """去掉文件最开头的 H1 行（已嵌入主文档时不需要重复标题）。"""
    return re.sub(r"^#\s+.+?\n", "", text, count=1, flags=re.MULTILINE)


def main() -> None:
    BUILD.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    parts = [
        "---\n",
        'title: "量化交易入门指南 v2"\n',
        'subtitle: "从零基础到自建系统的完整路径"\n',
        'author: "量化入门指南编委会"\n',
        f'date: "{today}"\n',
        'lang: zh-CN\n',
        'documentclass: book\n',
        'classoption: [oneside]\n',
        'geometry: margin=2.5cm\n',
        'mainfont: "Noto Serif CJK SC"\n',
        'sansfont: "Noto Sans CJK SC"\n',
        'monofont: "Noto Sans Mono CJK SC"\n',
        "---\n",
        "\n",
        "# 量化交易入门指南 v2\n",
        "\n",
        "> 写给零基础读者的实战手册。  \n",
        "> 本书用 30 章正文 + 9 篇附录，覆盖量化交易从思维到实盘的全部核心。\n",
        "\n",
        "\\newpage\n",
    ]

    included: list[str] = []
    missing: list[str] = []

    for filename in ORDER:
        path = ROOT / filename
        if not path.exists():
            missing.append(filename)
            print(f"  [warn] 跳过（文件不存在）: {filename}")
            continue

        text = path.read_text(encoding="utf-8")
        # 1. 去掉每个文件自己的 H1（主文档已有大标题）
        text = strip_first_h1(text)
        # 2. 其余标题整体下移一级（章节内的 H2 → H3，等等）
        text = shift_heading_level(text, -1)
        # 3. 在每个文件之间加分页
        parts.append(text.strip())
        parts.append("\n\n\\newpage\n\n")
        included.append(filename)
        print(f"  [ok]   拼接: {filename}")

    assembled = "".join(parts).rstrip() + "\n"
    ASSEMBLED.write_text(assembled, encoding="utf-8")

    print()
    print(f"[done] 完成。共拼接 {len(included)} 个文件，{len(missing)} 个缺失。")
    print(f"       输出: {ASSEMBLED}")
    if missing:
        print(f"       缺失文件: {missing}")


if __name__ == "__main__":
    main()
