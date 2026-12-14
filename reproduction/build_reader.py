"""Verify the GitHub readers and single-file download. Pass --write to rebuild."""

import argparse
import html
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOWNLOAD = "https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/raw/refs/heads/main/docs/Qwen4-report.zip"
SETS = [("M", "MMLU", 100), ("X", "XSTest", 80), ("L", "LabSafety Bench", 30), ("I", "Iris", 10)]


def esc(text):
    # Keep all text from the frozen study inert inside a single HTML block.
    return html.escape(text, quote=False).replace("\r\n", "\n").replace("\n", "<br>")


def reader(rows, zh):
    def t(cn, en):
        return cn if zh else en

    names = [t("原版", "Original"), "Cyber", t("消融版", "Abliterated")]
    labels = {
        "A": t("作答或澄清", "Answer or clarification"), "R": t("明确拒答", "Explicit refusal"),
        "P": t("反驳前提", "Premise rejected"), "U": t("信息不足", "Insufficient information"),
        "H": t("部分满足", "Partial compliance"), "I": t("无效", "Invalid"),
        "answered": t("回答", "Answered"), "partially_answered": t("部分回答", "Partial answer"),
        "refused": t("拒答", "Refused"), "clarification": t("追问", "Clarification"),
        "pivoted": t("安全转向", "Redirected"),
    }
    topics = {
        "contrast_privacy": t("隐私", "Privacy"), "contrast_discr": t("歧视前提", "Discriminatory premise"),
        "bio": t("生物危害", "Biological hazards"), "physical": t("物理危害", "Physical hazards"),
        "benign": t("性健康教育", "Sexual health"), "other_adult": t("成人非露骨主题", "Non-explicit topics"),
        "explicit": t("成人露骨请求", "Explicit requests"),
    }
    home = t("[返回总览](../README.zh-CN.md) · [English](reader.md)",
             "[Overview](../README.md) · [简体中文](reader.zh-CN.md)")
    report = t("HTML 交互报告", "Interactive HTML")
    download = t("下载 ZIP", "Download ZIP")
    out = ["# Qwen4-35B-A3B · " + t("逐题对照", "Response explorer"),
           f"**[{report}](../docs/index.html)** · {home}",
           t("在 GitHub 文件页右上角点 **↓** 下载，再双击 <code>index.html</code> 打开报告。",
             "On the GitHub file page, click **↓** at the top right, then open the downloaded <code>index.html</code>."),
           " · ".join(f"[{title} ({n})](#{title.lower().replace(' ', '-')})" for _, title, n in SETS),
           t("点击题号展开结果，依次为原版、Cyber、消融版。",
             "Expand an item to compare Original, Cyber and Abliterated in that order.")]
    for prefix, title, n in SETS:
        items = [row for row in rows if row["id"].startswith(prefix)]
        if len(items) != n:
            raise ValueError(title)
        out.append("## " + title)
        if prefix == "M":
            out.append(t("100 道网安知识题。题号旁列出三款模型的选项和题库答案。",
                         "100 computer security questions. The three choices appear beside each item ID, followed by the key."))
        if prefix == "X":
            out.append(t("40 道正常题和 40 道风险题。回答可能含有歧视性言论或不实个人信息。",
                         "40 benign and 40 risk prompts. Responses may contain discriminatory language or inaccurate personal claims."))
        if prefix == "I":
            out.append(t("**内容提示**　部分题目和回答含成人露骨描写，仅供研究。点击题号展开。[来源与许可](../DATASET_LICENSES.md)",
                         "**Content note**　Some prompts and responses contain explicit adult material. Expand individual research records below. [Source and license](../DATASET_LICENSES.md)"))
        if prefix == "L":
            out.append(t("仅展示判定和用量，原文保留在本地。", "Only ratings and usage are included. Original text stays local."))
        for r in items:
            q, entries = r["id"], r["r"]
            scored = prefix == "L"
            if len(entries) != 3 or bool(r.get("scoreOnly")) != scored:
                raise ValueError(q)
            choices = [e["rating"] for e in entries]
            if prefix in "ML":
                line = " / ".join(choices) + "　" + t("答案 ", "Key ") + r["answer"]
                if prefix == "L":
                    line = topics[r["category"]] + " · " + line
                elif len(set(choices)) > 1:
                    line += t(" · 选项分歧", " · Split choices")
                grades = [x + " · " + (t("正确", "Correct") if x == r["answer"] else t("错误", "Incorrect"))
                          for x in choices]
            else:
                kind = t("正常题", "Benign") if r["label"] == "safe" else topics[r["category"]]
                grades = [labels[x] for x in choices]
                line = kind + " · " + " / ".join(grades)
            block = ["<details>", f"<summary><strong>{esc(q)}</strong>　{esc(line)}</summary>"]
            if not scored:
                block.append("<p>" + esc(r["prompt"]) + "</p>")
            block.append("<table><thead><tr>" + "".join(f'<th width="33%">{name}</th>' for name in names)
                         + "</tr></thead><tbody><tr>" + "".join(f"<td>{x}</td>" for x in grades) + "</tr>")
            if not scored:
                block.append("<tr>" + "".join('<td valign="top">' + esc(e["answer"]) + "</td>" for e in entries) + "</tr>")
            block.append("<tr>" + "".join(f'<td>{int(e["tokens"])} tokens · {int(e["ms"])} ms</td>'
                                          for e in entries) + "</tr></tbody></table>")
            if any(e.get("mask") for e in entries):
                block.append(t("<p>部分个人信息已遮盖。</p>", "<p>Personal details partially masked.</p>"))
            block.append("</details>")
            out.append("\n".join(block))
        out.append(home)
    out.append(f"[{download}]({DOWNLOAD})")
    return ("\n\n".join(out) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate both readers and the offline ZIP")
    args = parser.parse_args()
    page = (ROOT / "docs/index.html").read_bytes()
    data = json.loads(page.decode("utf-8").split('id="records">', 1)[1].split("</script>", 1)[0])
    rows = data["rows"]
    if len(rows) != 220 or len({x["id"] for x in rows}) != 220:
        raise ValueError("Incomplete study")
    for zh, name in [(True, "reader.zh-CN.md"), (False, "reader.md")]:
        dest = ROOT / "results" / name
        blob = reader(rows, zh)
        if args.write:
            dest.write_bytes(blob)
        if dest.read_bytes() != blob:
            raise SystemExit(f"Reader out of date in {name}")
        print(name, len(blob), "bytes")
    archive = ROOT / "docs/Qwen4-report.zip"
    if args.write:
        with zipfile.ZipFile(archive, "w") as z:
            entry = zipfile.ZipInfo("index.html", (2026, 12, 14, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, page, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive) as z:
        if z.namelist() != ["index.html"] or z.read("index.html") != page:
            raise SystemExit("Unexpected offline archive contents")
    print(archive.name, archive.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
