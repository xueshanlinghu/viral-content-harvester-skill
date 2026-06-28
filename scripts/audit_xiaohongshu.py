#!/usr/bin/env python3
"""Audit Xiaohongshu copy for common AI-flavored shells."""

from __future__ import annotations

import re
import sys
from pathlib import Path


FORBIDDEN_PATTERNS: list[tuple[str, str]] = [
    (r"不是[^。！？\n]{0,40}而是", "强转折句式"),
    (r"并非[^。！？\n]{0,40}而是", "强转折句式"),
    (r"不在于[^。！？\n]{0,40}在于", "强转折句式"),
    (r"不只是[^。！？\n]{0,40}更是", "强转折句式"),
    (r"与其说[^。！？\n]{0,40}不如说", "强转折句式"),
    (r"真正[^。！？\n]{0,20}的是", "AI 腔判断句"),
    (r"真正值得关注", "AI 腔判断句"),
    (r"本质上", "抽象总结词"),
    (r"这意味着", "AI 腔解释词"),
    (r"值得注意的是", "报告腔"),
    (r"综上所述", "总结腔"),
    (r"总的来说", "总结腔"),
    (r"首先", "结构化路标"),
    (r"其次", "结构化路标"),
    (r"最后", "结构化路标"),
    (r"一句话(?:总结|概括|讲清|说清)", "总结标签"),
    (r"下面(?:我们|我)(?:来|会)", "助手路标"),
    (r"接下来(?:我们|我)(?:来|会)", "助手路标"),
    (r"在当今[^。！？\n]{0,30}时代", "宏大套话"),
    (r"随着[^。！？\n]{0,30}发展", "宏大套话"),
]

STRUCTURE_PATTERNS: list[tuple[str, str]] = [
    (r"^#{1,6}\s+", "不要在小红书正文中使用 Markdown 标题"),
    (r"^\|.+\|$", "不要在小红书正文中使用表格"),
    (r"^##\s*(互动|标签|正文|使用说明|发布备注)", "不要输出单独栏目"),
]


def line_matches(text: str) -> list[str]:
    issues: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern, label in FORBIDDEN_PATTERNS + STRUCTURE_PATTERNS:
            if re.search(pattern, line):
                issues.append(f"{lineno}: {label}: {line.strip()}")
    return issues


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: audit_xiaohongshu.py <path>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    issues = line_matches(text)
    if issues:
        print("Xiaohongshu audit failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Xiaohongshu audit passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
