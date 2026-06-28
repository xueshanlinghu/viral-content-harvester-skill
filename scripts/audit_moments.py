#!/usr/bin/env python3
"""Audit WeChat Moments copy for AI-flavored or over-structured writing."""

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
    (r"在当今[^。！？\n]{0,30}时代", "宏大套话"),
    (r"随着[^。！？\n]{0,30}发展", "宏大套话"),
    (r"限时|赶紧|错过就亏|免费领取|无偿分享", "营销味过重"),
]

DISALLOWED_SECTIONS = {"故事版", "互动提问", "轻转化版", "标签", "发布说明", "自检报告"}
ALLOWED_SECTIONS = {"朋友圈文案", "短版", "标准版"}


def audit(text: str) -> list[str]:
    issues: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        for pattern, label in FORBIDDEN_PATTERNS:
            if re.search(pattern, stripped):
                issues.append(f"{lineno}: {label}: {stripped}")

        heading = re.match(r"^#{1,6}\s+(.+)$", stripped)
        if heading:
            title = heading.group(1).strip()
            if title in DISALLOWED_SECTIONS:
                issues.append(f"{lineno}: 不要输出该栏目: {stripped}")
            elif title not in ALLOWED_SECTIONS:
                issues.append(f"{lineno}: 朋友圈只允许短版和标准版栏目: {stripped}")

        if re.match(r"^\|.+\|$", stripped):
            issues.append(f"{lineno}: 不要在朋友圈文案中使用表格: {stripped}")

    if "## 短版" not in text:
        issues.append("缺少短版")
    if "## 标准版" not in text:
        issues.append("缺少标准版")

    return issues


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: audit_moments.py <path>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    issues = audit(text)
    if issues:
        print("Moments audit failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Moments audit passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
