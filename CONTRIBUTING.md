# Contributing

You can [open an issue](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new) in English or Chinese. Send a primary source, an official repository or project page if available, and a sentence about the task. For a correction, identify the entry and explain what should change.

## What belongs here

- A **system** uses more than one modality to select an action, ask a question, retrieve evidence or revise an artifact. Related tools and robot policies belong here when their role in the interaction is clear.
- A **benchmark** tests an interactive task or a specific capability an agent needs. State what is evaluated and how success is measured.
- Prefer the authors' resources. A project page with examples is useful even when code is unavailable. Leave the resource field empty if the only source is the paper.

## Sending a pull request

1. Add one row to [systems.csv](data/systems.csv) or [benchmarks.csv](data/benchmarks.csv). Reuse an existing domain and task. Check the paper URL for duplicates within that file. A paper can introduce both a system and a benchmark.
2. Use the full paper title, a stable HTTPS link and the year of the first arXiv version or the linked proceedings. Describe one concrete behavior in English and Simplified Chinese. Use the metric fields for benchmarks. If you need help translating, an issue in either language is enough.
3. From the repository root, regenerate the lists with Python 3.9 or newer. The script uses the standard library and runs offline.

   ```sh
   python3 scripts/update.py
   python3 scripts/update.py --check
   ```

4. Open the paper and resource links, then include the updated CSV and both READMEs in the pull request. The script checks structure and consistency. It does not test remote links.

The introductions, toolkits and surveys live directly in [English](README.md) and [简体中文](README.zh-CN.md). Edit those sections in both files. The blocks between matching HTML comments are generated.

## 中文说明

欢迎直接用中文[提交建议](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new)。请附上论文和官方资源链接。推荐系统时说明它如何根据观察选择行动，推荐基准时说明评测任务和指标。提交拉取请求时，请修改对应 CSV，运行上面的两条命令，并一并提交中英文 README。
