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
    else:
        fields.update(("venue", "published", "record", "stage"))
    required = fields - {"resource", "venue", "published", "record", "stage"}
    papers = set()
    records = set()
    for i, row in enumerate(rows, 2):
        location = f"{kind}.csv row {i}"
        if set(row) != fields or None in row.values() or any(not row[k].strip() for k in required):
            raise ValueError(f"{location} has missing or unexpected fields")
        if row["domain"] not in DOMAINS or row["task"] not in TASKS:
            raise ValueError(f"{location} has an unknown domain or task")
        if not (len(row["year"]) == 4 and row["year"].isdigit()):
            raise ValueError(f"{location} needs a four-digit year")
        if kind == "systems" and any(row[k] for k in ("stage", "venue", "published", "record")):
            if (row["stage"] not in STAGES or row["published"] not in ("2025", "2026")
                    or not row["venue"] or not row["record"]):
                raise ValueError(f"{location} needs a stage, venue, year and acceptance record")
            if row["record"] in records:
                raise ValueError(f"{location} repeats a publication record")
            records.add(row["record"])
        for url in filter(None, (row["paper"], row["resource"], row.get("record"))):
            parts = urlsplit(url)
            if parts.scheme != "https" or not parts.hostname or any(c in url for c in ' ()<>|"\r\n'):
                raise ValueError(f"{location} has an invalid URL: {url}")
        if row["paper"] in papers:
            raise ValueError(f"{location} repeats a paper: {row['paper']}")
        papers.add(row["paper"])
    if not rows:
        raise ValueError(f"{kind}.csv has no entries")
    order = {task: i for i, task in enumerate(TASKS)}
    return sorted(rows, key=lambda r: (order[r["task"]], -int(r.get("published") or r["year"]), r["name"].casefold()))


STAGES = {
    "perception": (
        ("Multimodal perception", "多模态感知"),
        ("What should the agent inspect next? It can zoom in on a chart, revisit a video segment or listen for a cue.",
         "智能体还缺什么信息？它可以放大图表局部、回看一段视频，或结合声音定位事件。"),
    ),
    "reasoning": (
        ("Agent reasoning", "智能体推理"),
        ("Which action serves the goal? The agent combines observations with memory to choose a tool, a route or a motion.",
         "下一步该怎么做？智能体结合观察与记忆，选择工具、规划路线或生成动作。"),
    ),
    "feedback": (
        ("Environmental feedback", "环境反馈"),
        ("Did the action work? A changed screen, a new camera view or a tool result can reveal a mistake and prompt a retry.",
         "行动是否奏效？智能体从屏幕变化、相机新画面或工具返回结果中发现偏差，及时调整行动。"),
    ),
    "evolution": (
        ("Agent evolution", "智能体进化"),
        ("What carries over to the next task? Agents can retain successful strategies, revise memories or train on verified trajectories.",
         "什么经验能留给下一次任务？智能体可以提炼可复用的策略、修订记忆，或用验证过的轨迹继续训练。"),
    ),
}


def badge(label, url):
    return f'[![{label}](assets/readme/{label.lower()}.svg)]({url})'


def badges(row):
    links = [badge("Paper", row["paper"])]
    if row["resource"]:
        host = urlsplit(row["resource"]).hostname
        label = {"github.com": "GitHub", "huggingface.co": "Data"}.get(host, "Project")
        links.append(badge(label, row["resource"]))
    return "&nbsp;".join(links)


def publication(row):
    if row.get("record"):
        return f'[{row["venue"]} {row["published"]}]({row["record"]})'
    return row["year"]


def link(row, benchmark=False):
    title = escape(row["title"], quote=True).replace("|", "&#124;")
    ref = f'[{row["name"]}]({row["paper"]} "{title}")'
    if not benchmark:
        ref = f"**{ref}**"
    return f'{ref} · {publication(row)}' + ("<br>" if benchmark else " ") + badges(row)


def recent_papers(rows, lang):
    count = sum(bool(r["stage"]) for r in rows)
    repos = sum(bool(r["stage"]) and urlsplit(r["resource"]).hostname == "github.com" for r in rows)
    lines = [(
        f"**{count} selected papers** · **{repos} with GitHub repositories** · Select a venue to view the official record.",
        f"精选 **{count} 篇论文**，其中 **{repos} 篇**附有 GitHub 仓库。点击会议或期刊名可查看正式记录。",
    )[lang], ""]
    for stage, (headings, prompts) in STAGES.items():
        group = [r for r in rows if r["stage"] == stage]
        lines += ["### " + headings[lang], "", prompts[lang], "",
                  ("| Paper | Resources |", "| 论文 | 发表与资源 |")[lang],
                  "| --- | :---: |"]
        for row in sorted(group, key=lambda r: (-int(r["published"]), r["venue"], r["name"].casefold())):
            title = escape(row["title"], quote=False).replace("|", "&#124;")
            if title.casefold().startswith(row["name"].casefold() + ":"):
                name, rest = title.split(":", 1)
                title = f"**{name}**:{rest}"
            else:
                title = f'**{row["name"]}**<br>{title}'
            lines.append(f'| {title} | {publication(row)}<br>{badges(row)} |')
        lines += [""]
    return "\n".join(lines).strip()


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
                lines.append(f"| {link(row, True)} | {task}<br>*{metric}* |")
        else:
            headings = {r["task"]: TASKS[r["task"]][lang] for r in entries}
            lines += ["## " + names[lang], "", " · ".join(
                f"[{h}](#{h.lower().replace(' ', '-')})" for h in headings.values()
            )]
            for task, heading in headings.items():
                lines += ["", "### " + heading, ""]
                for row in entries:
                    if row["task"] == task:
                        lines.append(f'- {link(row)} — {row["focus" + suffix]}')
        top = ("awesome-multimodal-agent", "多模态智能体精选") if benchmark else ("systems-by-task", "按任务查找系统")
        lines += ["", f'[{("Back to top", "返回顶部")[lang]} ↑](#{top[lang]})', ""]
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
        index = ROOT / ("SYSTEMS.md", "SYSTEMS.zh-CN.md")[lang]
        overview = index.read_text(encoding="utf-8")
        rendered = replace_block(overview, "systems", catalogue(systems, lang))
        if overview != rendered:
            updates[index] = rendered
        stats = [
            ("README.zh-CN.md", "简体中文") if not lang else ("README.md", "English"),
            (index.name, f"{len(systems)} " + ("systems by task", "个系统与方法")[lang]),
            (("#benchmarks", "#评测基准")[lang], f"{len(benchmarks)} " + ("benchmarks", "个评测基准")[lang]),
            (("#toolkits", "#开发工具")[lang], ("Toolkits", "开发工具")[lang]),
            (("#surveys", "#综述")[lang], ("Surveys", "综述")[lang]),
            ("CONTRIBUTING.md", ("Contribute", "参与贡献")[lang]),
        ]
        links = " · ".join(f'<a href="{url}">{label}</a>' for url, label in stats)
        new = replace_block(text, "counts", f'<p align="center">{links}</p>')
        new = replace_block(new, "papers", recent_papers(systems, lang))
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
