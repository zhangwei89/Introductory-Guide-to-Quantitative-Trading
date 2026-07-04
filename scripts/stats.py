#!/usr/bin/env python3
"""stats.py — 统计全书字数、文件数、章节数等指标，输出 stats.json 和 stats.md。"""

import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# 兼容 Windows GBK 控制台：把 stdout 切到 UTF-8
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


ROOT = Path(__file__).resolve().parent.parent

# 全书结构（与 assemble.py 保持一致）
PARTS = {
    "序与前言": ["序与前言.md", "目录v2.md"],
    "第一篇 建立量化交易思维": [
        "第1章-什么是量化交易.md",
        "第2章-金融市场基础.md",
        "第3章-收益与风险.md",
    ],
    "第二篇 Python 与数据基础": [
        "第4章-Python快速入门.md",
        "第5章-数据分析基础.md",
        "第6章-金融数据获取与存储.md",
        "第7章-数据可视化与统计基础.md",
    ],
    "第三篇 技术分析与因子": [
        "第8章-K线基础.md",
        "第9章-常见技术指标.md",
        "第10章-因子入门.md",
    ],
    "第四篇 策略开发": [
        "第11章-双均线策略.md",
        "第12章-常见策略.md",
        "第13章-仓位管理.md",
    ],
    "第五篇 回测系统": [
        "第14章-回测基础.md",
        "第15章-Backtrader实战.md",
        "第16章-回测评价.md",
    ],
    "第六篇 风险控制与组合": [
        "第17章-风险控制基础.md",
        "第18章-组合管理.md",
        "第19章-策略组合.md",
    ],
    "第七篇 心态与实盘交易": [
        "第20章-心态与预期管理.md",
        "第21章-实盘架构.md",
        "第22章-自动交易.md",
        "第23章-实盘监控.md",
    ],
    "第八篇 AI 辅助量化": ["第24章-AI辅助量化.md"],
    "第九篇 构建自己的量化系统": [
        "第25章-完整的量化系统.md",
        "第26章-从策略到实盘.md",
        "第27章-常见错误.md",
    ],
    "第十篇 学习路线与进阶方向": [
        "第28章-如何持续提高.md",
        "第29章-经典策略解析.md",
        "第30章-未来的发展方向.md",
    ],
    "附录": [
        "附录A-Python常用语法速查.md",
        "附录B-常用数学与统计公式.md",
        "附录C-技术指标计算公式.md",
        "附录D-常见金融术语.md",
        "附录E-回测结果解读指南.md",
        "附录F-策略开发检查清单.md",
        "附录G-风险控制检查清单.md",
        "附录H-国内外常用量化平台与工具.md",
        "附录I-推荐书目与论文阅读清单.md",
    ],
}

# 匹配中文字符（含全角标点）
RE_CHINESE = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")
# 匹配英文 / 数字 "单词"
RE_WORD = re.compile(r"[A-Za-z0-9_]+")
# 匹配代码块（要排除，因为代码里也有"字"）
RE_CODE_BLOCK = re.compile(r"```.*?```", re.DOTALL)


def count_text(text: str) -> dict[str, int]:
    """统计文本里的各种计数。"""
    # 1. 中文字符数
    chinese = len(RE_CHINESE.findall(text))
    # 2. 英文单词数（排除代码块内的内容）
    no_code = RE_CODE_BLOCK.sub("", text)
    words = len(RE_WORD.findall(no_code))
    # 3. 总字符数（不含空白）
    chars_no_space = len(re.sub(r"\s+", "", text))
    # 4. 行数
    lines = len([line for line in text.splitlines() if line.strip()])
    return {
        "chinese": chinese,
        "words": words,
        "chars_no_space": chars_no_space,
        "lines": lines,
    }


def format_wan(n: int) -> str:
    """把字数格式化成 'X.XX 万'。"""
    return f"{n / 10000:.2f} 万"


def main() -> None:
    total_chinese = 0
    total_words = 0
    total_lines = 0
    total_files = 0
    chapter_stats: list[dict] = []
    part_stats: dict[str, dict] = defaultdict(
        lambda: {"chinese": 0, "files": 0}
    )

    for part_name, files in PARTS.items():
        for filename in files:
            path = ROOT / filename
            if not path.exists():
                continue

            text = path.read_text(encoding="utf-8")
            counts = count_text(text)

            chapter_stats.append(
                {
                    "part": part_name,
                    "file": filename,
                    "chinese": counts["chinese"],
                    "words": counts["words"],
                    "lines": counts["lines"],
                }
            )
            total_chinese += counts["chinese"]
            total_words += counts["words"]
            total_lines += counts["lines"]
            total_files += 1
            part_stats[part_name]["chinese"] += counts["chinese"]
            part_stats[part_name]["files"] += 1

    # 输出 stats.json
    data = {
        "generated_at": datetime.now().isoformat(),
        "totals": {
            "files": total_files,
            "chinese_chars": total_chinese,
            "words": total_words,
            "lines": total_lines,
            "wan_chars": round(total_chinese / 10000, 2),
        },
        "by_part": dict(part_stats),
        "chapters": chapter_stats,
    }
    (ROOT / "stats.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # 输出 stats.md（给人看的报表）
    md = [
        "# 全书统计",
        "",
        f"> 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## 总览",
        "",
        f"- 文件数：**{total_files}** 个",
        f"- 中文字数：**{format_wan(total_chinese)}** 字",
        f"- 英文单词数：**{total_words}** 个",
        f"- 总行数：**{total_lines:,}** 行",
        "",
        "## 各篇字数",
        "",
        "| 篇 | 文件数 | 中文字数 | 占比 |",
        "|----|--------|----------|------|",
    ]
    for part_name, stats in part_stats.items():
        pct = stats["chinese"] / total_chinese * 100 if total_chinese else 0
        md.append(
            f"| {part_name} | {stats['files']} | "
            f"{format_wan(stats['chinese'])} 字 | {pct:.1f}% |"
        )

    md.extend(["", "## 各章节字数 Top 10", "", "| 章节 | 字数 |", "|------|------|"])
    top10 = sorted(chapter_stats, key=lambda x: x["chinese"], reverse=True)[:10]
    for c in top10:
        md.append(f"| {c['file']} | {format_wan(c['chinese'])} |")

    md.extend(["", "---", "", "*由 `scripts/stats.py` 自动生成*"])

    (ROOT / "stats.md").write_text("\n".join(md), encoding="utf-8")

    print(f"[done] 总字数: {format_wan(total_chinese)}")
    print(f"       总文件: {total_files}")
    print(f"       总行数: {total_lines:,}")
    print(f"       输出: stats.json + stats.md")


if __name__ == "__main__":
    main()
