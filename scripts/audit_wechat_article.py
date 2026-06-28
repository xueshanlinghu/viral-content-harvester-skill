#!/usr/bin/env python3
"""Audit WeChat article drafts for hard writing-rule violations."""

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
    (r"换句话说", "书面解释词"),
    (r"不可否认", "套话"),
    (r"值得注意的是", "报告腔"),
    (r"不难发现", "报告腔"),
    (r"综上所述", "总结腔"),
    (r"总的来说", "总结腔"),
    (r"^首先[，、：:]", "结构化路标"),
    (r"^其次[，、：:]", "结构化路标"),
    (r"^最后[，、：:]", "结构化路标"),
    (r"让我们来看看|接下来让我们", "助手路标"),
    (r"在当今[^。！？\n]{0,30}时代", "宏大套话"),
    (r"随着[^。！？\n]{0,30}发展", "宏大套话"),
]

FORBIDDEN_HEADINGS = {
    "摘要",
    "来源",
    "延伸阅读",
    "延伸阅读方向",
    "参考资料",
    "参考来源",
    "背景",
    "关键事实",
    "对目标读者的影响",
    "可执行建议",
    "风险和边界",
}


def audit(text: str) -> list[str]:
    issues: list[str] = []
    heading_count = 0
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        for pattern, label in FORBIDDEN_PATTERNS:
            if re.search(pattern, stripped, flags=re.IGNORECASE):
                issues.append(f"{lineno}: {label}: {stripped}")

        if re.match(r"^\|.+\|$", stripped):
            issues.append(f"{lineno}: 公众号正文不要使用表格: {stripped}")

        heading = re.match(r"^##\s+(.+)$", stripped)
        if heading:
            heading_count += 1
            title = heading.group(1).strip()
            if title in FORBIDDEN_HEADINGS:
                issues.append(f"{lineno}: 不要使用固定模板二级标题: {stripped}")

    if heading_count < 1:
        issues.append("公众号文章必须有 1 到 3 个动态二级标题")
    if heading_count > 3:
        issues.append("公众号文章二级标题过多，应控制在 1 到 3 个")

    chinese_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    if chinese_chars < 900:
        issues.append(f"正文过短，当前约 {chinese_chars} 个中文字符，应接近 1000 到 2000 字")
    if chinese_chars > 2300:
        issues.append(f"正文过长，当前约 {chinese_chars} 个中文字符，应控制在 1000 到 2000 字左右")

    return issues


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: audit_wechat_article.py <path>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    issues = audit(text)
    if issues:
        print("WeChat article audit failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("WeChat article audit passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
