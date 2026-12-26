"""Regenerate the two catalogues in place. No downloads or third-party packages."""
import argparse
import csv
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {
    "information": ("Information access", "信息获取"),
    "software": ("Computer use", "软件操作"),
    "embodied": ("Embodied action", "具身行动"),
}
TASKS = {
    "Search": ("Visual search", "视觉检索"),
    "Video": ("Video search and memory", "视频检索与记忆"),
    "Documents": ("Charts and documents", "图表与文档"),
    "Analysis": ("Visual reasoning and tools", "视觉推理与工具调用"),
    "Audio": ("Audio and speech", "音频与语音"),
    "Dialogue": ("Visual dialogue", "视觉对话"),
    "Web": ("Web navigation", "网页操作"),
    "Desktop": ("Desktop agents", "桌面智能体"),
    "Mobile": ("Mobile apps", "移动应用"),
    "Grounding": ("GUI grounding", "界面元素定位"),
    "Creation": ("Image creation and editing", "图像生成与编辑"),
    "Navigation": ("Navigation", "具身导航"),
    "Planning": ("Household tasks and games", "家务与游戏"),
    "Manipulation": ("Manipulation and recovery", "物体操作与失败恢复"),
    "Policies": ("Vision-language-action policies", "视觉语言动作策略"),
    "Teamwork": ("Multi-agent cooperation", "多智能体协作"),
}


def load(kind):
    with (ROOT / "data" / f"{kind}.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    fields = {"domain", "task", "name", "year", "title", "paper", "resource", "focus", "focus_zh"}
    if kind == "benchmarks":
        fields.update(("metric", "metric_zh"))
    papers = set()
    for i, row in enumerate(rows, 2):
        location = f"{kind}.csv row {i}"
        if set(row) != fields or None in row.values() or any(not row[k].strip() for k in fields - {"resource"}):
            raise ValueError(f"{location} has missing or unexpected fields")
        if row["domain"] not in DOMAINS or row["task"] not in TASKS:
            raise ValueError(f"{location} has an unknown domain or task")
        if not (len(row["year"]) == 4 and row["year"].isdigit()):
            raise ValueError(f"{location} needs a four-digit year")
        for url in filter(None, (row["paper"], row["resource"])):
            parts = urlsplit(url)
            if parts.scheme != "https" or not parts.hostname or any(c in url for c in ' ()<>|"\r\n'):
                raise ValueError(f"{location} has an invalid URL: {url}")
        if row["paper"] in papers:
            raise ValueError(f"{location} repeats a paper: {row['paper']}")
        papers.add(row["paper"])
    if not rows:
        raise ValueError(f"{kind}.csv has no entries")
    order = {task: i for i, task in enumerate(TASKS)}
    return sorted(rows, key=lambda r: (order[r["task"]], -int(r["year"]), r["name"].casefold()))


def link(row, lang, benchmark=False):
    title = escape(row["title"], quote=True).replace("|", "&#124;")
    ref = f'[{row["name"]}]({row["paper"]} "{title}")'
    if not benchmark:
        ref = f"**{ref}**"
    ref += ("<br>" if benchmark else " ") + f'({row["year"]})'
    url = row["resource"]
    if url:
        host = urlsplit(url).hostname
        label = {"github.com": ("Repo", "仓库"), "huggingface.co": ("Data", "数据")}.get(
            host, ("Project", "项目")
        )
        ref += f" · [{label[lang]}]({url})"
    return ref


def catalogue(rows, lang, benchmark=False):
    suffix = ("", "_zh")[lang]
    lines = []
    for domain, names in DOMAINS.items():
        entries = [r for r in rows if r["domain"] == domain]
        if not entries:
            continue
        if benchmark:
            lines += ["### " + (names[0] + " benchmarks", names[1] + "基准")[lang], "",
                      ("| Benchmark | Task and metric |", "| 基准 | 任务与指标 |")[lang],
                      "| --- | --- |"]
            for row in entries:
                task = row["focus" + suffix].replace("|", r"\|")
                metric = row["metric" + suffix].replace("|", r"\|")
                lines.append(f"| {link(row, lang, True)} | {task}<br>*{metric}* |")
        else:
            headings = {r["task"]: TASKS[r["task"]][lang] for r in entries}
            lines += ["## " + names[lang], "", " · ".join(
                f"[{h}](#{h.lower().replace(' ', '-')})" for h in headings.values()
            )]
            for task, heading in headings.items():
                lines += ["", "### " + heading, ""]
                for row in entries:
                    if row["task"] == task:
                        lines.append(f'- {link(row, lang)} — {row["focus" + suffix]}')
        lines += ["", ("[Back to top ↑](#awesome-multimodal-agent)", "[返回顶部 ↑](#多模态智能体精选)")[lang], ""]
    return "\n".join(lines).strip()


def replace_block(text, key, body):
    start, end = f"<!-- {key} -->", f"<!-- /{key} -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(end) < text.index(start):
        raise ValueError(f"Missing or ambiguous markers for {key}")
    return text.split(start)[0] + f"{start}\n\n{body}\n\n{end}" + text.split(end)[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail on stale README sections without writing")
    check = parser.parse_args().check
    systems, benchmarks = load("systems"), load("benchmarks")
    updates = {}
    for lang, filename in enumerate(("README.md", "README.zh-CN.md")):
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        stats = [
            ('README.zh-CN.md', '简体中文') if not lang else ('README.md', 'English'),
            ('data/systems.csv', f'{len(systems)} ' + ('systems', '个系统')[lang]),
            ('data/benchmarks.csv', f'{len(benchmarks)} ' + ('benchmarks', '个评测基准')[lang]),
            ('CONTRIBUTING.md', ('Contribute', '参与贡献')[lang]),
        ]
        links = " · ".join(f'<a href="{url}">{label}</a>' for url, label in stats)
        new = replace_block(text, "counts", f'<p align="center">{links}</p>')
        new = replace_block(new, "systems", catalogue(systems, lang))
        new = replace_block(new, "benchmarks", catalogue(benchmarks, lang, True))
        if new != text:
            updates[path] = new
    if check and updates:
        raise SystemExit("Run python3 scripts/update.py to refresh " + ", ".join(p.name for p in updates))
    for path, new in updates.items():
        path.write_text(new, encoding="utf-8")
        print("Updated", path.name)
    print(f"{len(systems)} systems, {len(benchmarks)} benchmarks")


if __name__ == "__main__":
    main()
