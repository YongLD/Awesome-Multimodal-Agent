# Contributing

You can [open an issue](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new) in English or Chinese. Send a primary source, an official repository or project page if available, and a sentence about the task. For a correction, identify the entry and explain what should change.

## What belongs here

- A **system** uses more than one modality to select an action, ask a question, retrieve evidence or revise an artifact. Related tools and robot policies belong here when their role in the interaction is clear.
- A **benchmark** tests an interactive task or a specific capability an agent needs. State what is evaluated and how success is measured.
- Use the authors' implementation for a system's `resource` link. If the repository only announces a future release, link the project page or leave the field empty. For benchmarks, link the evaluation repository or dataset.

## Selecting papers for the homepage

The task index includes preprints and earlier work. To also feature a system on the homepage, fill in all four publication fields in [systems.csv](data/systems.csv). Otherwise, leave all four empty.

| Field | What to enter |
| --- | --- |
| `venue` | Conference or journal abbreviation, such as CVPR or TPAMI |
| `published` | Year of the conference or journal publication, 2025 or 2026. The first preprint may be older. |
| `record` | Official conference listing, proceedings entry or journal DOI confirming the publication |
| `stage` | The main contribution of the paper, one of `perception`, `reasoning`, `feedback` or `evolution` |

Use `feedback` for an agent that checks and corrects an action within a task. Use `evolution` when experience changes the agent's memory, skills or policy for later tasks.

## Sending a pull request

1. Add one row to [systems.csv](data/systems.csv) or [benchmarks.csv](data/benchmarks.csv). Reuse an existing domain and task. Check the paper URL for duplicates within that file. A paper can introduce both a system and a benchmark.
2. Use the full paper title, a stable HTTPS link and the year of the first arXiv version or the linked proceedings. Describe one concrete behavior in English and Simplified Chinese. Use the metric fields for benchmarks. If you need help translating, an issue in either language is enough.
3. From the repository root, regenerate the lists with Python 3.9 or newer. The script uses the standard library and runs offline.

   ```sh
   python3 scripts/update.py
   python3 scripts/update.py --check
   ```

4. Open the paper, publication and resource links. Include the updated CSV and any changed English and Chinese README and SYSTEMS files in the pull request. The script checks structure and consistency. It does not test remote links.

The introductions, toolkits and surveys live directly in [English](README.md) and [简体中文](README.zh-CN.md). Edit those sections in both files. The blocks between matching HTML comments are generated.

## 中文说明

欢迎直接用中文[提交建议](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new)。请附上论文和官方资源链接。推荐系统时说明它如何根据观察选择行动，推荐基准时说明评测任务和指标。

任务索引可以收录预印本和早期工作。推荐首页精选论文时，请补全会议或期刊名、正式年份、官方录用或发表记录，以及最能体现论文贡献的阶段。根据结果修正当前行动归入「环境反馈」，把经验用于后续任务归入「智能体进化」。若作者尚未发布实现，可附项目主页或留空。

提交拉取请求时，请修改对应 CSV，运行上面的两条命令，并一并提交有改动的中英文 README 和 SYSTEMS 文件。
