<h1 align="center">多模态智能体精选</h1>

<!-- counts -->

<p align="center"><a href="README.md">English</a> · <a href="SYSTEMS.zh-CN.md">147 个系统与方法</a> · <a href="#评测基准">45 个评测基准</a> · <a href="#开发工具">开发工具</a> · <a href="#综述">综述</a> · <a href="CONTRIBUTING.md">参与贡献</a></p>

<!-- /counts -->

<p align="center">
  <img src="assets/readme/loop-zh.svg" width="100%" alt="多模态感知 → 智能体推理 → 执行动作并获得环境反馈 → 智能体进化。积累的经验用于下一轮交互。">
</p>

多模态智能体从图像、声音和语言中获取线索，通过推理选择并执行动作。环境反馈帮助它在当前任务中纠正错误。当这些经验被写入记忆、提炼为技能或用于更新策略时，智能体就能在后续任务中持续进化。

## 2025–2026 年会议与期刊论文

[多模态感知](#多模态感知) · [智能体推理](#智能体推理) · [环境反馈](#环境反馈) · [智能体进化](#智能体进化)

<!-- papers -->

精选 **63 篇论文**，其中 **58 篇**附有 GitHub 仓库。点击会议或期刊名可查看正式记录。

### 多模态感知

智能体还缺什么信息？它可以放大图表局部、回看一段视频，或结合声音定位事件。

| 论文 | 发表与资源 |
| --- | :---: |
| **AVA-VLA**: Improving Vision-Language-Action models with Active Visual Attention | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/38800)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2511.18960)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/LiAuto-DSR/AVA-VLA) |
| **HAVEN**<br>Hierarchical Long Video Understanding with Audiovisual Entity Cohesion and Agentic Search | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/39401)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2601.13719) |
| **HSGM**<br>Bridging the 2D-3D Gap: A Hierarchical Semantic-Geometric Map for Vision Language Navigation | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/39607)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2606.00095)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Teacher-Tom/HSGM_public) |
| **MemDreamer**: Decoupling Perception and Reasoning for Long Video Understanding via Agentic Hierarchical Graph Memory | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.270/)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2606.07512)&nbsp;[![Project](assets/readme/project.svg)](https://aim-uofa.github.io/MemDreamer/) |
| **InSight-o3**: Empowering Multimodal Foundation Models with Generalized Visual Search | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d194e6b365e2cca61170445f25412122-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d194e6b365e2cca61170445f25412122-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/m-Just/InSight-o3) |
| **MedVR**: Annotation-Free Medical Visual Reasoning via Agentic Reinforcement Learning | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c7f3c067c55ed888c1a5e1be77f3faa7-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c7f3c067c55ed888c1a5e1be77f3faa7-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/alibaba-damo-academy/MedVR) |
| **Vision-DeepResearch**: Incentivizing DeepResearch Capability in Multimodal Large Language Models | [ICML 2026](https://icml.cc/virtual/2026/poster/66607)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2601.22060)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Osilly/Vision-DeepResearch) |
| **Eyegent**: Visual Attention Orchestration on Concepts | [IJCV 2026](https://doi.org/10.1007/s11263-026-03042-4)<br>[![Paper](assets/readme/paper.svg)](https://doi.org/10.1007/s11263-026-03042-4)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/phuselab/Eyegent) |
| **LENS**<br>Robust Reasoning Segmentation for Open-World MLLMs without Catastrophic Forgetting | [IJCV 2026](https://doi.org/10.1007/s11263-026-03118-1)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2510.16785)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/HKUST-LongGroup/LENS) |
| **OpenSearch-VL**: An Open Recipe for Frontier Multimodal Search Agents | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152165)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2605.05185)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/shawn0728/OpenSearch-VL) |
| **VideoSleuth**: A Narrative-Centric Agentic System based on Video-Audio Native MLLM for Long-Form Video Understanding | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149002)<br>[![Paper](assets/readme/paper.svg)](https://openreview.net/forum?id=tZ1fHngtVB)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/SoftEgLi/VideoSleuth) |
| **FaST**<br>Visual Agents as Fast and Slow Thinkers | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/14fb70b97c70d5cc5445cd2d5bf818db-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2025/hash/14fb70b97c70d5cc5445cd2d5bf818db-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/GuangyanS/Sys2-LLaVA) |
| **ReFocus**: Visual Editing as a Chain of Thought for Structured Image Understanding | [ICML 2025](https://proceedings.mlr.press/v267/fu25d.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v267/fu25d.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/zeyofu/ReFocus_Code) |
| **Deep Video Discovery**: Agentic Search with Tool Use for Long-form Video Understanding | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/116039)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2505.18079)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/microsoft/DeepVideoDiscovery) |
| **GUI-Actor**: Coordinate-Free Visual Grounding for GUI Agents | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/16130af940e9dabb43c726119bd3b42e-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/16130af940e9dabb43c726119bd3b42e-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/microsoft/GUI-Actor) |

### 智能体推理

下一步该怎么做？智能体结合观察与记忆，选择工具、规划路线或生成动作。

| 论文 | 发表与资源 |
| --- | :---: |
| **HIM-Agent**<br>PersonalAlign: Hierarchical Implicit Intent Alignment for Personalized GUI Agent with Long-Term User-Centric Records | [ACL 2026](https://aclanthology.org/2026.acl-long.1669/)<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2026.acl-long.1669/)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/iLearn-Lab/ACL26-PersonalAlign) |
| **ACoT-VLA**: Action Chain-of-Thought for Vision-Language-Action Models | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/39289)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2601.11404)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/AgibotTech/ACoT-VLA) |
| **FantasyVLN**: Unified Multimodal Chain-of-Thought Reasoning for Vision-and-Language Navigation | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/38812)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2601.13976)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Fantasy-AMAP/fantasy-vln) |
| **ORCA**: Orchestrated Reasoning with Collaborative Agents for Document Visual Question Answering | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/37084)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.02438)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/AymenLass/ORCA) |
| **RoboAgent**: Chaining Basic Capabilities for Embodied Task Planning | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/39291)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2604.07774)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/woyut/RoboAgent_CVPR26) |
| **AgentVLN**: Towards Agentic Vision-and-Language Navigation | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3693)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.17670)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Allenxinn/AgentVLN) |
| **CiQi-Agent**: Aligning Vision, Tools and Aesthetics in Multimodal Agent for Cultural Reasoning on Chinese Porcelains | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5941)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.28474)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/SII-Monument-Valley/CiQi-Agent) |
| **CoAct-1**: Computer-using Multi-Agent System with Coding Actions | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007725)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2508.03923)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/SalesforceAIResearch/CoAct-1) |
| **MemoryVLA**: Perceptual-Cognitive Memory in Vision-Language-Action Models for Robotic Manipulation | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011504)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1fa3d6ccbcd15f7285fee666b2bd57be-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/shihao1895/MemoryVLA) |
| **WebWatcher**: Breaking New Frontiers of Vision-Language Deep Research Agent | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011178)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2508.05748)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebWatcher) |
| **AutoTool**<br>Are Tools Always Beneficial? Learning to Invoke Tools Adaptively for Dual-Mode Multimodal LLM Reasoning | [ICML 2026](https://proceedings.mlr.press/v306/ma26ay.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v306/ma26ay.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/MQinghe/AutoTool) |
| **MM-DeepResearch**: A Simple and Effective Multimodal Agentic Search Baseline | [ICML 2026](https://icml.cc/virtual/2026/poster/63393)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.01050)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/HJYao00/MM-DeepResearch) |
| **VSearcher**: Long-Horizon Multimodal Search Agent via Reinforcement Learning | [NeurIPS 2026](https://neurips.cc/virtual/2026/loc/sydney/poster/149459)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.02795)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Ruiyang-061X/VSearcher) |
| **CoNav**: Collaborative Cross-Modal Reasoning for Embodied Navigation | [TPAMI 2026](https://doi.org/10.1109/TPAMI.2026.3711981)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2505.16663)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/oceanhao/CoNav) |
| **CoTS**<br>Collaborative Tree Search for Enhancing Embodied Multi-Agent Collaboration | [CVPR 2025](https://cvpr.thecvf.com/virtual/2025/poster/32902)<br>[![Paper](assets/readme/paper.svg)](https://openaccess.thecvf.com/content/CVPR2025/papers/Zu_Collaborative_Tree_Search_for_Enhancing_Embodied_Multi-Agent_Collaboration_CVPR_2025_paper.pdf)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/lz-zu/CoTS) |
| **Aguvis**: Unified Pure Vision Agents for Autonomous GUI Interaction | [ICML 2025](https://proceedings.mlr.press/v267/xu25ae.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v267/xu25ae.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/xlang-ai/aguvis) |
| **MedRAX**: Medical Reasoning Agent for Chest X-ray | [ICML 2025](https://proceedings.mlr.press/v267/fallahpour25a.html)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2502.02673)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/bowang-lab/MedRAX) |
| **JarvisArt**: Liberating Human Artistic Creativity via an Intelligent Photo Retouching Agent | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ac4365b98bc242acd5ab974a05c68a8-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ac4365b98bc242acd5ab974a05c68a8-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/LYL1015/JarvisArt) |
| **OpenVLA-OFT**<br>Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success | [RSS 2025](https://roboticsproceedings.org/rss21/p017.html)<br>[![Paper](assets/readme/paper.svg)](https://roboticsproceedings.org/rss21/p017.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/moojink/openvla-oft) |
| **NavCoT**: Boosting LLM-Based Vision-and-Language Navigation via Learning Disentangled Reasoning | [TPAMI 2025](https://doi.org/10.1109/TPAMI.2025.3554559)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2403.07376)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/expectorlin/NavCoT) |

### 环境反馈

行动是否奏效？智能体从屏幕变化、相机新画面或工具返回结果中发现偏差，及时调整行动。

| 论文 | 发表与资源 |
| --- | :---: |
| **FLARE**: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/39855)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2608.26645) |
| **Symphony**: A Cognitively-Inspired Multi-Agent System for Long-Video Understanding | [CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/37094)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.17307)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Haiyang0226/Symphony) |
| **RoboClaw**: An Agentic Framework for Scalable Long-Horizon Robotic Tasks | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5252)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.11558)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/RoboClaw-Robotics/RoboClaw) |
| **PixelCraft**: A Multi-Agent system for High-Fidelity Visual Reasoning on Structured Images | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7d90c28e7820709792d969211815a2b3-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7d90c28e7820709792d969211815a2b3-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/microsoft/PixelCraft) |
| **PaperBanana**: Automating Academic Illustration for AI Scientists | [ICML 2026](https://icml.cc/virtual/2026/poster/65206)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2601.23265)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/dwzhu-pku/PaperBanana) |
| **PhotoAgent**: Exploratory Visual Aesthetic Planning with Large Vision Models | [ICML 2026](https://proceedings.mlr.press/v306/yao26r.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v306/yao26r.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/mdyao/PhotoAgent) |
| **SCPE**<br>Taming I2V models for Image HOI Editing: A Cognitive Benchmark and Agentic Self-Correcting Framework | [ICML 2026](https://proceedings.mlr.press/v306/gao26e.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v306/gao26e.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/oceanflowlab/HOI-Edit) |
| **ProCompNav**: Proactive Instance Navigation with Comparative Judgment for Ambiguous User Queries | [NeurIPS 2026](https://neurips.cc/virtual/2026/loc/sydney/oral/153424)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2605.06223)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/ml-postech/ProCompNav) |
| **VideoTreeSearch**<br>Searching Videos as Trees: Self-Correcting Agents for Grounded Long Video QA | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149784)<br>[![Paper](assets/readme/paper.svg)](https://openreview.net/forum?id=nK3rqD3vLo)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/CeeZh/VTS) |
| **AgentChord**<br>From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation | [RSS 2026](https://roboticsproceedings.org/rss22/p180.html)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2605.11951)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/EDEM-AI/AgentChord) |
| **Multi-robot manipulation (He et al.)**<br>A Closed-Loop Multi-Agent Framework for Robust Multi-Robot Manipulation | [RSS 2026](https://roboticsproceedings.org/rss22/p036.html)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2607.06990) |
| **OmniManip**: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints | [CVPR 2025](https://cvpr.thecvf.com/virtual/2025/poster/33901)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2501.03841)&nbsp;[![Project](assets/readme/project.svg)](https://omnimanip.github.io/) |
| **DocAgent**: An Agentic Framework for Multi-Modal Long-Context Document Understanding | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.893/)<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2025.emnlp-main.893/)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/lisun-ai/DocAgent) |
| **ViDoRAG**: Visual Document Retrieval-Augmented Generation via Dynamic Iterative Reasoning Agents | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.464/)<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2025.emnlp-main.464/)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Alibaba-NLP/ViDoRAG) |
| **CREA**: A Collaborative Multi-Agent Framework for Creative Image Editing and Generation | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fa41e9d5dfcc97cd9eed99f001aa28e5-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fa41e9d5dfcc97cd9eed99f001aa28e5-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/ConnorDunlop/CREA) |
| **MobileUse**: A Hierarchical Reflection-Driven GUI Agent for Autonomous Mobile Operation | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3994410d63ec68ce9a66011a34c9a2c4-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3994410d63ec68ce9a66011a34c9a2c4-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/MadeAgents/mobile-use) |

### 智能体进化

什么经验能留给下一次任务？智能体可以提炼可复用的策略、修订记忆，或用验证过的轨迹继续训练。

| 论文 | 发表与资源 |
| --- | :---: |
| **BEPA**<br>From Off-Policy to On-Policy: Enhancing GUI Agents via Bi-level Expert-to-Policy Assimilation | [ACL 2026](https://aclanthology.org/2026.acl-long.1082/)<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2026.acl-long.1082/)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/LEON-gittech/Verl_GUI) |
| **MAGNET**: Towards Adaptive GUI Agents with Memory-Driven Knowledge Evolution | [ACL 2026](https://aclanthology.org/2026.acl-long.1299/)<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2026.acl-long.1299/)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/sunlibo2390/MAGNET) |
| **M³E**: Continual Vision-and-Language Navigation via Mixture of Macro and Micro Experts | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007347)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a92e9165b22d4456fc6d87236e04c266-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/YongliangJiang/M3E-Code) |
| **VTool-R1**: VLMs Learn to Think with Images via Reinforcement Learning on Multimodal Tool Use | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7e6f445a74cdb71931aac64f1e3f49c9-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7e6f445a74cdb71931aac64f1e3f49c9-Abstract-Conference.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/VTOOL-R1/vtool-r1) |
| **WALT**: Web Agents that Learn Tools | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008481)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2510.01524)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/SalesforceAIResearch/WALT) |
| **EAM**<br>Executable Agentic Memory for GUI Agent | [ICML 2026](https://icml.cc/virtual/2026/poster/65931)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2605.12294)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/ZeruiQin/EAM) |
| **SE-GA**: Memory-Augmented Self-Evolution for GUI Agents | [ICML 2026](https://icml.cc/virtual/2026/poster/65853)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2605.16883)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/jinshilong-dev/SE-GA) |
| **EvoMM**: Reinforced Self-Evolving Multimodal Agentic Memory | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148706)<br>[![Paper](assets/readme/paper.svg)](https://openreview.net/forum?id=vfFhl0Fozp)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/VincentZhao2002/EvoMM) |
| **MineEvolve**: Self-Evolution with Accumulated Knowledge for Long-Horizon Embodied Minecraft Agents | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155208)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.13131)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/xzw-ustc/MC-MineEvolve) |
| **OpenWebVoyager**: Building Multimodal Web Agents via Iterative Real-World Exploration, Feedback and Optimization | [ACL 2025](https://aclanthology.org/2025.acl-long.1336/)<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2025.acl-long.1336/)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/MinorJerry/OpenWebVoyager) |
| **NavMorph**: A Self-Evolving World Model for Vision-and-Language Navigation in Continuous Environments | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2579)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2506.23468)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Feliciaxyao/NavMorph) |
| **Agent S**: An Open Agentic Framework that Uses Computers Like a Human | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/394c7c30ea87b5c3521b4d9e9d419071-Abstract-Conference.html)<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2410.08164)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/simular-ai/Agent-S) |

<!-- /papers -->

**按应用查找全部系统与方法** · [信息获取](SYSTEMS.zh-CN.md#信息获取) · [软件操作](SYSTEMS.zh-CN.md#软件操作) · [具身行动](SYSTEMS.zh-CN.md#具身行动) · [CSV](data/systems.csv)

## 评测基准

选基准时，先看它如何判断成功。[ScreenSpot](https://arxiv.org/abs/2401.10935) 检查点击位置，[AndroidControl](https://arxiv.org/abs/2406.03679) 检查下一步动作，[AndroidWorld](https://arxiv.org/abs/2405.14573) 检查任务结束时的应用状态。导航任务中的 **SPL** 指按路径长度加权的成功率。

<!-- benchmarks -->

### 信息获取基准

| 基准 | 任务与指标 |
| --- | --- |
| [BrowseComp-V³](https://arxiv.org/abs/2602.12876 "BrowseComp-V³: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2602.12876)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Halcyon-Zhang/BrowseComp-V3) | 跨网页整合图文证据并回答问题<br>*答案准确率、子目标得分* |
| [CruxSearch](https://arxiv.org/abs/2612.02042 "CruxSearch: Benchmarking Reasoning-Intensive Multimodal Agentic Search") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2612.02042)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/cruxsearch/CruxSearch) | 通过网络检索辨别相互矛盾的视觉线索<br>*答案准确率* |
| [BrowseComp-VL](https://arxiv.org/abs/2508.05748 "WebWatcher: Breaking New Frontier of Vision-Language Deep Research Agent") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2508.05748)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebWatcher) | 跨网站追查图片和文字线索，找出答案<br>*答案准确率* |
| [MMSearch-Plus](https://arxiv.org/abs/2508.21475 "MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2508.21475)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/mmsearch-plus/MMSearch-Plus) | 追踪图像中的细微线索并核实其网络来源<br>*答案准确率* |
| [MMSearch](https://arxiv.org/abs/2409.12959 "MMSearch: Benchmarking the Potential of Large Models as Multi-modal Search Engines") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2409.12959)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/CaraJ7/MMSearch) | 改写检索词、重排搜索结果并总结发现<br>*加权任务得分* |
| [EgoBench](https://arxiv.org/abs/2605.27820 "EgoBench: An Interactive Egocentric Multimodal Benchmark for Tool-Using Agents") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2605.27820)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Wind-Flipped/EgoBench) | 结合第一视角视频、工具和用户反馈完成请求<br>*联合成功率* |
| [LVBench](https://arxiv.org/abs/2406.08035 "LVBench: An Extreme Long Video Understanding Benchmark") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2406.08035)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/zai-org/LVBench) | 从小时级长视频中查找细节并关联前后事件<br>*答案准确率* |
| [Video-MME](https://arxiv.org/abs/2405.21075 "Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2405.21075)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/MME-Benchmarks/Video-MME) | 回答有关短视频、中长视频和长视频的问题<br>*答案准确率* |
| [MKA](https://arxiv.org/abs/2611.25228 "MKA: Evaluating Multimodal Knowledge Agents on end-to-end professional tasks") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2611.25228)&nbsp;[![Data](assets/readme/data.svg)](https://huggingface.co/datasets/google/multimodal-knowledge-agent) | 根据图纸、地图等视觉资料制作表格或报告<br>*要求满足率（加权）* |
| [Omni-Workspace](https://arxiv.org/abs/2611.19202 "Omni-Workspace: Benchmarking Omni-Modal AI Assistants on Multimodal Workspace Tasks") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2611.19202) | 整合工作区文件和外部资料，按要求生成目标文件<br>*任务得分* |
| [AgentVista](https://arxiv.org/abs/2602.23166 "AgentVista: Evaluating Multimodal Agents in Ultra-Challenging Realistic Visual Scenarios") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2602.23166)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/hkust-nlp/AgentVista) | 借助工具解答涉及真实场景细节的视觉问题<br>*答案准确率* |
| [MMDeepResearch-Bench](https://arxiv.org/abs/2601.12346 "MMDeepResearch-Bench: A Benchmark for Multimodal Deep Research Agents") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2601.12346)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/AIoT-MLSys-Lab/MMDeepResearch-Bench) | 撰写研究报告并为图文论据标注来源<br>*报告质量* |
| [M³-Bench](https://arxiv.org/abs/2511.17729 "M³-Bench: Multi-Modal, Multi-Hop, Multi-Threaded Tool-Using MLLM Agent Benchmark") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2511.17729)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/EtaYang10th/Open-M3-Bench) | 在多分支多模态任务中跨工具传递中间结果<br>*任务完成率* |
| [COMMA](https://arxiv.org/abs/2410.07553 "COMMA: A Communicative Multimodal Multi-Agent Benchmark") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2410.07553)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/tossowski/COMMA) | 与掌握不同信息的伙伴交换线索，共同解谜<br>*解题成功率* |
| [GAIA](https://arxiv.org/abs/2311.12983 "GAIA: a benchmark for General AI Assistants") · 2023<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2311.12983)&nbsp;[![Data](assets/readme/data.svg)](https://huggingface.co/datasets/gaia-benchmark/GAIA) | 通过浏览网页、查阅文件和调用工具回答实际问题<br>*答案准确率* |
| [Audio2Tool](https://arxiv.org/abs/2604.22821 "Audio2Tool: Speak, Call, Act -- A Dataset for Benchmarking Speech Tool Use") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2604.22821)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/audio2tool/Audio2Tool) | 根据口头请求选择工具并生成调用参数<br>*工具选择准确率、参数 F1* |

[返回顶部 ↑](#多模态智能体精选)

### 软件操作基准

| 基准 | 任务与指标 |
| --- | --- |
| [Online-Mind2Web](https://arxiv.org/abs/2504.01382 "An Illusion of Progress? Assessing the Current State of Web Agents") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2504.01382)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/OSU-NLP-Group/Online-Mind2Web) | 在实际运行的网站上完成用户请求<br>*任务成功率* |
| [VisualWebArena](https://arxiv.org/abs/2401.13649 "VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2401.13649)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/web-arena-x/visualwebarena) | 依据视觉线索购物、浏览分类信息或参与论坛互动<br>*任务成功率* |
| [WorkArena](https://arxiv.org/abs/2403.07718 "WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2403.07718)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/ServiceNow/WorkArena) | 在 ServiceNow 中查记录、填表单和检索知识库<br>*任务成功率* |
| [WorkArena++](https://arxiv.org/abs/2407.05291 "WorkArena++: Towards Compositional Planning and Reasoning-based Common Knowledge Work Tasks") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2407.05291)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/ServiceNow/WorkArena) | 在 ServiceNow 中规划并串联多项办公任务<br>*任务成功率* |
| [WebArena](https://arxiv.org/abs/2307.13854 "WebArena: A Realistic Web Environment for Building Autonomous Agents") · 2023<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2307.13854)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/web-arena-x/webarena) | 在本地搭建的仿真网站上完成日常操作<br>*任务成功率* |
| [OSWorld 2.0](https://arxiv.org/abs/2606.29537 "OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2606.29537)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/xlang-ai/OSWorld-V2) | 根据应用状态变化完成长流程桌面任务<br>*完整任务成功率、部分得分* |
| [ScienceBoard](https://arxiv.org/abs/2505.19897 "ScienceBoard: Evaluating Multimodal Autonomous Agents in Realistic Scientific Workflows") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2505.19897)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/OS-Copilot/ScienceBoard) | 使用专业桌面软件完成科研任务<br>*任务成功率* |
| [CRAB](https://arxiv.org/abs/2407.01511 "CRAB: Cross-environment Agent Benchmark for Multimodal Language Model Agents") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2407.01511)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/camel-ai/crab) | 协调 Android 手机与 Ubuntu 桌面上的操作<br>*子任务完成比例* |
| [OSWorld](https://arxiv.org/abs/2404.07972 "OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2404.07972)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/xlang-ai/OSWorld) | 在真实操作系统中使用桌面应用并管理文件<br>*任务成功率* |
| [Windows Agent Arena](https://arxiv.org/abs/2409.08264 "Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2409.08264)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/microsoft/WindowsAgentArena) | 使用 Windows 应用完成桌面操作<br>*任务成功率* |
| [AndroidControl](https://arxiv.org/abs/2406.03679 "On the Effects of Data Scale on UI Control Agents") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2406.03679)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/google-research/google-research/tree/master/android_control) | 根据截图和指令预测下一步 Android 操作<br>*单步准确率* |
| [AndroidWorld](https://arxiv.org/abs/2405.14573 "AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2405.14573)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/google-research/android_world) | 在随机初始条件下完成 Android 应用内任务<br>*任务成功率* |
| [ScreenSpot-Pro](https://arxiv.org/abs/2504.07981 "ScreenSpot-Pro: GUI Grounding for Professional High-Resolution Computer Use") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2504.07981)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding) | 在高分辨率专业软件截图中定位微小控件<br>*点击准确率* |
| [ScreenSpot](https://arxiv.org/abs/2401.10935 "SeeClick: Harnessing GUI Grounding for Advanced Visual GUI Agents") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2401.10935)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/njucckevin/SeeClick) | 在手机、桌面或浏览器截图中定位指定控件<br>*点击准确率* |
| [PSBench](https://proceedings.mlr.press/v306/zhang26x.html "PSBench: Editing Image via GUI Agents in Photoshop") · 2026<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v306/zhang26x.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/zyn1216/PSBench) | 通过 Photoshop 菜单、图层和滤镜编辑图像<br>*分项评分* |
| [SciVisAgentBench](https://arxiv.org/abs/2603.29139 "SciVisAgentBench: A Benchmark for Evaluating Scientific Data Analysis and Visualization Agents") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2603.29139)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/KuangshiAi/SciVisAgentBench) | 使用软件工具分析科学数据并生成可视化图表<br>*任务得分* |

[返回顶部 ↑](#多模态智能体精选)

### 具身行动基准

| 基准 | 任务与指标 |
| --- | --- |
| [ObjectNav (HM3D)](https://arxiv.org/abs/2210.05633 "Habitat-Matterport 3D Semantics Dataset") · 2022<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2210.05633)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/facebookresearch/habitat-lab) | 在扫描重建的室内场景中寻找指定类别的物体<br>*成功率、SPL* |
| [R2R-CE](https://arxiv.org/abs/2004.02857 "Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments") · 2020<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2004.02857)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/jacobkrantz/VLN-CE) | 在连续空间中按路线指令逐步移动<br>*成功率、SPL* |
| [SoundSpaces](https://arxiv.org/abs/1912.11474 "SoundSpaces: Audio-Visual Navigation in 3D Environments") · 2019<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/1912.11474)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/facebookresearch/sound-spaces) | 结合视觉和听觉线索寻找声源<br>*SPL* |
| [Room-to-Room](https://arxiv.org/abs/1711.07280 "Vision-and-Language Navigation: Interpreting visually-grounded navigation instructions in real environments") · 2017<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/1711.07280)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/peteanderson80/Matterport3DSimulator) | 按自然语言指令在室内全景视点间导航<br>*导航成功率* |
| [EmbodiedBench](https://arxiv.org/abs/2502.09560 "EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2502.09560)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/EmbodiedBench/EmbodiedBench) | 依据视觉观察规划家务、导航并操作物体<br>*任务成功率* |
| [BEHAVIOR-1K](https://proceedings.mlr.press/v205/li23a.html "BEHAVIOR-1K: A Benchmark for Embodied AI with 1,000 Everyday Activities and Realistic Simulation") · 2023<br>[![Paper](assets/readme/paper.svg)](https://proceedings.mlr.press/v205/li23a.html)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/StanfordVL/BEHAVIOR-1K) | 在仿真环境中完成烹饪、清洁等日常活动<br>*任务得分* |
| [ALFRED](https://arxiv.org/abs/1912.01734 "ALFRED: A Benchmark for Interpreting Grounded Instructions for Everyday Tasks") · 2019<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/1912.01734)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/askforalfred/alfred) | 按照家务指令在各房间之间移动并改变物体状态<br>*任务成功率、目标条件满足率* |
| [RoboDojo](https://arxiv.org/abs/2607.04434 "RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies") · 2026<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2607.04434)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/RoboDojo-Benchmark/RoboDojo) | 在仿真环境和真实机器人上执行操作任务<br>*平均进度得分、任务成功率* |
| [RoboTwin 2.0](https://arxiv.org/abs/2506.18088 "RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robot") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2506.18088)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/RoboTwin-Platform/RoboTwin) | 在不同视觉条件和空间布局下协调双臂操作<br>*任务成功率* |
| [RoboCasa](https://arxiv.org/abs/2406.02523 "RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots") · 2024<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2406.02523)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/robocasa/robocasa) | 在模拟厨房中使用电器并操作物品<br>*任务成功率* |
| [LIBERO](https://arxiv.org/abs/2306.03310 "LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning") · 2023<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2306.03310)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/Lifelong-Robot-Learning/LIBERO) | 将操作技能迁移至不同物体、布局和任务目标<br>*任务成功率* |
| [CoEmbod](https://aclanthology.org/2026.emnlp-main.2247/ "CoEmbod: A Long-Horizon Benchmark for Multi-Agent Embodied Cooperation with Diverse Inter-Agent Dependencies") · 2026<br>[![Paper](assets/readme/paper.svg)](https://aclanthology.org/2026.emnlp-main.2247/) | 在有限步数内让两台机器人分工完成相互依赖的家务<br>*预算约束下的协作得分* |
| [RoboFactory](https://arxiv.org/abs/2503.16408 "RoboFactory: Exploring Embodied Agent Collaboration with Compositional Constraints") · 2025<br>[![Paper](assets/readme/paper.svg)](https://arxiv.org/abs/2503.16408)&nbsp;[![GitHub](assets/readme/github.svg)](https://github.com/MARS-EAI/RoboFactory) | 在共同的物理约束下协调多条机械臂<br>*任务成功率* |

[返回顶部 ↑](#多模态智能体精选)

<!-- /benchmarks -->

## 开发工具

- [BrowserGym](https://github.com/ServiceNow/BrowserGym) 提供统一接口，方便在多个网页基准上运行浏览器智能体。
- [AI2-THOR](https://github.com/allenai/ai2thor) 提供可交互的室内仿真场景，智能体可以在其中移动、开抽屉、操作家电。
- [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) 支持在导航、物体重排等任务中训练和评测具身智能体。
- [LeRobot](https://github.com/huggingface/lerobot) 支持采集演示数据、训练机器人策略并部署到硬件。

## 综述

- **交互机制** · [Agent AI: Surveying the Horizons of Multimodal Interaction](https://arxiv.org/abs/2401.03568)（2024）

- **智能体设计** · [A Survey on Agentic Multimodal Large Language Models](https://arxiv.org/abs/2510.10991)（2025）
- **图形界面** · [GUI Agents: A Survey](https://aclanthology.org/2025.findings-acl.1158/)（2025）
- **模态与架构** · [A Survey on Foundations and Frontiers of Multimodal Agentic Frameworks: Techniques and Applications](https://arxiv.org/abs/2608.20379)（2026）
- **机器人** · [Multimodal Embodied Agents: A Unified Capability-centric Perspective from Computer-Use to Robot-Use](https://arxiv.org/abs/2610.30108)（2026）

## 参与贡献

欢迎[推荐论文或报告失效链接](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new)。推荐新系统时，请附上公开论文链接，举例说明观察结果如何影响下一步动作。也可以参考[贡献指南](CONTRIBUTING.md)提交拉取请求。

[返回顶部 ↑](#多模态智能体精选)
