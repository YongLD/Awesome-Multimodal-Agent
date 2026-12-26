<h1 align="center">多模态智能体精选</h1>

<p align="center">智能体如何根据图像、视频和声音决定下一步行动？按任务查找论文、代码和评测基准。</p>

<!-- counts -->

<p align="center"><a href="README.md">English</a> · <a href="data/systems.csv">107 个系统</a> · <a href="data/benchmarks.csv">45 个评测基准</a> · <a href="CONTRIBUTING.md">参与贡献</a></p>

<!-- /counts -->

<p align="center">
  <img src="assets/readme/domains.svg" width="100%" alt="同一个方块，智能体可以在视频中找到它，在屏幕上选中它，也可以用机械臂抓起它。">
</p>

<p align="center">
  <a href="#信息获取">信息获取</a> ·
  <a href="#软件操作">软件操作</a> ·
  <a href="#具身行动">具身行动</a> ·
  <a href="#评测基准">评测基准</a> ·
  <a href="#开发工具">开发工具</a> ·
  <a href="#综述">综述</a>
</p>

## 从三个问题开始

- **长视频里，哪些帧值得看？** 两篇论文都叫 VideoAgent。[Wang 等人](https://arxiv.org/abs/2403.10517)根据问题逐步检索视频帧，[Fan 等人](https://arxiv.org/abs/2403.11481)先把物体和事件存入记忆。可以在 [LVBench](https://arxiv.org/abs/2406.08035) 上限制两种方法读取相同数量的视频帧，再比较答题准确率。

- **智能体怎么知道该点哪里？** [WebVoyager](https://arxiv.org/abs/2401.13919) 在截图上给网页元素编号，[SeeAct](https://arxiv.org/abs/2401.01614) 还会利用 HTML 定位目标。[VisualWebArena](https://arxiv.org/abs/2401.13649) 可用来检验智能体能否借助视觉线索完成整项网页任务。

- **机械臂没抓住物体，接下来怎么办？** [AgentChord](https://arxiv.org/abs/2605.11951) 提前规划出错后的补救动作，[FLARE](https://arxiv.org/abs/2608.26645) 区分重试和场景复位。[RoboDojo](https://arxiv.org/abs/2607.04434) 分别衡量任务进度和最终成功率。

点击系统或基准名称可打开论文。年份取 arXiv 首版年份或所链接论文集的出版年份。CSV 文件收录了论文全名和中英文简介。

<!-- systems -->

## 信息获取

[视觉检索](#视觉检索) · [视频检索与记忆](#视频检索与记忆) · [图表与文档](#图表与文档) · [视觉推理与工具调用](#视觉推理与工具调用) · [音频与语音](#音频与语音) · [视觉对话](#视觉对话)

### 视觉检索

- **[HyperEyes](https://arxiv.org/abs/2605.07177 "HyperEyes: Dual-Grained Efficiency-Aware Reinforcement Learning for Parallel Multimodal Search Agents")** (2026) · [仓库](https://github.com/DeepExperience/HyperEyes) — 在图中定位多个目标，并行发起检索。
- **[MM-DeepResearch](https://arxiv.org/abs/2603.01050 "MM-DeepResearch: A Simple and Effective Multimodal Agentic Search Baseline")** (2026) · [仓库](https://github.com/HJYao00/MM-DeepResearch) — 从工具调用轨迹中学习如何规划检索、整合图文信息。
- **[Neos](https://arxiv.org/abs/2610.17043 "Neos: Learning to Interleave Search and Visual Reasoning")** (2026) · [仓库](https://github.com/Accio-Lab/Neos) — 从检索结果中提取与目标有关的视觉线索，决定下一轮查询。
- **[Vision-DeepResearch](https://arxiv.org/abs/2601.22060 "Vision-DeepResearch: Incentivizing DeepResearch Capability in Multimodal Large Language Models")** (2026) · [仓库](https://github.com/Osilly/Vision-DeepResearch) — 选取输入图像的局部区域，发起有针对性的网络搜索。
- **[VSearcher](https://arxiv.org/abs/2603.02795 "VSearcher: Long-Horizon Multimodal Search Agent via Reinforcement Learning")** (2026) · [仓库](https://github.com/Ruiyang-061X/VSearcher) — 随证据积累，在图片搜索、文字搜索与网页阅读之间切换。
- **[WebWatcher](https://arxiv.org/abs/2508.05748 "WebWatcher: Breaking New Frontier of Vision-Language Deep Research Agent")** (2025) · [仓库](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebWatcher) — 交替使用图像和文本搜索，跨网站追踪线索。
- **[AVIS](https://arxiv.org/abs/2306.08129 "AVIS: Autonomous Visual Information Seeking with Large Language Model Agent")** (2023) — 结合问题、图像与历次调用结果，选择下一项视觉搜索工具。
- **[Dialog Manager](https://arxiv.org/abs/1805.00145 "Dialog-based Interactive Image Retrieval")** (2018) — 根据用户对当前图片的比较反馈，选择下一张候选图。

### 视频检索与记忆

- **[HAVEN](https://arxiv.org/abs/2601.13719 "Hierarchical Long Video Understanding with Audiovisual Entity Cohesion and Agentic Search")** (2026) · [项目](https://openaccess.thecvf.com/content/CVPR2026/html/Yin_Hierarchical_Long_Video_Understanding_with_Audiovisual_Entity_Cohesion_and_Agentic_CVPR_2026_paper.html) — 关联声音与画面中的实体，在分层视频索引中查找它们出现的片段。
- **[MemDreamer](https://arxiv.org/abs/2606.07512 "MemDreamer: Decoupling Perception and Reasoning for Long Video Understanding via Hierarchical Graph Memory and Agentic Retrieval Mechanism")** (2026) · [项目](https://aim-uofa.github.io/MemDreamer/) — 将流式视频组织成分层记忆图，推理时沿图检索细节。
- **[Symphony](https://arxiv.org/abs/2603.17307 "Symphony: A Cognitively-Inspired Multi-Agent System for Long-Video Understanding")** (2026) · [仓库](https://github.com/Haiyang0226/Symphony) — 多个智能体分工处理子任务，并回看先前片段核对推理。
- **[AVP](https://arxiv.org/abs/2512.05774 "Active Video Perception: Iterative Evidence Seeking for Agentic Long Video Understanding")** (2025) · [仓库](https://github.com/SalesforceAIResearch/ActiveVideoPerception) — 判断现有证据是否充分，再决定回看哪个时刻、哪个区域。
- **[Deep Video Discovery](https://arxiv.org/abs/2505.18079 "Deep Video Discovery: Agentic Search with Tool Use for Long-form Video Understanding")** (2025) · [仓库](https://github.com/microsoft/DeepVideoDiscovery) — 在多个时间尺度上检索视频片段，再细看选中的时刻。
- **[WorldMM](https://arxiv.org/abs/2512.02425 "WorldMM: Dynamic Multimodal Memory Agent for Long Video Reasoning")** (2025) · [仓库](https://github.com/wgcyeo/WorldMM) — 检索不同时间尺度的图文记忆，关联长视频中相隔较远的事件。
- **[DoraemonGPT](https://arxiv.org/abs/2401.08392 "DoraemonGPT: Toward Understanding Dynamic Scenes with Large Language Models (Exemplified as A Video Agent)")** (2024) · [仓库](https://github.com/z-x-yang/DoraemonGPT) — 按时间和位置记录物体的变化，查询这些记录来分析视频事件。
- **[VCA](https://arxiv.org/abs/2412.10471 "VCA: Video Curious Agent for Long Video Understanding")** (2024) — 在由视频片段组成的树中搜索，逐步缩小事件发生的时间范围。
- **[VideoAgent (Fan)](https://arxiv.org/abs/2403.11481 "VideoAgent: A Memory-augmented Multimodal Agent for Video Understanding")** (2024) · [仓库](https://github.com/YueFan1014/VideoAgent) — 跟踪物体并记录事件，回答问题时可回查两类记忆。
- **[VideoAgent (Wang)](https://arxiv.org/abs/2403.10517 "VideoAgent: Long-form Video Understanding with Large Language Model as Agent")** (2024) · [仓库](https://github.com/wxh1996/VideoAgent) — 根据已观察到的内容，决定下一步检索哪些视频帧。
- **[VideoLLM-online](https://arxiv.org/abs/2406.11816 "VideoLLM-online: Online Video Large Language Model for Streaming Video")** (2024) · [仓库](https://github.com/showlab/videollm-online) — 随实时视频中的事件变化主动更新回答，无需用户再次提问。
- **[Read, Watch, and Move](https://arxiv.org/abs/1901.06829 "Read, Watch, and Move: Reinforcement Learning for Temporally Grounding Natural Language Descriptions in Videos")** (2019) — 反复调整视频片段的起止时间，使其匹配句子描述。

### 图表与文档

- **[InSight-doc](https://arxiv.org/abs/2608.10628 "InSight-doc: Agentic Visual Perception for Long-Document Understanding")** (2026) · [仓库](https://github.com/m-Just/InSight-doc) — 先浏览页面缩略图，再放大可能包含答案的局部区域。
- **[ChartAgent](https://arxiv.org/abs/2510.04514 "ChartAgent: A Multimodal Agent for Visually Grounded Reasoning in Complex Chart Question Answering")** (2025) — 裁剪图表并绘制辅助标记，比较图中没有直接标出的数值。

### 视觉推理与工具调用

- **[OpenVLHarness](https://arxiv.org/abs/2610.26860 "OpenVLHarness: Real World Visual Agentic Tool-Use with Multimodal Memory")** (2026) · [仓库](https://github.com/uclanlp/OpenVLHarness) — 将多个工具返回的视觉证据存入记忆，供后续推理调用。
- **[MedRAX](https://arxiv.org/abs/2502.02673 "MedRAX: Medical Reasoning Agent for Chest X-ray")** (2025) · [仓库](https://github.com/bowang-lab/MedRAX) — 组合多种胸片分析工具，定位影像特征并回答问题。
- **[MMedAgent](https://arxiv.org/abs/2407.02483 "MMedAgent: Learning to Use Medical Tools with Multi-modal Agent")** (2024) · [仓库](https://github.com/Wangyixinxin/MMedAgent) — 按医学影像类型选择专用工具并解读输出。
- **[Visual Sketchpad](https://arxiv.org/abs/2406.09403 "Visual Sketchpad: Sketching as a Visual Chain of Thought for Multimodal Language Models")** (2024) · [仓库](https://github.com/Yushi-Hu/VisualSketchpad) — 在图上画线、标框，再参考标注后的图像继续推理。
- **[MM-ReAct](https://arxiv.org/abs/2303.11381 "MM-REACT: Prompting ChatGPT for Multimodal Reasoning and Action")** (2023) · [仓库](https://github.com/microsoft/MM-REACT) — 调用视觉工具，依据返回的文字描述决定接下来检查什么。
- **[ViperGPT](https://arxiv.org/abs/2303.08128 "ViperGPT: Visual Inference via Python Execution for Reasoning")** (2023) · [仓库](https://github.com/cvlab-columbia/viper) — 生成并运行调用视觉模型的 Python 代码，回答图像或视频问题。
- **[VisProg](https://arxiv.org/abs/2211.11559 "Visual Programming: Compositional visual reasoning without training")** (2022) · [仓库](https://github.com/allenai/visprog) — 执行由多个视觉模块组成的程序，在各步骤间传递图像与检测结果。

### 音频与语音

- **[AudioToolAgent](https://arxiv.org/abs/2510.02995 "AudioToolAgent: An Agentic Framework for Audio-Language Models")** (2025) · [仓库](https://github.com/GLJS/AudioToolAgent) — 交叉核对语音转写与音频问答结果，遇到冲突时继续追问。
- **[AudioGPT](https://arxiv.org/abs/2304.12995 "AudioGPT: Understanding and Generating Speech, Music, Sound, and Talking Head")** (2023) · [仓库](https://github.com/AIGC-Audio/AudioGPT) — 将语音或文字请求分派给音频理解与生成模型。

### 视觉对话

- **[UniQer](https://arxiv.org/abs/2106.15550 "Unified Questioner Transformer for Descriptive Question Generation in Goal-Oriented Visual Dialogue")** (2021) — 将候选物体分组，询问能区分不同组的细节。
- **[VDST](https://arxiv.org/abs/1911.07928 "Visual Dialogue State Tracking for Question Generation")** (2019) · [仓库](https://github.com/xubuvd/guesswhat) — 根据每轮回答更新各物体是目标的概率，再决定追问什么。
- **[AQM](https://arxiv.org/abs/1802.03881 "Answerer in Questioner&#x27;s Mind: Information Theoretic Approach to Goal-Oriented Visual Dialog")** (2018) — 预测对方可能给出的回答，选择最能区分候选目标的问题。
- **[GDSE](https://arxiv.org/abs/1809.03408 "Beyond task success: A closer look at jointly learning to see, ask, and GuessWhat")** (2018) — 下一轮提问和最终的物体预测共用同一对话状态。
- **[Q-Bot + A-Bot](https://arxiv.org/abs/1703.06585 "Learning Cooperative Visual Dialog Agents with Deep Reinforcement Learning")** (2017) · [仓库](https://github.com/batra-mlp-lab/visdial-rl) — 训练两个智能体通过问答协作，让其中一个找出自己未见过的图像。
- **[QGen](https://arxiv.org/abs/1703.05423 "End-to-end optimization of goal-driven and visually grounded dialogue systems")** (2017) — 每次得到回答后，决定继续提问还是让搭档猜测目标物体。

[返回顶部 ↑](#多模态智能体精选)

## 软件操作

[网页操作](#网页操作) · [桌面智能体](#桌面智能体) · [移动应用](#移动应用) · [图像生成与编辑](#图像生成与编辑)

### 网页操作

- **[SkillWeaver](https://arxiv.org/abs/2504.07079 "SkillWeaver: Web Agents can Self-Improve by Discovering and Honing Skills")** (2025) · [仓库](https://github.com/OSU-NLP-Group/SkillWeaver) — 主动探索网站，发现、测试并改进可复用的操作技能。
- **[WALT](https://arxiv.org/abs/2510.01524 "WALT: Web Agents that Learn Tools")** (2025) · [仓库](https://github.com/SalesforceAIResearch/WALT) — 把网站的筛选、排序等功能封装成可重复调用的工具。
- **[SeeAct](https://arxiv.org/abs/2401.01614 "GPT-4V(ision) is a Generalist Web Agent, if Grounded")** (2024) · [仓库](https://github.com/OSU-NLP-Group/SeeAct) — 结合网页截图与 HTML 结构，把计划中的动作对应到具体网页元素。
- **[WebDreamer](https://arxiv.org/abs/2411.06559 "Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents")** (2024) · [仓库](https://github.com/OSU-NLP-Group/WebDreamer) — 预测各项浏览器操作的后果，排序后再执行。
- **[WebVoyager](https://arxiv.org/abs/2401.13919 "WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models")** (2024) · [仓库](https://github.com/MinorJerry/WebVoyager) — 在带有元素编号的网页截图上选择点击、输入或滚动等操作。
- **[Pix2Act](https://arxiv.org/abs/2306.00245 "From Pixels to UI Actions: Learning to Follow Instructions via Graphical User Interfaces")** (2023) — 从像素中读取指令和网页内容，决定点击、输入或滚动的位置。
- **[WebGUM](https://arxiv.org/abs/2305.11854 "Multimodal Web Navigation with Instruction-Finetuned Foundation Models")** (2023) — 结合截图与 HTML，选择下一步网页操作。
- **[CC-Net](https://arxiv.org/abs/2202.08137 "A data-driven approach for learning to control computers")** (2022) — 结合演示轨迹与浏览器任务中的实际交互，学习键鼠操作。
- **[WebShop IL+RL](https://arxiv.org/abs/2207.01206 "WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents")** (2022) · [仓库](https://github.com/princeton-nlp/WebShop) — 在模拟商店中搜索，依据购物需求核对商品图、描述和选项。
- **[World of Bits](https://proceedings.mlr.press/v70/shi17a.html "World of Bits: An Open-Domain Platform for Web-Based Agents")** (2017) — 根据屏幕像素和任务文字，在浏览器中选择鼠标与键盘动作。

### 桌面智能体

- **[Agent S4](https://arxiv.org/abs/2610.28601 "Evolving Agent Interfaces")** (2026) · [仓库](https://github.com/simular-ai/Agent-S) — 复盘其他智能体的桌面操作轨迹，迭代工具接口和使用说明。
- **[Agent S2](https://arxiv.org/abs/2504.00906 "Agent S2: A Compositional Generalist-Specialist Framework for Computer Use Agents")** (2025) · [仓库](https://github.com/simular-ai/Agent-S) — 为桌面和手机任务选择专用模型，完成控件定位等子任务。
- **[Agent S3](https://arxiv.org/abs/2510.02250 "Scaling Agents for Computer Use")** (2025) · [仓库](https://github.com/simular-ai/Agent-S) — 交替操作界面和执行代码，通过工作区变化检查进度。
- **[CoAct-1](https://arxiv.org/abs/2508.03923 "CoAct-1: Computer-using Multi-Agent System with Coding Actions")** (2025) · [仓库](https://github.com/SalesforceAIResearch/CoAct-1) — 让界面智能体和编程智能体协作，互相检查对方造成的环境变化。
- **[UFO2](https://arxiv.org/abs/2504.14603 "UFO2: The Desktop AgentOS")** (2025) · [仓库](https://github.com/microsoft/UFO) — 把 Windows 任务分派给应用专属智能体，结合界面控件与应用接口操作。
- **[UI-TARS](https://arxiv.org/abs/2501.12326 "UI-TARS: Pioneering Automated GUI Interaction with Native Agents")** (2025) · [仓库](https://github.com/bytedance/UI-TARS) — 根据截图和交互历史直接预测点击、按键等动作。
- **[Agent S](https://arxiv.org/abs/2410.08164 "Agent S: An Open Agentic Framework that Uses Computers Like a Human")** (2024) · [仓库](https://github.com/simular-ai/Agent-S) — 根据过往经验分解桌面任务，在屏幕上定位控件。
- **[Cradle](https://arxiv.org/abs/2403.03186 "Cradle: Empowering Foundation Agents Towards General Computer Control")** (2024) · [仓库](https://github.com/BAAI-Agents/Cradle) — 根据截图和高层计划生成键盘与鼠标操作，控制游戏或应用程序。
- **[CogAgent](https://arxiv.org/abs/2312.08914 "CogAgent: A Visual Language Model for GUI Agents")** (2023) · [仓库](https://github.com/zai-org/CogVLM) — 结合高、低分辨率的屏幕画面定位小控件，预测界面动作。

### 移动应用

- **[EAM](https://arxiv.org/abs/2605.12294 "Executable Agentic Memory for GUI Agent")** (2026) · [仓库](https://github.com/ZeruiQin/EAM) — 在记忆图中检索已保存的操作流程，成组执行界面动作。
- **[SE-GA](https://arxiv.org/abs/2605.16883 "SE-GA: Memory-Augmented Self-Evolution for GUI Agents")** (2026) · [仓库](https://github.com/jinshilong-dev/SE-GA) — 执行任务时检索相关交互经历，并更新记忆以供后续使用。
- **[Mobile-Agent-E](https://arxiv.org/abs/2501.11733 "Mobile-Agent-E: Self-Evolving Mobile Assistant for Complex Tasks")** (2025) · [仓库](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-E) — 检查操作引起的屏幕变化，并复用以往手机任务的经验。
- **[Mobile-Agent](https://arxiv.org/abs/2401.16158 "Mobile-Agent: Autonomous Multi-Modal Mobile Device Agent with Visual Perception")** (2024) · [仓库](https://github.com/X-PLUG/MobileAgent) — 在手机截图上识别文字和图标，规划并执行跨应用操作。
- **[Mobile-Agent-v2](https://arxiv.org/abs/2406.01014 "Mobile-Agent-v2: Mobile Device Operation Assistant with Effective Navigation via Multi-Agent Collaboration")** (2024) · [仓库](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v2) — 规划、决策与反思智能体共享屏幕信息和操作历史。
- **[AppAgent](https://arxiv.org/abs/2312.13771 "AppAgent: Multimodal Agents as Smartphone Users")** (2023) · [仓库](https://github.com/TencentQQGYLab/AppAgent) — 通过探索或观看演示学习手机控件的用途，记录下来供后续任务使用。

### 图像生成与编辑

- **[PaperBanana](https://arxiv.org/abs/2601.23265 "PaperBanana: Automating Academic Illustration for AI Scientists")** (2026) · [仓库](https://github.com/dwzhu-pku/PaperBanana) — 协调多个智能体规划、绘制并评审科研插图。
- **[CompAgent](https://arxiv.org/abs/2401.15688 "Divide and Conquer: Language Models can Plan and Self-Correct for Compositional Text-to-Image Generation")** (2024) · [项目](https://zhenyuw16.github.io/CompAgent/) — 将场景拆成多个物体，规划布局后编辑合成图。
- **[GenArtist](https://arxiv.org/abs/2407.05600 "GenArtist: Multimodal LLM as an Agent for Unified Image Generation and Editing")** (2024) · [仓库](https://github.com/zhenyuw16/GenArtist) — 选择图像生成与编辑工具，检查输出后再进行下一轮修改。
- **[Idea2Img](https://arxiv.org/abs/2310.08541 "Idea2Img: Iterative Self-Refinement with GPT-4V(ision) for Automatic Image Design and Generation")** (2023) · [仓库](https://github.com/zyang-ur/idea2img) — 将草图与图文需求对照，修改下一轮生成提示词。
- **[Visual ChatGPT](https://arxiv.org/abs/2303.04671 "Visual ChatGPT: Talking, Drawing and Editing with Visual Foundation Models")** (2023) · [仓库](https://github.com/chenfei-wu/TaskMatrix) — 在多轮对话中串联视觉工具，生成或编辑图像。
- **[Talk-to-Edit](https://arxiv.org/abs/2109.04425 "Talk-to-Edit: Fine-Grained Facial Editing via Dialog")** (2021) · [仓库](https://github.com/yumingj/Talk-to-Edit) — 每次编辑后检查面部属性，遇到歧义时请用户澄清。
- **[CoDraw](https://arxiv.org/abs/1712.05558 "CoDraw: Collaborative Drawing as a Testbed for Grounded Goal-driven Communication")** (2017) · [仓库](https://github.com/facebookresearch/codraw-models) — 根据搭档的描述，在共享画布上摆放和调整物体。

[返回顶部 ↑](#多模态智能体精选)

## 具身行动

[具身导航](#具身导航) · [家务与游戏](#家务与游戏) · [物体操作与失败恢复](#物体操作与失败恢复) · [视觉语言动作策略](#视觉语言动作策略) · [多智能体协作](#多智能体协作)

### 具身导航

- **[AgentVLN](https://arxiv.org/abs/2603.17670 "AgentVLN: Towards Agentic Vision-and-Language Navigation")** (2026) · [仓库](https://github.com/Allenxinn/AgentVLN) — 检索导航技能，将地图上的路径点投影到当前相机画面。
- **[HarnessVLN](https://arxiv.org/abs/2609.15195 "HarnessVLN: Unifying Training-Free Embodied Navigation through an Agent Harness")** (2026) · [仓库](https://github.com/AgibotGeneral/HarnessVLN) — 结合场景几何与当前子目标的进度，检查候选路径是否可行。
- **[HSGM](https://arxiv.org/abs/2606.00095 "Bridging the 2D-3D Gap: A Hierarchical Semantic-Geometric Map for Vision Language Navigation")** (2026) · [仓库](https://github.com/Teacher-Tom/HSGM_public) — 跨视点维护地图，同时记录空间几何和物体语义。
- **[NavGPT-3](https://arxiv.org/abs/2610.10787 "NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime")** (2026) · [仓库](https://github.com/metacognitionai/NavGPT-3) — 分别调度推理、移动和监测线程，让突发事件能打断当前动作。
- **[ProCompNav](https://arxiv.org/abs/2605.06223 "ProCompNav: Proactive Instance Navigation with Comparative Judgment for Ambiguous User Queries")** (2026) · [仓库](https://github.com/ml-postech/ProCompNav) — 请用户比较相似物体，逐步确认对方想找的目标。
- **[ASCENT](https://arxiv.org/abs/2505.23019 "Stairway to Success: An Online Floor-Aware Zero-Shot Object-Goal Navigation Framework via LLM-Driven Coarse-to-Fine Exploration")** (2025) · [仓库](https://github.com/Zeying-Gong/ascent) — 边寻找物体，边记录楼梯和楼层之间的连通关系。
- **[DreamNav](https://arxiv.org/abs/2509.11197 "DreamNav: A Trajectory-Based Imaginative Framework for Zero-Shot Vision-and-Language Navigation")** (2025) · [仓库](https://github.com/Yunheng-Wang/DreamNav) — 根据第一视角画面和路线指令，预测候选轨迹并排序。
- **[VLFM](https://arxiv.org/abs/2312.03275 "VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation")** (2023) · [仓库](https://github.com/rai-opensource/vlfm) — 用视觉语言模型评估已探索区域的边界，寻找目标物体。
- **[SAVi](https://arxiv.org/abs/2012.11583 "Semantic Audio-Visual Navigation")** (2020) · [仓库](https://github.com/facebookresearch/sound-spaces) — 记住视觉与听觉线索，声音消失后仍能向目标物体移动。
- **[VLN-CE CMA](https://arxiv.org/abs/2004.02857 "Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments")** (2020) · [仓库](https://github.com/jacobkrantz/VLN-CE) — 将路线指令与视觉观察对齐，在连续空间中移动和转向。
- **[EnvDrop](https://arxiv.org/abs/1904.04195 "Learning to Navigate Unseen Environments: Back Translation with Environmental Dropout")** (2019) · [仓库](https://github.com/airsplay/R2R-EnvDrop) — 训练时随机遮蔽部分视觉特征，学习在陌生建筑内按指令导航。
- **[Speaker-Follower](https://arxiv.org/abs/1806.02724 "Speaker-Follower Models for Vision-and-Language Navigation")** (2018) · [仓库](https://github.com/ronghanghu/speaker_follower) — 用说话者模型衡量候选路线与给定指令的匹配度，据此排序。
- **[R2R Seq2Seq](https://arxiv.org/abs/1711.07280 "Vision-and-Language Navigation: Interpreting visually-grounded navigation instructions in real environments")** (2017) · [仓库](https://github.com/peteanderson80/Matterport3DSimulator/tree/master/tasks/R2R) — 根据路线描述，在室内全景图中选择下一个视点。

### 家务与游戏

- **[JARVIS-1](https://arxiv.org/abs/2311.05997 "JARVIS-1: Open-World Multi-task Agents with Memory-Augmented Multimodal Language Models")** (2023) · [仓库](https://github.com/CraftJarvis/JARVIS-1) — 结合游戏画面、指令与以往的 Minecraft 经验制定新计划。
- **[STEVE-1](https://arxiv.org/abs/2306.00937 "STEVE-1: A Generative Model for Text-to-Behavior in Minecraft")** (2023) · [仓库](https://github.com/Shalev-Lifshitz/STEVE-1) — 根据文字或图像指令，观察游戏画面并用键鼠操作 Minecraft。
- **[LLM-Planner](https://arxiv.org/abs/2212.04088 "LLM-Planner: Few-Shot Grounded Planning for Embodied Agents with Large Language Models")** (2022) · [仓库](https://github.com/OSU-NLP-Group/LLM-Planner) — 看到新物体后，根据当前可执行的操作调整家务子目标。
- **[FILM](https://arxiv.org/abs/2110.07342 "FILM: Following Instructions in Language with Modular Methods")** (2021) · [仓库](https://github.com/soyeonm/FILM) — 按顺序与物体交互，同时构建室内地图。
- **[HLSM](https://arxiv.org/abs/2107.05612 "A Persistent Spatial Semantic Representation for High-level Natural Language Instruction Execution")** (2021) · [仓库](https://github.com/valtsblukis/hlsm) — 维护空间地图，让高层规划器据此调度底层家务技能。
- **[BUTLER](https://arxiv.org/abs/2010.03768 "ALFWorld: Aligning Text and Embodied Environments for Interactive Learning")** (2020) · [仓库](https://github.com/alfworld/alfworld) — 在文本环境中学习家务流程，再迁移到可以观察和操作物体的模拟环境。

### 物体操作与失败恢复

- **[AgentChord](https://arxiv.org/abs/2605.11951 "From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation")** (2026) · [仓库](https://github.com/EDEM-AI/AgentChord) — 在执行前为任务图添加恢复分支，便于机器人在失败时及时纠正。
- **[FLARE](https://arxiv.org/abs/2608.26645 "FLARE: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation")** (2026) · [项目](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_FLARE_A_Failure-Aware_Framework_for_Autonomous_Correction_and_Recovery_in_CVPR_2026_paper.html) — 轻微偏差时重试，失败导致场景改变时调用复位技能。
- **[RoboClaw](https://arxiv.org/abs/2603.11558 "RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks")** (2026) · [仓库](https://github.com/RoboClaw-Robotics/RoboClaw) — 检查每项技能的执行情况，决定继续、重试、恢复或求助。
- **[OmniManip](https://arxiv.org/abs/2501.03841 "OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints")** (2025) · [项目](https://omnimanip.github.io/) — 跟踪物体位姿，当前计划违反约束时重新选择动作。
- **[ReKep](https://arxiv.org/abs/2409.01652 "ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation")** (2024) · [仓库](https://github.com/huangwl18/ReKep) — 跟踪三维关键点，规划满足点间几何约束的运动。
- **[VADER](https://arxiv.org/abs/2405.16021 "VADER: Visual Affordance Detection and Error Recovery for Multi Robot Human Collaboration")** (2024) · [项目](https://google-vader.github.io/) — 识别执行失败，并向人或其他机器人求助。
- **[VLMPC](https://arxiv.org/abs/2407.09829 "VLMPC: Vision-Language Model Predictive Control for Robotic Manipulation")** (2024) · [仓库](https://github.com/PPjmchen/VLMPC) — 预测候选动作序列的视觉效果，并根据新观察重新规划。
- **[VoxPoser](https://arxiv.org/abs/2307.05973 "VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models")** (2023) · [仓库](https://github.com/HuangWL18/VoxPoser) — 把语言指令与视觉观察转成三维价值图，用于规划机器人运动。
- **[Inner Monologue](https://arxiv.org/abs/2207.05608 "Inner Monologue: Embodied Reasoning through Planning with Language Models")** (2022) · [项目](https://innermonologue.github.io/) — 每次执行技能后，将场景描述与成败信号反馈给规划器。
- **[SayCan](https://arxiv.org/abs/2204.01691 "Do As I Can, Not As I Say: Grounding Language in Robotic Affordances")** (2022) · [仓库](https://github.com/google-research/google-research/tree/master/saycan) — 综合考虑技能与指令的相关性，以及机器人当前执行该技能的可行性。

### 视觉语言动作策略

- **[π0.5](https://arxiv.org/abs/2504.16054 "π₀.₅: a Vision-Language-Action Model with Open-World Generalization")** (2025) · [仓库](https://github.com/Physical-Intelligence/openpi) — 预测子任务与控制动作，在陌生住宅中完成家务。
- **[Octo](https://arxiv.org/abs/2405.12213 "Octo: An Open-Source Generalist Robot Policy")** (2024) · [仓库](https://github.com/octo-models/octo) — 根据语言指令或目标图像控制机械臂。
- **[OpenVLA](https://arxiv.org/abs/2406.09246 "OpenVLA: An Open-Source Vision-Language-Action Model")** (2024) · [仓库](https://github.com/openvla/openvla) — 将相机图像与语言指令转为离散的机器人操作词元。
- **[π0](https://arxiv.org/abs/2410.24164 "π₀: A Vision-Language-Action Flow Model for General Robot Control")** (2024) · [仓库](https://github.com/Physical-Intelligence/openpi) — 结合相机画面、机器人状态和语言指令，通过流匹配生成短动作序列。
- **[RT-2](https://arxiv.org/abs/2307.15818 "RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control")** (2023) · [项目](https://robotics-transformer2.github.io/) — 将机器人动作编码为文本词元，把网络图文知识用于实物操作。
- **[RT-1](https://arxiv.org/abs/2212.06817 "RT-1: Robotics Transformer for Real-World Control at Scale")** (2022) · [仓库](https://github.com/google-research/robotics_transformer) — 根据近期相机画面和语言指令，输出机械臂、夹爪和底座的离散控制指令。

### 多智能体协作

- **[Multi-robot manipulation (He et al.)](https://arxiv.org/abs/2607.06990 "A Closed-Loop Multi-Agent Framework for Robust Multi-Robot Manipulation")** (2026) · [项目](https://roboticsproceedings.org/rss22/p036.html) — 协调不同工作区的机器人，逐步核实操作结果。
- **[COMBO](https://arxiv.org/abs/2404.10775 "COMBO: Compositional World Models for Embodied Multi-Agent Cooperation")** (2024) · [仓库](https://github.com/UMass-Embodied-AGI/COMBO) — 预测联合作用下的场景变化，再与队友确定行动计划。
- **[CoELA](https://arxiv.org/abs/2307.02485 "Building Cooperative Embodied Agents Modularly with Large Language Models")** (2023) · [仓库](https://github.com/UMass-Embodied-AGI/CoELA) — 在视野不同的情况下，与人或其他智能体交换消息、协调分工。

[返回顶部 ↑](#多模态智能体精选)

<!-- /systems -->

## 评测基准

选基准时，先看它如何判断成功。[ScreenSpot](https://arxiv.org/abs/2401.10935) 检查点击位置，[AndroidControl](https://arxiv.org/abs/2406.03679) 检查下一步动作，[AndroidWorld](https://arxiv.org/abs/2405.14573) 检查任务结束时的应用状态。导航任务中的 **SPL** 指按路径长度加权的成功率。

<!-- benchmarks -->

### 信息获取基准

| 基准 | 任务与指标 |
| --- | --- |
| [BrowseComp-V³](https://arxiv.org/abs/2602.12876 "BrowseComp-V³: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents")<br>(2026) · [仓库](https://github.com/Halcyon-Zhang/BrowseComp-V3) | 跨网页整合图文证据并回答问题<br>*答案准确率、子目标得分* |
| [CruxSearch](https://arxiv.org/abs/2612.02042 "CruxSearch: Benchmarking Reasoning-Intensive Multimodal Agentic Search")<br>(2026) · [仓库](https://github.com/cruxsearch/CruxSearch) | 通过网络检索辨别相互矛盾的视觉线索<br>*答案准确率* |
| [BrowseComp-VL](https://arxiv.org/abs/2508.05748 "WebWatcher: Breaking New Frontier of Vision-Language Deep Research Agent")<br>(2025) · [仓库](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebWatcher) | 跨网站追查图片和文字线索，找出答案<br>*答案准确率* |
| [MMSearch-Plus](https://arxiv.org/abs/2508.21475 "MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents")<br>(2025) · [仓库](https://github.com/mmsearch-plus/MMSearch-Plus) | 追踪图像中的细微线索并核实其网络来源<br>*答案准确率* |
| [MMSearch](https://arxiv.org/abs/2409.12959 "MMSearch: Benchmarking the Potential of Large Models as Multi-modal Search Engines")<br>(2024) · [仓库](https://github.com/CaraJ7/MMSearch) | 改写检索词、重排搜索结果并总结发现<br>*加权任务得分* |
| [EgoBench](https://arxiv.org/abs/2605.27820 "EgoBench: An Interactive Egocentric Multimodal Benchmark for Tool-Using Agents")<br>(2026) · [仓库](https://github.com/Wind-Flipped/EgoBench) | 结合第一视角视频、工具和用户反馈完成请求<br>*联合成功率* |
| [LVBench](https://arxiv.org/abs/2406.08035 "LVBench: An Extreme Long Video Understanding Benchmark")<br>(2024) · [仓库](https://github.com/zai-org/LVBench) | 从小时级长视频中查找细节并关联前后事件<br>*答案准确率* |
| [Video-MME](https://arxiv.org/abs/2405.21075 "Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis")<br>(2024) · [仓库](https://github.com/MME-Benchmarks/Video-MME) | 回答有关短视频、中长视频和长视频的问题<br>*答案准确率* |
| [MKA](https://arxiv.org/abs/2611.25228 "MKA: Evaluating Multimodal Knowledge Agents on end-to-end professional tasks")<br>(2026) · [数据](https://huggingface.co/datasets/google/multimodal-knowledge-agent) | 根据图纸、地图等视觉资料制作表格或报告<br>*要求满足率（加权）* |
| [Omni-Workspace](https://arxiv.org/abs/2611.19202 "Omni-Workspace: Benchmarking Omni-Modal AI Assistants on Multimodal Workspace Tasks")<br>(2026) | 整合工作区文件和外部资料，按要求生成目标文件<br>*任务得分* |
| [AgentVista](https://arxiv.org/abs/2602.23166 "AgentVista: Evaluating Multimodal Agents in Ultra-Challenging Realistic Visual Scenarios")<br>(2026) · [仓库](https://github.com/hkust-nlp/AgentVista) | 借助工具解答涉及真实场景细节的视觉问题<br>*答案准确率* |
| [MMDeepResearch-Bench](https://arxiv.org/abs/2601.12346 "MMDeepResearch-Bench: A Benchmark for Multimodal Deep Research Agents")<br>(2026) · [仓库](https://github.com/AIoT-MLSys-Lab/MMDeepResearch-Bench) | 撰写研究报告并为图文论据标注来源<br>*报告质量* |
| [M³-Bench](https://arxiv.org/abs/2511.17729 "M³-Bench: Multi-Modal, Multi-Hop, Multi-Threaded Tool-Using MLLM Agent Benchmark")<br>(2025) · [仓库](https://github.com/EtaYang10th/Open-M3-Bench) | 在多分支多模态任务中跨工具传递中间结果<br>*任务完成率* |
| [COMMA](https://arxiv.org/abs/2410.07553 "COMMA: A Communicative Multimodal Multi-Agent Benchmark")<br>(2024) · [仓库](https://github.com/tossowski/COMMA) | 与掌握不同信息的伙伴交换线索，共同解谜<br>*解题成功率* |
| [GAIA](https://arxiv.org/abs/2311.12983 "GAIA: a benchmark for General AI Assistants")<br>(2023) · [数据](https://huggingface.co/datasets/gaia-benchmark/GAIA) | 通过浏览网页、查阅文件和调用工具回答实际问题<br>*答案准确率* |
| [Audio2Tool](https://arxiv.org/abs/2604.22821 "Audio2Tool: Speak, Call, Act -- A Dataset for Benchmarking Speech Tool Use")<br>(2026) · [仓库](https://github.com/audio2tool/Audio2Tool) | 根据口头请求选择工具并生成调用参数<br>*工具选择准确率、参数 F1* |

[返回顶部 ↑](#多模态智能体精选)

### 软件操作基准

| 基准 | 任务与指标 |
| --- | --- |
| [Online-Mind2Web](https://arxiv.org/abs/2504.01382 "An Illusion of Progress? Assessing the Current State of Web Agents")<br>(2025) · [仓库](https://github.com/OSU-NLP-Group/Online-Mind2Web) | 在实际运行的网站上完成用户请求<br>*任务成功率* |
| [VisualWebArena](https://arxiv.org/abs/2401.13649 "VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks")<br>(2024) · [仓库](https://github.com/web-arena-x/visualwebarena) | 依据视觉线索购物、浏览分类信息或参与论坛互动<br>*任务成功率* |
| [WorkArena](https://arxiv.org/abs/2403.07718 "WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?")<br>(2024) · [仓库](https://github.com/ServiceNow/WorkArena) | 在 ServiceNow 中查记录、填表单和检索知识库<br>*任务成功率* |
| [WorkArena++](https://arxiv.org/abs/2407.05291 "WorkArena++: Towards Compositional Planning and Reasoning-based Common Knowledge Work Tasks")<br>(2024) · [仓库](https://github.com/ServiceNow/WorkArena) | 在 ServiceNow 中规划并串联多项办公任务<br>*任务成功率* |
| [WebArena](https://arxiv.org/abs/2307.13854 "WebArena: A Realistic Web Environment for Building Autonomous Agents")<br>(2023) · [仓库](https://github.com/web-arena-x/webarena) | 在本地搭建的仿真网站上完成日常操作<br>*任务成功率* |
| [OSWorld 2.0](https://arxiv.org/abs/2606.29537 "OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks")<br>(2026) · [仓库](https://github.com/xlang-ai/OSWorld-V2) | 根据应用状态变化完成长流程桌面任务<br>*完整任务成功率、部分得分* |
| [ScienceBoard](https://arxiv.org/abs/2505.19897 "ScienceBoard: Evaluating Multimodal Autonomous Agents in Realistic Scientific Workflows")<br>(2025) · [仓库](https://github.com/OS-Copilot/ScienceBoard) | 使用专业桌面软件完成科研任务<br>*任务成功率* |
| [CRAB](https://arxiv.org/abs/2407.01511 "CRAB: Cross-environment Agent Benchmark for Multimodal Language Model Agents")<br>(2024) · [仓库](https://github.com/camel-ai/crab) | 协调 Android 手机与 Ubuntu 桌面上的操作<br>*子任务完成比例* |
| [OSWorld](https://arxiv.org/abs/2404.07972 "OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments")<br>(2024) · [仓库](https://github.com/xlang-ai/OSWorld) | 在真实操作系统中使用桌面应用并管理文件<br>*任务成功率* |
| [Windows Agent Arena](https://arxiv.org/abs/2409.08264 "Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale")<br>(2024) · [仓库](https://github.com/microsoft/WindowsAgentArena) | 使用 Windows 应用完成桌面操作<br>*任务成功率* |
| [AndroidControl](https://arxiv.org/abs/2406.03679 "On the Effects of Data Scale on UI Control Agents")<br>(2024) · [仓库](https://github.com/google-research/google-research/tree/master/android_control) | 根据截图和指令预测下一步 Android 操作<br>*单步准确率* |
| [AndroidWorld](https://arxiv.org/abs/2405.14573 "AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents")<br>(2024) · [仓库](https://github.com/google-research/android_world) | 在随机初始条件下完成 Android 应用内任务<br>*任务成功率* |
| [ScreenSpot-Pro](https://arxiv.org/abs/2504.07981 "ScreenSpot-Pro: GUI Grounding for Professional High-Resolution Computer Use")<br>(2025) · [仓库](https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding) | 在高分辨率专业软件截图中定位微小控件<br>*点击准确率* |
| [ScreenSpot](https://arxiv.org/abs/2401.10935 "SeeClick: Harnessing GUI Grounding for Advanced Visual GUI Agents")<br>(2024) · [仓库](https://github.com/njucckevin/SeeClick) | 在手机、桌面或浏览器截图中定位指定控件<br>*点击准确率* |
| [PSBench](https://proceedings.mlr.press/v306/zhang26x.html "PSBench: Editing Image via GUI Agents in Photoshop")<br>(2026) · [仓库](https://github.com/zyn1216/PSBench) | 通过 Photoshop 菜单、图层和滤镜编辑图像<br>*分项评分* |
| [SciVisAgentBench](https://arxiv.org/abs/2603.29139 "SciVisAgentBench: A Benchmark for Evaluating Scientific Data Analysis and Visualization Agents")<br>(2026) · [仓库](https://github.com/KuangshiAi/SciVisAgentBench) | 使用软件工具分析科学数据并生成可视化图表<br>*任务得分* |

[返回顶部 ↑](#多模态智能体精选)

### 具身行动基准

| 基准 | 任务与指标 |
| --- | --- |
| [ObjectNav (HM3D)](https://arxiv.org/abs/2210.05633 "Habitat-Matterport 3D Semantics Dataset")<br>(2022) · [仓库](https://github.com/facebookresearch/habitat-lab) | 在扫描重建的室内场景中寻找指定类别的物体<br>*成功率、SPL* |
| [R2R-CE](https://arxiv.org/abs/2004.02857 "Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments")<br>(2020) · [仓库](https://github.com/jacobkrantz/VLN-CE) | 在连续空间中按路线指令逐步移动<br>*成功率、SPL* |
| [SoundSpaces](https://arxiv.org/abs/1912.11474 "SoundSpaces: Audio-Visual Navigation in 3D Environments")<br>(2019) · [仓库](https://github.com/facebookresearch/sound-spaces) | 结合视觉和听觉线索寻找声源<br>*SPL* |
| [Room-to-Room](https://arxiv.org/abs/1711.07280 "Vision-and-Language Navigation: Interpreting visually-grounded navigation instructions in real environments")<br>(2017) · [仓库](https://github.com/peteanderson80/Matterport3DSimulator) | 按自然语言指令在室内全景视点间导航<br>*导航成功率* |
| [EmbodiedBench](https://arxiv.org/abs/2502.09560 "EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents")<br>(2025) · [仓库](https://github.com/EmbodiedBench/EmbodiedBench) | 依据视觉观察规划家务、导航并操作物体<br>*任务成功率* |
| [BEHAVIOR-1K](https://proceedings.mlr.press/v205/li23a.html "BEHAVIOR-1K: A Benchmark for Embodied AI with 1,000 Everyday Activities and Realistic Simulation")<br>(2023) · [仓库](https://github.com/StanfordVL/BEHAVIOR-1K) | 在仿真环境中完成烹饪、清洁等日常活动<br>*任务得分* |
| [ALFRED](https://arxiv.org/abs/1912.01734 "ALFRED: A Benchmark for Interpreting Grounded Instructions for Everyday Tasks")<br>(2019) · [仓库](https://github.com/askforalfred/alfred) | 按照家务指令在各房间之间移动并改变物体状态<br>*任务成功率、目标条件满足率* |
| [RoboDojo](https://arxiv.org/abs/2607.04434 "RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies")<br>(2026) · [仓库](https://github.com/RoboDojo-Benchmark/RoboDojo) | 在仿真环境和真实机器人上执行操作任务<br>*平均进度得分、任务成功率* |
| [RoboTwin 2.0](https://arxiv.org/abs/2506.18088 "RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robot")<br>(2025) · [仓库](https://github.com/RoboTwin-Platform/RoboTwin) | 在不同视觉条件和空间布局下协调双臂操作<br>*任务成功率* |
| [RoboCasa](https://arxiv.org/abs/2406.02523 "RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots")<br>(2024) · [仓库](https://github.com/robocasa/robocasa) | 在模拟厨房中使用电器并操作物品<br>*任务成功率* |
| [LIBERO](https://arxiv.org/abs/2306.03310 "LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning")<br>(2023) · [仓库](https://github.com/Lifelong-Robot-Learning/LIBERO) | 将操作技能迁移至不同物体、布局和任务目标<br>*任务成功率* |
| [CoEmbod](https://aclanthology.org/2026.emnlp-main.2247/ "CoEmbod: A Long-Horizon Benchmark for Multi-Agent Embodied Cooperation with Diverse Inter-Agent Dependencies")<br>(2026) | 在有限步数内让两台机器人分工完成相互依赖的家务<br>*预算约束下的协作得分* |
| [RoboFactory](https://arxiv.org/abs/2503.16408 "RoboFactory: Exploring Embodied Agent Collaboration with Compositional Constraints")<br>(2025) · [仓库](https://github.com/MARS-EAI/RoboFactory) | 在共同的物理约束下协调多条机械臂<br>*任务成功率* |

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
