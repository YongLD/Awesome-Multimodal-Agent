# Contributing

You can [open an issue](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new) in English or Chinese. Send a primary source, an official repository or project page if available, and a sentence about the task. For a correction, identify the entry and explain what should change.

## What belongs here

- A **system** uses more than one modality to select an action, ask a question, retrieve evidence or revise an artifact. Related tools and robot policies belong here when their role in the interaction is clear.
- A **benchmark** tests an interactive task or a specific capability an agent needs. State what is evaluated and how success is measured.
- Use the authors' implementation for a system's `resource` link. If the repository only announces a future release, link the project page or leave the field empty. For benchmarks, link the evaluation repository or dataset.

## Organizing papers by chapter

Add a paper once to [papers.csv](data/papers.csv). For a system in the task index, use [systems.csv](data/systems.csv) instead. Both files feed the homepage. To include an existing paper in another chapter, add a space-separated key to its `topics` field. For example, `memory information` places a long-video memory paper under both Memory and Information Environments.

| Chapter | Topic keys |
| --- | --- |
| Methods · Perception | `fusion` · `spatial` · `active` |
| Methods · Reasoning and Memory | `memory` · `reasoning` |
| Methods · Planning and Execution | `planning` · `grounding` · `policy` |
| Methods · Verification and Adaptation | `verification` · `learning` · `human` (collaborative feedback) |
| Modalities and Environments | `information` · `software` · `simulated` · `physical` · `cross` |
| Emerging Technologies | `perception-models` · `world` · `streaming` · `collaboration` · `harness` · `improvement` |

Use the full title and an HTTPS link to the paper. The `year` field refers to the first arXiv version or the linked publication. Supply all three fields below when a publication or acceptance record is available. Otherwise leave them empty.

| Field | What to enter |
| --- | --- |
| `venue` | Conference or journal abbreviation, including the track where relevant, such as ACL Findings |
| `published` | Year of the conference or journal publication |
| `record` | Official conference listing, proceedings entry or journal DOI |

## Sending a pull request

1. Update a paper or system as described above. Benchmark entries go in [benchmarks.csv](data/benchmarks.csv). A paper can introduce both an agent and a benchmark.
2. For each paper, describe one specific method or evaluation in a single sentence in both English (`focus`) and Simplified Chinese (`focus_zh`). For systems and benchmarks, reuse an existing domain and task. Include metrics for benchmarks. If you need help translating, an issue in either language is enough.
3. From the repository root, regenerate the lists with Python 3.9 or newer. The script uses the standard library and runs offline.

   ```sh
   python3 scripts/update.py
   python3 scripts/update.py --check
   ```

4. Open the paper, publication and resource links. Include the updated CSV and any changed English and Chinese README and SYSTEMS files in the pull request. The script checks structure and consistency. It does not test remote links.

The introductions, toolkits and surveys live directly in [English](README.md) and [简体中文](README.zh-CN.md). Edit those sections in both files. The blocks between matching HTML comments are generated.

## 中文说明

欢迎直接用中文[提交建议](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new)。请附上论文和官方资源链接。推荐系统时说明它如何根据观察选择行动，推荐基准时说明评测任务和指标。

普通论文请录入 [papers.csv](data/papers.csv)，按任务索引的系统请录入 [systems.csv](data/systems.csv)，基准请录入 [benchmarks.csv](data/benchmarks.csv)。同一篇论文只需录入一次。请在 `focus` 和 `focus_zh` 中各用一句话说明论文的具体方法或评测内容，分别填写英文和简体中文。需要跨章节展示时，在 `topics` 中用空格分隔上表中的分类，例如 `memory information`。有正式录用或发表记录时，请同时填写会议或期刊名、正式年份和官方记录。若作者尚未发布实现，可附项目主页或留空。

提交拉取请求时，请修改对应 CSV，运行上面的两条命令，并一并提交有改动的中英文 README 和 SYSTEMS 文件。
