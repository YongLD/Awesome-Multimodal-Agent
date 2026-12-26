"""Rebuild the bilingual chapter lists and task indexes. No downloads or third-party packages."""
import argparse
import csv
from html import escape
from pathlib import Path
import re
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
    fields = {"name", "year", "title", "paper", "resource", "focus", "focus_zh"}
    if kind != "papers":
        fields.update(("domain", "task"))
    if kind == "benchmarks":
        fields.update(("metric", "metric_zh"))
    else:
        fields.update(("venue", "published", "record", "topics"))
    required = fields - {"resource", "venue", "published", "record"}
    papers = set()
    records = set()
    for i, row in enumerate(rows, 2):
        location = f"{kind}.csv row {i}"
        if set(row) != fields or None in row.values() or any(not row[k].strip() for k in required):
            raise ValueError(f"{location} has missing or unexpected fields")
        if any("\n" in row[k] or "\r" in row[k] for k in ("title", "focus", "focus_zh")):
            raise ValueError(f"{location} needs a single line for each title and summary")
        if kind != "papers" and (row["domain"] not in DOMAINS or row["task"] not in TASKS):
            raise ValueError(f"{location} has an unknown domain or task")
        if not (len(row["year"]) == 4 and row["year"].isdigit()):
            raise ValueError(f"{location} needs a four-digit year")
        if kind != "benchmarks":
            tags = row["topics"].split()
            if set(tags) - TOPICS.keys() or len(tags) != len(set(tags)):
                raise ValueError(f"{location} has invalid or repeated topics")
            if any(row[k] for k in ("venue", "published", "record")):
                if (not row["venue"].strip() or not row["record"]
                        or not re.fullmatch(r"(19|20)[0-9]{2}", row["published"])):
                    raise ValueError(f"{location} needs a venue, year and official record")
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
    if kind == "papers":
        return rows
    order = {task: i for i, task in enumerate(TASKS)}
    return sorted(rows, key=lambda r: (order[r["task"]], -int(r.get("published") or r["year"]), r["name"].casefold()))


# The methods chapter has one more level than the other two chapters.
TOPICS = {
    "fusion": ("Encoding, Alignment, and Fusion", "编码、对齐与融合"),
    "spatial": ("Visual and Spatial Grounding", "视觉与空间定位"),
    "active": ("Active Perception", "主动感知"),
    "memory": ("Memory", "记忆"),
    "reasoning": ("Reasoning", "推理"),
    "planning": ("Task Planning", "任务规划"),
    "grounding": ("Action Grounding", "动作定位与映射"),
    "policy": ("Action Policies", "动作策略"),
    "verification": ("Verification and Recovery", "验证与恢复"),
    "learning": ("Reflection and Learning", "反思与学习"),
    "human": ("Collaborative Feedback", "协作反馈"),
    "information": ("Information Environments", "信息环境"),
    "software": ("Software Environments", "软件环境"),
    "simulated": ("Simulated Environments", "仿真环境"),
    "physical": ("Physical Environments", "物理环境"),
    "cross": ("Cross-Environment Interaction and Transfer", "跨环境交互与迁移"),
    "perception-models": ("Agentic Perception Models", "智能体感知模型"),
    "world": ("Multimodal World Models", "多模态世界模型"),
    "streaming": ("Streaming and Asynchronous Control", "流式与异步控制"),
    "collaboration": ("Multi-Agent Collaboration", "多智能体协作"),
    "harness": ("Harness Engineering", "Harness 工程"),
    "improvement": ("Recursive Self-Improvement", "递归自我改进"),
}
METHODS = {
    ("Perception", "感知"): ("fusion", "spatial", "active"),
    ("Reasoning and Memory", "推理与记忆"): ("memory", "reasoning"),
    ("Planning and Execution", "规划与执行"): ("planning", "grounding", "policy"),
    ("Verification and Adaptation", "验证与适应"): ("verification", "learning", "human"),
}
CHAPTERS = [
    (("Methods and Frameworks for Multimodal Agents", "多模态智能体的方法与框架"),
     ("Methods", "方法与框架"), METHODS),
    (("Modalities and Environments", "模态与环境"),
     ("Environments", "模态与环境"),
     ("information", "software", "simulated", "physical", "cross")),
    (("Emerging Technologies for Multimodal Agents", "多模态智能体的前沿技术"),
     ("Emerging technologies", "前沿技术"),
     ("perception-models", "world", "streaming", "collaboration", "harness", "improvement")),
]


def anchor(title):
    return "#" + re.sub(r"[,、（）]", "", title.lower()).replace(" ", "-")


def nav(title):
    return f"[{title}]({anchor(title)})"


def check_unique(rows):
    for field in ("paper", "title", "record"):
        seen = set()
        for row in rows:
            key = row[field]
            if not key:
                continue
            if field == "title":
                key = re.sub(r"[^a-z0-9]", "", key.casefold())
            elif "arxiv.org/abs/" in key:
                key = re.sub(r"v[0-9]+$", "", key)
            if key in seen:
                raise ValueError(f"Repeated {field} for {row['name']}. Use multiple topics on one row.")
            seen.add(key)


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


def table_text(value):
    return escape(value, quote=False).replace("|", "&#124;")


def named_paper(row):
    title = escape(row["title"], quote=True).replace("|", "&#124;")
    return f'[{table_text(row["name"])}]({row["paper"]} "{title}")'


def paper_table(rows, lang, *, by_task=False):
    heading = ("System", "系统") if by_task else ("Paper", "论文")
    lines = [f"| {heading[0]} & summary | Resources |" if not lang
             else f"| {heading[1]}与简介 | 发表与资源 |", "| --- | :---: |"]
    for row in rows:
        title = named_paper(row) if by_task else table_text(row["title"])
        summary = table_text(row[("focus", "focus_zh")[lang]])
        source = publication(row)
        if not row["record"] and urlsplit(row["paper"]).hostname == "arxiv.org":
            source = "arXiv " + source
        lines.append(f"| **{title}**<br>{summary} | {source}<br>{badges(row)} |")
    return lines


def chapter_lists(rows, lang):
    top = ("awesome-multimodal-agent", "多模态智能体精选")[lang]
    groups = {key: [] for key in TOPICS}
    for row in rows:
        for key in row["topics"].split():
            groups[key].append(row)
    recent = sum(r["published"] in {"2025", "2026"} for r in rows)
    repos = sum(urlsplit(r["resource"]).hostname == "github.com" for r in rows)
    lines = [(
        f"**{len(rows)} distinct papers** · {recent} with 2025–2026 publication records · {repos} with GitHub repositories",
        f"**{len(rows)} 篇独立论文** · {recent} 篇有 2025–2026 年正式发表或录用记录 · {repos} 篇提供 GitHub 仓库",
    )[lang], ""]
    for heading, short, section in CHAPTERS:
        if isinstance(section, dict):
            keys = [key for topics in section.values() for key in topics]
            headings = section.keys()
        else:
            keys = section
            headings = [TOPICS[key] for key in keys]
        count = len({r["paper"] for key in keys for r in groups[key]})
        unit = ("papers", "篇")[lang]
        links = " · ".join(nav(h[lang]) for h in headings)
        lines += [f"**[{short[lang]}]({anchor(heading[lang])})** · {count} {unit}<br>{links}", ""]
    lines += [(
        "Select a venue for the official record, the document icon for the paper or the GitHub icon for code. "
        "Papers can appear in several chapters. The total counts each paper once.",
        "点击会议或期刊名查看正式记录，点击文档图标读论文，点击 GitHub 图标看代码。跨章节收录的论文只计一次。",
    )[lang], ""]
    for heading, _, section in CHAPTERS:
        lines += ["## " + heading[lang], ""]
        nested = isinstance(section, dict)
        for group, topics in (section.items() if nested else [(None, section)]):
            if nested:
                lines += ["### " + group[lang], "",
                          " · ".join(nav(TOPICS[key][lang]) for key in topics), ""]
            for key in topics:
                papers = groups[key]
                if not papers:
                    raise ValueError(f"No papers assigned to {key}")
                lines += [("#### " if nested else "### ") + TOPICS[key][lang], ""]
                lines += paper_table(sorted(papers, key=paper_order), lang)
                lines += [""]
                if not nested or key == topics[-1]:
                    lines += [f'[{("Back to contents", "返回目录")[lang]} ↑](#{top})', ""]
    return "\n".join(lines).strip()


def paper_order(row):
    year = row["published"] or row["year"]
    # Put confirmed recent publications first, then preprints and foundational work.
    priority = 0 if row["published"] in {"2025", "2026"} else 1
    return priority, -int(year), row["venue"], row["name"].casefold()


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
                ref = f'{named_paper(row)} · {row["year"]}<br>{badges(row)}'
                lines.append(f"| {ref} | {task}<br>*{metric}* |")
        else:
            headings = {r["task"]: TASKS[r["task"]][lang] for r in entries}
            lines += ["## " + names[lang], "", " · ".join(
                f"[{h}](#{h.lower().replace(' ', '-')})" for h in headings.values()
            )]
            for task, heading in headings.items():
                lines += ["", "### " + heading, ""]
                lines += paper_table((r for r in entries if r["task"] == task), lang, by_task=True)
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
    parser.add_argument("--check", action="store_true", help="fail on stale chapter lists or task indexes without writing")
    check = parser.parse_args().check
    systems, benchmarks = load("systems"), load("benchmarks")
    papers = systems + load("papers")
    check_unique(papers)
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
            *((anchor(title[lang]), short[lang]) for title, short, _ in CHAPTERS),
            (index.name, f"{len(systems)} " + ("systems by task", "个系统与方法")[lang]),
            (("#benchmarks", "#评测基准")[lang], f"{len(benchmarks)} " + ("benchmarks", "个评测基准")[lang]),
            ("CONTRIBUTING.md", ("Contribute", "参与贡献")[lang]),
        ]
        links = " · ".join(f'<a href="{url}">{label}</a>' for url, label in stats)
        new = replace_block(text, "counts", f'<p align="center">{links}</p>')
        new = replace_block(new, "papers", chapter_lists(papers, lang))
        new = replace_block(new, "benchmarks", catalogue(benchmarks, lang, True))
        if new != text:
            updates[path] = new
    if check and updates:
        raise SystemExit("Run python3 scripts/update.py to refresh " + ", ".join(p.name for p in updates))
    for path, new in updates.items():
        path.write_text(new, encoding="utf-8")
        print("Updated", path.name)
    print(f"{len(papers)} papers, {len(systems)} annotated systems, {len(benchmarks)} benchmarks")


if __name__ == "__main__":
    main()
