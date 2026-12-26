<h1 align="center">Awesome Multimodal Agent</h1>

<p align="center">Papers, code and benchmarks on how agents use images, video and sound to decide what to do next.</p>

<!-- counts -->

<p align="center"><a href="README.zh-CN.md">简体中文</a> · <a href="data/systems.csv">107 systems</a> · <a href="data/benchmarks.csv">45 benchmarks</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

<!-- /counts -->

<p align="center">
  <img src="assets/readme/domains.svg" width="100%" alt="An agent can find a cube in a video, select it on a screen or pick it up with a robot arm.">
</p>

<p align="center">
  <a href="#information-access">Information access</a> ·
  <a href="#computer-use">Computer use</a> ·
  <a href="#embodied-action">Embodied action</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#toolkits">Toolkits</a> ·
  <a href="#surveys">Surveys</a>
</p>

## Three starting points

- **Which frames should an agent watch?** Two papers share the name VideoAgent. [Wang et al.](https://arxiv.org/abs/2403.10517) retrieve frames as questions arise. [Fan et al.](https://arxiv.org/abs/2403.11481) build a memory of objects and events. Try both on [LVBench](https://arxiv.org/abs/2406.08035) with the same frame budget and compare answer accuracy.

- **How does an agent know where to click?** [WebVoyager](https://arxiv.org/abs/2401.13919) numbers elements on screenshots. [SeeAct](https://arxiv.org/abs/2401.01614) also uses HTML to identify the target. [VisualWebArena](https://arxiv.org/abs/2401.13649) tests whether an agent can finish a web task that requires visual information.

- **What if a grasp fails?** [AgentChord](https://arxiv.org/abs/2605.11951) plans recovery actions in advance. [FLARE](https://arxiv.org/abs/2608.26645) distinguishes a retry from a reset. [RoboDojo](https://arxiv.org/abs/2607.04434) separates partial progress from task success.

Select a system or benchmark name to open its paper. Years refer to the first arXiv version or the linked proceedings. The CSV files include full paper titles and bilingual descriptions.

<!-- systems -->

## Information access

[Visual search](#visual-search) · [Video search and memory](#video-search-and-memory) · [Charts and documents](#charts-and-documents) · [Visual reasoning and tools](#visual-reasoning-and-tools) · [Audio and speech](#audio-and-speech) · [Visual dialogue](#visual-dialogue)

### Visual search

- **[HyperEyes](https://arxiv.org/abs/2605.07177 "HyperEyes: Dual-Grained Efficiency-Aware Reinforcement Learning for Parallel Multimodal Search Agents")** (2026) · [Repo](https://github.com/DeepExperience/HyperEyes) — Locates multiple targets in an image and searches for them in parallel.
- **[MM-DeepResearch](https://arxiv.org/abs/2603.01050 "MM-DeepResearch: A Simple and Effective Multimodal Agentic Search Baseline")** (2026) · [Repo](https://github.com/HJYao00/MM-DeepResearch) — Learns from tool-use traces to plan searches and combine visual and textual findings.
- **[Neos](https://arxiv.org/abs/2610.17043 "Neos: Learning to Interleave Search and Visual Reasoning")** (2026) · [Repo](https://github.com/Accio-Lab/Neos) — Extracts goal-relevant visual clues from search results to guide the next query.
- **[Vision-DeepResearch](https://arxiv.org/abs/2601.22060 "Vision-DeepResearch: Incentivizing DeepResearch Capability in Multimodal Large Language Models")** (2026) · [Repo](https://github.com/Osilly/Vision-DeepResearch) — Selects regions of a query image for targeted web searches.
- **[VSearcher](https://arxiv.org/abs/2603.02795 "VSearcher: Long-Horizon Multimodal Search Agent via Reinforcement Learning")** (2026) · [Repo](https://github.com/Ruiyang-061X/VSearcher) — Switches between image search, text search and page inspection as evidence accumulates.
- **[WebWatcher](https://arxiv.org/abs/2508.05748 "WebWatcher: Breaking New Frontier of Vision-Language Deep Research Agent")** (2025) · [Repo](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebWatcher) — Combines image and text searches to follow clues across websites.
- **[AVIS](https://arxiv.org/abs/2306.08129 "AVIS: Autonomous Visual Information Seeking with Large Language Model Agent")** (2023) — Chooses the next visual search tool from the question, image and results of previous calls.
- **[Dialog Manager](https://arxiv.org/abs/1805.00145 "Dialog-based Interactive Image Retrieval")** (2018) — Uses comparative feedback on a displayed image to select the next candidate.

### Video search and memory

- **[HAVEN](https://arxiv.org/abs/2601.13719 "Hierarchical Long Video Understanding with Audiovisual Entity Cohesion and Agentic Search")** (2026) · [Project](https://openaccess.thecvf.com/content/CVPR2026/html/Yin_Hierarchical_Long_Video_Understanding_with_Audiovisual_Entity_Cohesion_and_Agentic_CVPR_2026_paper.html) — Links entities across sound and video, then searches a hierarchy of clips for relevant appearances.
- **[MemDreamer](https://arxiv.org/abs/2606.07512 "MemDreamer: Decoupling Perception and Reasoning for Long Video Understanding via Hierarchical Graph Memory and Agentic Retrieval Mechanism")** (2026) · [Project](https://aim-uofa.github.io/MemDreamer/) — Builds a graph from streaming video and traverses it to recover details on demand.
- **[Symphony](https://arxiv.org/abs/2603.17307 "Symphony: A Cognitively-Inspired Multi-Agent System for Long-Video Understanding")** (2026) · [Repo](https://github.com/Haiyang0226/Symphony) — Assigns subtasks to multiple agents that revisit earlier clips to check their reasoning.
- **[AVP](https://arxiv.org/abs/2512.05774 "Active Video Perception: Iterative Evidence Seeking for Agentic Long Video Understanding")** (2025) · [Repo](https://github.com/SalesforceAIResearch/ActiveVideoPerception) — Checks whether the current evidence is sufficient before choosing where and when to look again.
- **[Deep Video Discovery](https://arxiv.org/abs/2505.18079 "Deep Video Discovery: Agentic Search with Tool Use for Long-form Video Understanding")** (2025) · [Repo](https://github.com/microsoft/DeepVideoDiscovery) — Searches indexed clips at several time scales and inspects selected moments in detail.
- **[WorldMM](https://arxiv.org/abs/2512.02425 "WorldMM: Dynamic Multimodal Memory Agent for Long Video Reasoning")** (2025) · [Repo](https://github.com/wgcyeo/WorldMM) — Retrieves visual and textual memories at different time scales to connect events across long recordings.
- **[DoraemonGPT](https://arxiv.org/abs/2401.08392 "DoraemonGPT: Toward Understanding Dynamic Scenes with Large Language Models (Exemplified as A Video Agent)")** (2024) · [Repo](https://github.com/z-x-yang/DoraemonGPT) — Indexes where objects appear and how they change, then queries that memory about video events.
- **[VCA](https://arxiv.org/abs/2412.10471 "VCA: Video Curious Agent for Long Video Understanding")** (2024) — Searches a tree of time intervals to narrow down where an event happened.
- **[VideoAgent (Fan)](https://arxiv.org/abs/2403.11481 "VideoAgent: A Memory-augmented Multimodal Agent for Video Understanding")** (2024) · [Repo](https://github.com/YueFan1014/VideoAgent) — Tracks objects and stores events so later questions can refer back to both.
- **[VideoAgent (Wang)](https://arxiv.org/abs/2403.10517 "VideoAgent: Long-form Video Understanding with Large Language Model as Agent")** (2024) · [Repo](https://github.com/wxh1996/VideoAgent) — Uses what it has seen so far to decide which frames to retrieve next.
- **[VideoLLM-online](https://arxiv.org/abs/2406.11816 "VideoLLM-online: Online Video Large Language Model for Streaming Video")** (2024) · [Repo](https://github.com/showlab/videollm-online) — Updates its responses as events unfold in a live video stream, even without a new question.
- **[Read, Watch, and Move](https://arxiv.org/abs/1901.06829 "Read, Watch, and Move: Reinforcement Learning for Temporally Grounding Natural Language Descriptions in Videos")** (2019) — Adjusts the start and end of a video clip until it matches a sentence.

### Charts and documents

- **[InSight-doc](https://arxiv.org/abs/2608.10628 "InSight-doc: Agentic Visual Perception for Long-Document Understanding")** (2026) · [Repo](https://github.com/m-Just/InSight-doc) — Scans page overviews before zooming into regions that may contain the answer.
- **[ChartAgent](https://arxiv.org/abs/2510.04514 "ChartAgent: A Multimodal Agent for Visually Grounded Reasoning in Complex Chart Question Answering")** (2025) — Crops and annotates a chart to compare values that the chart does not label explicitly.

### Visual reasoning and tools

- **[OpenVLHarness](https://arxiv.org/abs/2610.26860 "OpenVLHarness: Real World Visual Agentic Tool-Use with Multimodal Memory")** (2026) · [Repo](https://github.com/uclanlp/OpenVLHarness) — Keeps visual evidence from multiple tools in memory for later reasoning steps.
- **[MedRAX](https://arxiv.org/abs/2502.02673 "MedRAX: Medical Reasoning Agent for Chest X-ray")** (2025) · [Repo](https://github.com/bowang-lab/MedRAX) — Combines chest X-ray tools for tasks such as locating findings and answering questions.
- **[MMedAgent](https://arxiv.org/abs/2407.02483 "MMedAgent: Learning to Use Medical Tools with Multi-modal Agent")** (2024) · [Repo](https://github.com/Wangyixinxin/MMedAgent) — Chooses specialist tools for different medical images and interprets their outputs.
- **[Visual Sketchpad](https://arxiv.org/abs/2406.09403 "Visual Sketchpad: Sketching as a Visual Chain of Thought for Multimodal Language Models")** (2024) · [Repo](https://github.com/Yushi-Hu/VisualSketchpad) — Draws lines, boxes, and other marks, then inspects the resulting sketch to guide further reasoning.
- **[MM-ReAct](https://arxiv.org/abs/2303.11381 "MM-REACT: Prompting ChatGPT for Multimodal Reasoning and Action")** (2023) · [Repo](https://github.com/microsoft/MM-REACT) — Calls vision tools and uses their text descriptions to decide what to inspect next.
- **[ViperGPT](https://arxiv.org/abs/2303.08128 "ViperGPT: Visual Inference via Python Execution for Reasoning")** (2023) · [Repo](https://github.com/cvlab-columbia/viper) — Writes and runs Python code that calls vision models to answer questions about images or videos.
- **[VisProg](https://arxiv.org/abs/2211.11559 "Visual Programming: Compositional visual reasoning without training")** (2022) · [Repo](https://github.com/allenai/visprog) — Executes modular visual programs that pass intermediate images and detections between operations.

### Audio and speech

- **[AudioToolAgent](https://arxiv.org/abs/2510.02995 "AudioToolAgent: An Agentic Framework for Audio-Language Models")** (2025) · [Repo](https://github.com/GLJS/AudioToolAgent) — Cross-checks transcriptions and audio answers, then asks follow-up questions when the tools disagree.
- **[AudioGPT](https://arxiv.org/abs/2304.12995 "AudioGPT: Understanding and Generating Speech, Music, Sound, and Talking Head")** (2023) · [Repo](https://github.com/AIGC-Audio/AudioGPT) — Routes spoken or typed requests to specialist models for audio understanding and generation.

### Visual dialogue

- **[UniQer](https://arxiv.org/abs/2106.15550 "Unified Questioner Transformer for Descriptive Question Generation in Goal-Oriented Visual Dialogue")** (2021) — Groups candidate objects and asks for details that distinguish one group from another.
- **[VDST](https://arxiv.org/abs/1911.07928 "Visual Dialogue State Tracking for Question Generation")** (2019) · [Repo](https://github.com/xubuvd/guesswhat) — Updates a probability distribution over objects after each answer to guide the next question.
- **[AQM](https://arxiv.org/abs/1802.03881 "Answerer in Questioner&#x27;s Mind: Information Theoretic Approach to Goal-Oriented Visual Dialog")** (2018) — Predicts how a partner might answer and asks the question that best distinguishes the candidates.
- **[GDSE](https://arxiv.org/abs/1809.03408 "Beyond task success: A closer look at jointly learning to see, ask, and GuessWhat")** (2018) — Shares one dialogue state between the next question and the final object prediction.
- **[Q-Bot + A-Bot](https://arxiv.org/abs/1703.06585 "Learning Cooperative Visual Dialog Agents with Deep Reinforcement Learning")** (2017) · [Repo](https://github.com/batra-mlp-lab/visdial-rl) — Trains two agents to exchange questions and answers so one can identify an unseen image.
- **[QGen](https://arxiv.org/abs/1703.05423 "End-to-end optimization of goal-driven and visually grounded dialogue systems")** (2017) — After each answer, decides whether to ask another question or let a partner guess the object.

[Back to top ↑](#awesome-multimodal-agent)

## Computer use

[Web navigation](#web-navigation) · [Desktop agents](#desktop-agents) · [Mobile apps](#mobile-apps) · [Image creation and editing](#image-creation-and-editing)

### Web navigation

- **[SkillWeaver](https://arxiv.org/abs/2504.07079 "SkillWeaver: Web Agents can Self-Improve by Discovering and Honing Skills")** (2025) · [Repo](https://github.com/OSU-NLP-Group/SkillWeaver) — Explores websites to discover, test and refine reusable skills.
- **[WALT](https://arxiv.org/abs/2510.01524 "WALT: Web Agents that Learn Tools")** (2025) · [Repo](https://github.com/SalesforceAIResearch/WALT) — Turns website functions such as filtering and sorting into tools an agent can call again.
- **[SeeAct](https://arxiv.org/abs/2401.01614 "GPT-4V(ision) is a Generalist Web Agent, if Grounded")** (2024) · [Repo](https://github.com/OSU-NLP-Group/SeeAct) — Combines page screenshots with HTML structure to match planned actions to specific web elements.
- **[WebDreamer](https://arxiv.org/abs/2411.06559 "Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents")** (2024) · [Repo](https://github.com/OSU-NLP-Group/WebDreamer) — Predicts the outcomes of possible browser actions and ranks them before acting.
- **[WebVoyager](https://arxiv.org/abs/2401.13919 "WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models")** (2024) · [Repo](https://github.com/MinorJerry/WebVoyager) — Chooses browser actions from screenshots with numbered page elements.
- **[Pix2Act](https://arxiv.org/abs/2306.00245 "From Pixels to UI Actions: Learning to Follow Instructions via Graphical User Interfaces")** (2023) — Reads the instruction and page directly from pixels to decide where to click, type or scroll.
- **[WebGUM](https://arxiv.org/abs/2305.11854 "Multimodal Web Navigation with Instruction-Finetuned Foundation Models")** (2023) — Combines screenshots and HTML to select the next step on a website.
- **[CC-Net](https://arxiv.org/abs/2202.08137 "A data-driven approach for learning to control computers")** (2022) — Learns mouse and keyboard actions from demonstrations and interaction with browser tasks.
- **[WebShop IL+RL](https://arxiv.org/abs/2207.01206 "WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents")** (2022) · [Repo](https://github.com/princeton-nlp/WebShop) — Searches a simulated store and checks product images, descriptions and options against a shopping request.
- **[World of Bits](https://proceedings.mlr.press/v70/shi17a.html "World of Bits: An Open-Domain Platform for Web-Based Agents")** (2017) — Reads screen pixels and task text to choose mouse and keyboard actions in a browser.

### Desktop agents

- **[Agent S4](https://arxiv.org/abs/2610.28601 "Evolving Agent Interfaces")** (2026) · [Repo](https://github.com/simular-ai/Agent-S) — Revises tools and usage instructions after reviewing how other agents completed desktop tasks.
- **[Agent S2](https://arxiv.org/abs/2504.00906 "Agent S2: A Compositional Generalist-Specialist Framework for Computer Use Agents")** (2025) · [Repo](https://github.com/simular-ai/Agent-S) — Selects specialist models for subtasks such as grounding actions on desktop and mobile interfaces.
- **[Agent S3](https://arxiv.org/abs/2510.02250 "Scaling Agents for Computer Use")** (2025) · [Repo](https://github.com/simular-ai/Agent-S) — Switches between GUI actions and code, checking the workspace for signs of progress.
- **[CoAct-1](https://arxiv.org/abs/2508.03923 "CoAct-1: Computer-using Multi-Agent System with Coding Actions")** (2025) · [Repo](https://github.com/SalesforceAIResearch/CoAct-1) — Pairs a GUI agent with a coding agent so each can inspect the other's changes.
- **[UFO2](https://arxiv.org/abs/2504.14603 "UFO2: The Desktop AgentOS")** (2025) · [Repo](https://github.com/microsoft/UFO) — Routes Windows tasks to app-specific agents that combine interface controls with application APIs.
- **[UI-TARS](https://arxiv.org/abs/2501.12326 "UI-TARS: Pioneering Automated GUI Interaction with Native Agents")** (2025) · [Repo](https://github.com/bytedance/UI-TARS) — Predicts clicks, keystrokes, and other interface actions directly from screenshots and interaction history.
- **[Agent S](https://arxiv.org/abs/2410.08164 "Agent S: An Open Agentic Framework that Uses Computers Like a Human")** (2024) · [Repo](https://github.com/simular-ai/Agent-S) — Uses past experience to split desktop tasks into subtasks and locate controls on screen.
- **[Cradle](https://arxiv.org/abs/2403.03186 "Cradle: Empowering Foundation Agents Towards General Computer Control")** (2024) · [Repo](https://github.com/BAAI-Agents/Cradle) — Turns screenshots and high-level plans into executable keyboard and mouse commands for games and applications.
- **[CogAgent](https://arxiv.org/abs/2312.08914 "CogAgent: A Visual Language Model for GUI Agents")** (2023) · [Repo](https://github.com/zai-org/CogVLM) — Combines high- and low-resolution screen views to locate small controls and predict interface actions.

### Mobile apps

- **[EAM](https://arxiv.org/abs/2605.12294 "Executable Agentic Memory for GUI Agent")** (2026) · [Repo](https://github.com/ZeruiQin/EAM) — Searches a graph of saved routines to execute groups of interface actions together.
- **[SE-GA](https://arxiv.org/abs/2605.16883 "SE-GA: Memory-Augmented Self-Evolution for GUI Agents")** (2026) · [Repo](https://github.com/jinshilong-dev/SE-GA) — Retrieves relevant past interactions during a task and updates memory for future runs.
- **[Mobile-Agent-E](https://arxiv.org/abs/2501.11733 "Mobile-Agent-E: Self-Evolving Mobile Assistant for Complex Tasks")** (2025) · [Repo](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-E) — Checks screen changes after actions and reuses lessons from earlier mobile tasks.
- **[Mobile-Agent](https://arxiv.org/abs/2401.16158 "Mobile-Agent: Autonomous Multi-Modal Mobile Device Agent with Visual Perception")** (2024) · [Repo](https://github.com/X-PLUG/MobileAgent) — Locates text and icons in phone screenshots to plan and execute navigation across apps.
- **[Mobile-Agent-v2](https://arxiv.org/abs/2406.01014 "Mobile-Agent-v2: Mobile Device Operation Assistant with Effective Navigation via Multi-Agent Collaboration")** (2024) · [Repo](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v2) — Shares the screen and action history across agents responsible for planning, decisions and reflection.
- **[AppAgent](https://arxiv.org/abs/2312.13771 "AppAgent: Multimodal Agents as Smartphone Users")** (2023) · [Repo](https://github.com/TencentQQGYLab/AppAgent) — Learns what phone controls do through exploration or demonstrations and records the results for later tasks.

### Image creation and editing

- **[PaperBanana](https://arxiv.org/abs/2601.23265 "PaperBanana: Automating Academic Illustration for AI Scientists")** (2026) · [Repo](https://github.com/dwzhu-pku/PaperBanana) — Coordinates agents that plan, draw and critique scientific illustrations.
- **[CompAgent](https://arxiv.org/abs/2401.15688 "Divide and Conquer: Language Models can Plan and Self-Correct for Compositional Text-to-Image Generation")** (2024) · [Project](https://zhenyuw16.github.io/CompAgent/) — Breaks a scene into objects, plans their layout and edits the composite image.
- **[GenArtist](https://arxiv.org/abs/2407.05600 "GenArtist: Multimodal LLM as an Agent for Unified Image Generation and Editing")** (2024) · [Repo](https://github.com/zhenyuw16/GenArtist) — Selects image generation and editing tools, then checks the output before the next edit.
- **[Idea2Img](https://arxiv.org/abs/2310.08541 "Idea2Img: Iterative Self-Refinement with GPT-4V(ision) for Automatic Image Design and Generation")** (2023) · [Repo](https://github.com/zyang-ur/idea2img) — Compares draft images with a multimodal brief and revises the generation prompt.
- **[Visual ChatGPT](https://arxiv.org/abs/2303.04671 "Visual ChatGPT: Talking, Drawing and Editing with Visual Foundation Models")** (2023) · [Repo](https://github.com/chenfei-wu/TaskMatrix) — Chains visual tools to generate or edit images over several turns of conversation.
- **[Talk-to-Edit](https://arxiv.org/abs/2109.04425 "Talk-to-Edit: Fine-Grained Facial Editing via Dialog")** (2021) · [Repo](https://github.com/yumingj/Talk-to-Edit) — Checks facial attributes after each edit and asks the user to clarify ambiguous requests.
- **[CoDraw](https://arxiv.org/abs/1712.05558 "CoDraw: Collaborative Drawing as a Testbed for Grounded Goal-driven Communication")** (2017) · [Repo](https://github.com/facebookresearch/codraw-models) — Places and adjusts objects on a shared canvas in response to a partner's instructions.

[Back to top ↑](#awesome-multimodal-agent)

## Embodied action

[Navigation](#navigation) · [Household tasks and games](#household-tasks-and-games) · [Manipulation and recovery](#manipulation-and-recovery) · [Vision-language-action policies](#vision-language-action-policies) · [Multi-agent cooperation](#multi-agent-cooperation)

### Navigation

- **[AgentVLN](https://arxiv.org/abs/2603.17670 "AgentVLN: Towards Agentic Vision-and-Language Navigation")** (2026) · [Repo](https://github.com/Allenxinn/AgentVLN) — Retrieves navigation skills and projects map waypoints onto the current camera view.
- **[HarnessVLN](https://arxiv.org/abs/2609.15195 "HarnessVLN: Unifying Training-Free Embodied Navigation through an Agent Harness")** (2026) · [Repo](https://github.com/AgibotGeneral/HarnessVLN) — Checks proposed moves against the scene geometry and progress toward the current subgoal.
- **[HSGM](https://arxiv.org/abs/2606.00095 "Bridging the 2D-3D Gap: A Hierarchical Semantic-Geometric Map for Vision Language Navigation")** (2026) · [Repo](https://github.com/Teacher-Tom/HSGM_public) — Combines geometry and object semantics in a map that persists across viewpoints.
- **[NavGPT-3](https://arxiv.org/abs/2610.10787 "NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime")** (2026) · [Repo](https://github.com/metacognitionai/NavGPT-3) — Schedules reasoning, movement and monitoring separately so unexpected events can interrupt motion.
- **[ProCompNav](https://arxiv.org/abs/2605.06223 "ProCompNav: Proactive Instance Navigation with Comparative Judgment for Ambiguous User Queries")** (2026) · [Repo](https://github.com/ml-postech/ProCompNav) — Asks a person to compare similar objects until it identifies the intended destination.
- **[ASCENT](https://arxiv.org/abs/2505.23019 "Stairway to Success: An Online Floor-Aware Zero-Shot Object-Goal Navigation Framework via LLM-Driven Coarse-to-Fine Exploration")** (2025) · [Repo](https://github.com/Zeying-Gong/ascent) — Maps stairs and connections between floors as it searches a building for an object.
- **[DreamNav](https://arxiv.org/abs/2509.11197 "DreamNav: A Trajectory-Based Imaginative Framework for Zero-Shot Vision-and-Language Navigation")** (2025) · [Repo](https://github.com/Yunheng-Wang/DreamNav) — Predicts and ranks candidate trajectories from an egocentric view and a route instruction.
- **[VLFM](https://arxiv.org/abs/2312.03275 "VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation")** (2023) · [Repo](https://github.com/rai-opensource/vlfm) — Scores the edges of explored space using vision and language to search for a target object.
- **[SAVi](https://arxiv.org/abs/2012.11583 "Semantic Audio-Visual Navigation")** (2020) · [Repo](https://github.com/facebookresearch/sound-spaces) — Remembers visual and acoustic cues to navigate toward an object after its sound stops.
- **[VLN-CE CMA](https://arxiv.org/abs/2004.02857 "Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments")** (2020) · [Repo](https://github.com/jacobkrantz/VLN-CE) — Aligns route instructions with visual observations to move and turn in continuous space.
- **[EnvDrop](https://arxiv.org/abs/1904.04195 "Learning to Navigate Unseen Environments: Back Translation with Environmental Dropout")** (2019) · [Repo](https://github.com/airsplay/R2R-EnvDrop) — Learns to follow directions in unfamiliar buildings by masking parts of the visual scene during training.
- **[Speaker-Follower](https://arxiv.org/abs/1806.02724 "Speaker-Follower Models for Vision-and-Language Navigation")** (2018) · [Repo](https://github.com/ronghanghu/speaker_follower) — Ranks possible routes by how well a speaker model could describe them with the given instruction.
- **[R2R Seq2Seq](https://arxiv.org/abs/1711.07280 "Vision-and-Language Navigation: Interpreting visually-grounded navigation instructions in real environments")** (2017) · [Repo](https://github.com/peteanderson80/Matterport3DSimulator/tree/master/tasks/R2R) — Follows a route description by selecting the next viewpoint from indoor panoramas.

### Household tasks and games

- **[JARVIS-1](https://arxiv.org/abs/2311.05997 "JARVIS-1: Open-World Multi-task Agents with Memory-Augmented Multimodal Language Models")** (2023) · [Repo](https://github.com/CraftJarvis/JARVIS-1) — Retrieves prior Minecraft experiences to plan new tasks from game images and instructions.
- **[STEVE-1](https://arxiv.org/abs/2306.00937 "STEVE-1: A Generative Model for Text-to-Behavior in Minecraft")** (2023) · [Repo](https://github.com/Shalev-Lifshitz/STEVE-1) — Follows text or visual instructions in Minecraft using screen pixels and low-level mouse and keyboard controls.
- **[LLM-Planner](https://arxiv.org/abs/2212.04088 "LLM-Planner: Few-Shot Grounded Planning for Embodied Agents with Large Language Models")** (2022) · [Repo](https://github.com/OSU-NLP-Group/LLM-Planner) — Revises household subgoals when newly observed objects change what the agent can do.
- **[FILM](https://arxiv.org/abs/2110.07342 "FILM: Following Instructions in Language with Modular Methods")** (2021) · [Repo](https://github.com/soyeonm/FILM) — Maps a home while executing an ordered sequence of object interactions.
- **[HLSM](https://arxiv.org/abs/2107.05612 "A Persistent Spatial Semantic Representation for High-level Natural Language Instruction Execution")** (2021) · [Repo](https://github.com/valtsblukis/hlsm) — Builds a persistent spatial map so a planner can direct low-level household skills.
- **[BUTLER](https://arxiv.org/abs/2010.03768 "ALFWorld: Aligning Text and Embodied Environments for Interactive Learning")** (2020) · [Repo](https://github.com/alfworld/alfworld) — Learns household routines in text environments and transfers them to a visual simulator.

### Manipulation and recovery

- **[AgentChord](https://arxiv.org/abs/2605.11951 "From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation")** (2026) · [Repo](https://github.com/EDEM-AI/AgentChord) — Prepares recovery branches in a task graph before execution so the robot can react to failures.
- **[FLARE](https://arxiv.org/abs/2608.26645 "FLARE: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation")** (2026) · [Project](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_FLARE_A_Failure-Aware_Framework_for_Autonomous_Correction_and_Recovery_in_CVPR_2026_paper.html) — Retries small deviations and invokes reset skills when a failure changes the scene.
- **[RoboClaw](https://arxiv.org/abs/2603.11558 "RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks")** (2026) · [Repo](https://github.com/RoboClaw-Robotics/RoboClaw) — Checks each skill and chooses whether to continue, retry, recover or ask for help.
- **[OmniManip](https://arxiv.org/abs/2501.03841 "OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints")** (2025) · [Project](https://omnimanip.github.io/) — Tracks object poses and selects new motions when the current plan violates constraints.
- **[ReKep](https://arxiv.org/abs/2409.01652 "ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation")** (2024) · [Repo](https://github.com/huangwl18/ReKep) — Tracks 3D keypoints and plans motions that satisfy geometric constraints between them.
- **[VADER](https://arxiv.org/abs/2405.16021 "VADER: Visual Affordance Detection and Error Recovery for Multi Robot Human Collaboration")** (2024) · [Project](https://google-vader.github.io/) — Detects execution failures and requests help from a human or another robot.
- **[VLMPC](https://arxiv.org/abs/2407.09829 "VLMPC: Vision-Language Model Predictive Control for Robotic Manipulation")** (2024) · [Repo](https://github.com/PPjmchen/VLMPC) — Predicts the visual effects of candidate action sequences and replans after each observation.
- **[VoxPoser](https://arxiv.org/abs/2307.05973 "VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models")** (2023) · [Repo](https://github.com/HuangWL18/VoxPoser) — Turns language and visual observations into 3D value maps for planning robot motion.
- **[Inner Monologue](https://arxiv.org/abs/2207.05608 "Inner Monologue: Embodied Reasoning through Planning with Language Models")** (2022) · [Project](https://innermonologue.github.io/) — Feeds scene descriptions and success signals back to the planner after each skill.
- **[SayCan](https://arxiv.org/abs/2204.01691 "Do As I Can, Not As I Say: Grounding Language in Robotic Affordances")** (2022) · [Repo](https://github.com/google-research/google-research/tree/master/saycan) — Weighs a skill's relevance to the instruction against the robot's ability to execute it.

### Vision-language-action policies

- **[π0.5](https://arxiv.org/abs/2504.16054 "π₀.₅: a Vision-Language-Action Model with Open-World Generalization")** (2025) · [Repo](https://github.com/Physical-Intelligence/openpi) — Predicts subtasks and motor actions to carry out household chores in unfamiliar homes.
- **[Octo](https://arxiv.org/abs/2405.12213 "Octo: An Open-Source Generalist Robot Policy")** (2024) · [Repo](https://github.com/octo-models/octo) — Controls robot manipulators using either a natural language instruction or an image of the desired outcome.
- **[OpenVLA](https://arxiv.org/abs/2406.09246 "OpenVLA: An Open-Source Vision-Language-Action Model")** (2024) · [Repo](https://github.com/openvla/openvla) — Converts a camera image and a language instruction into tokenized robot actions for manipulation.
- **[π0](https://arxiv.org/abs/2410.24164 "π₀: A Vision-Language-Action Flow Model for General Robot Control")** (2024) · [Repo](https://github.com/Physical-Intelligence/openpi) — Uses flow matching to generate short sequences of robot actions from camera views, robot state, and language.
- **[RT-2](https://arxiv.org/abs/2307.15818 "RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control")** (2023) · [Project](https://robotics-transformer2.github.io/) — Represents robot actions as text tokens to transfer visual knowledge from the web to manipulation.
- **[RT-1](https://arxiv.org/abs/2212.06817 "RT-1: Robotics Transformer for Real-World Control at Scale")** (2022) · [Repo](https://github.com/google-research/robotics_transformer) — Maps recent camera frames and a language instruction to discrete robot arm, gripper, and base commands.

### Multi-agent cooperation

- **[Multi-robot manipulation (He et al.)](https://arxiv.org/abs/2607.06990 "A Closed-Loop Multi-Agent Framework for Robust Multi-Robot Manipulation")** (2026) · [Project](https://roboticsproceedings.org/rss22/p036.html) — Coordinates robots across workspaces and checks the result of each manipulation step.
- **[COMBO](https://arxiv.org/abs/2404.10775 "COMBO: Compositional World Models for Embodied Multi-Agent Cooperation")** (2024) · [Repo](https://github.com/UMass-Embodied-AGI/COMBO) — Predicts how the scene will change under joint actions before teammates commit to a plan.
- **[CoELA](https://arxiv.org/abs/2307.02485 "Building Cooperative Embodied Agents Modularly with Large Language Models")** (2023) · [Repo](https://github.com/UMass-Embodied-AGI/CoELA) — Exchanges messages with a human or another agent to coordinate work from different viewpoints.

[Back to top ↑](#awesome-multimodal-agent)

<!-- /systems -->

## Benchmarks

Match the metric to the question. [ScreenSpot](https://arxiv.org/abs/2401.10935) checks a click location, [AndroidControl](https://arxiv.org/abs/2406.03679) checks the next action and [AndroidWorld](https://arxiv.org/abs/2405.14573) checks the resulting app state. For navigation, **SPL** weights success by path length.

<!-- benchmarks -->

### Information access benchmarks

| Benchmark | Task and metric |
| --- | --- |
| [BrowseComp-V³](https://arxiv.org/abs/2602.12876 "BrowseComp-V³: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents")<br>(2026) · [Repo](https://github.com/Halcyon-Zhang/BrowseComp-V3) | Combine visual and textual evidence across web pages<br>*Accuracy and subgoal scores* |
| [CruxSearch](https://arxiv.org/abs/2612.02042 "CruxSearch: Benchmarking Reasoning-Intensive Multimodal Agentic Search")<br>(2026) · [Repo](https://github.com/cruxsearch/CruxSearch) | Resolve conflicting visual clues through web searches<br>*Answer accuracy* |
| [BrowseComp-VL](https://arxiv.org/abs/2508.05748 "WebWatcher: Breaking New Frontier of Vision-Language Deep Research Agent")<br>(2025) · [Repo](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebWatcher) | Trace an answer across images and text on multiple websites<br>*Answer accuracy* |
| [MMSearch-Plus](https://arxiv.org/abs/2508.21475 "MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents")<br>(2025) · [Repo](https://github.com/mmsearch-plus/MMSearch-Plus) | Follow small visual clues and verify their sources on the web<br>*Answer accuracy* |
| [MMSearch](https://arxiv.org/abs/2409.12959 "MMSearch: Benchmarking the Potential of Large Models as Multi-modal Search Engines")<br>(2024) · [Repo](https://github.com/CaraJ7/MMSearch) | Reformulate queries, rank web results and summarize findings<br>*Weighted task score* |
| [EgoBench](https://arxiv.org/abs/2605.27820 "EgoBench: An Interactive Egocentric Multimodal Benchmark for Tool-Using Agents")<br>(2026) · [Repo](https://github.com/Wind-Flipped/EgoBench) | Use first-person video, tools and user feedback to complete requests<br>*Joint success rate* |
| [LVBench](https://arxiv.org/abs/2406.08035 "LVBench: An Extreme Long Video Understanding Benchmark")<br>(2024) · [Repo](https://github.com/zai-org/LVBench) | Retrieve details and connect events across hour-long videos<br>*Answer accuracy* |
| [Video-MME](https://arxiv.org/abs/2405.21075 "Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis")<br>(2024) · [Repo](https://github.com/MME-Benchmarks/Video-MME) | Answer questions about short, medium and long videos<br>*Answer accuracy* |
| [MKA](https://arxiv.org/abs/2611.25228 "MKA: Evaluating Multimodal Knowledge Agents on end-to-end professional tasks")<br>(2026) · [Data](https://huggingface.co/datasets/google/multimodal-knowledge-agent) | Turn diagrams, maps and other visual documents into work products<br>*Weighted satisfaction rate* |
| [Omni-Workspace](https://arxiv.org/abs/2611.19202 "Omni-Workspace: Benchmarking Omni-Modal AI Assistants on Multimodal Workspace Tasks")<br>(2026) | Combine files and external sources into a requested deliverable<br>*Task score* |
| [AgentVista](https://arxiv.org/abs/2602.23166 "AgentVista: Evaluating Multimodal Agents in Ultra-Challenging Realistic Visual Scenarios")<br>(2026) · [Repo](https://github.com/hkust-nlp/AgentVista) | Use tools to resolve detailed visual questions about real situations<br>*Answer accuracy* |
| [MMDeepResearch-Bench](https://arxiv.org/abs/2601.12346 "MMDeepResearch-Bench: A Benchmark for Multimodal Deep Research Agents")<br>(2026) · [Repo](https://github.com/AIoT-MLSys-Lab/MMDeepResearch-Bench) | Write research reports that cite sources for visual and textual claims<br>*Report quality* |
| [M³-Bench](https://arxiv.org/abs/2511.17729 "M³-Bench: Multi-Modal, Multi-Hop, Multi-Threaded Tool-Using MLLM Agent Benchmark")<br>(2025) · [Repo](https://github.com/EtaYang10th/Open-M3-Bench) | Pass results between tools in branching multimodal workflows<br>*Task completion* |
| [COMMA](https://arxiv.org/abs/2410.07553 "COMMA: A Communicative Multimodal Multi-Agent Benchmark")<br>(2024) · [Repo](https://github.com/tossowski/COMMA) | Solve puzzles by exchanging clues with a partner who sees different information<br>*Success rate* |
| [GAIA](https://arxiv.org/abs/2311.12983 "GAIA: a benchmark for General AI Assistants")<br>(2023) · [Data](https://huggingface.co/datasets/gaia-benchmark/GAIA) | Combine browsing, file inspection and tool use to answer real-world questions<br>*Answer accuracy* |
| [Audio2Tool](https://arxiv.org/abs/2604.22821 "Audio2Tool: Speak, Call, Act -- A Dataset for Benchmarking Speech Tool Use")<br>(2026) · [Repo](https://github.com/audio2tool/Audio2Tool) | Translate spoken requests into tool calls and their arguments<br>*Tool accuracy and argument F1* |

[Back to top ↑](#awesome-multimodal-agent)

### Computer use benchmarks

| Benchmark | Task and metric |
| --- | --- |
| [Online-Mind2Web](https://arxiv.org/abs/2504.01382 "An Illusion of Progress? Assessing the Current State of Web Agents")<br>(2025) · [Repo](https://github.com/OSU-NLP-Group/Online-Mind2Web) | Complete requests on live websites<br>*Task success* |
| [VisualWebArena](https://arxiv.org/abs/2401.13649 "VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks")<br>(2024) · [Repo](https://github.com/web-arena-x/visualwebarena) | Use visual cues to shop, browse classifieds and interact on forums<br>*Task success* |
| [WorkArena](https://arxiv.org/abs/2403.07718 "WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?")<br>(2024) · [Repo](https://github.com/ServiceNow/WorkArena) | Find records, fill forms and use knowledge bases in ServiceNow<br>*Task success* |
| [WorkArena++](https://arxiv.org/abs/2407.05291 "WorkArena++: Towards Compositional Planning and Reasoning-based Common Knowledge Work Tasks")<br>(2024) · [Repo](https://github.com/ServiceNow/WorkArena) | Chain ServiceNow tasks into workflows that require planning<br>*Task success* |
| [WebArena](https://arxiv.org/abs/2307.13854 "WebArena: A Realistic Web Environment for Building Autonomous Agents")<br>(2023) · [Repo](https://github.com/web-arena-x/webarena) | Carry out tasks on self-hosted replicas of everyday websites<br>*Task success* |
| [OSWorld 2.0](https://arxiv.org/abs/2606.29537 "OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks")<br>(2026) · [Repo](https://github.com/xlang-ai/OSWorld-V2) | Complete lengthy desktop workflows with changing application state<br>*Completion and partial score* |
| [ScienceBoard](https://arxiv.org/abs/2505.19897 "ScienceBoard: Evaluating Multimodal Autonomous Agents in Realistic Scientific Workflows")<br>(2025) · [Repo](https://github.com/OS-Copilot/ScienceBoard) | Run scientific workflows with specialized desktop software<br>*Task success* |
| [CRAB](https://arxiv.org/abs/2407.01511 "CRAB: Cross-environment Agent Benchmark for Multimodal Language Model Agents")<br>(2024) · [Repo](https://github.com/camel-ai/crab) | Coordinate actions across an Android phone and an Ubuntu desktop<br>*Completion ratio* |
| [OSWorld](https://arxiv.org/abs/2404.07972 "OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments")<br>(2024) · [Repo](https://github.com/xlang-ai/OSWorld) | Operate desktop apps and files in a real operating system<br>*Task success* |
| [Windows Agent Arena](https://arxiv.org/abs/2409.08264 "Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale")<br>(2024) · [Repo](https://github.com/microsoft/WindowsAgentArena) | Use Windows applications to carry out desktop requests<br>*Task success* |
| [AndroidControl](https://arxiv.org/abs/2406.03679 "On the Effects of Data Scale on UI Control Agents")<br>(2024) · [Repo](https://github.com/google-research/google-research/tree/master/android_control) | Predict the next Android action from a screenshot and instructions<br>*Step accuracy* |
| [AndroidWorld](https://arxiv.org/abs/2405.14573 "AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents")<br>(2024) · [Repo](https://github.com/google-research/android_world) | Complete tasks in Android apps with randomized starting conditions<br>*Task success* |
| [ScreenSpot-Pro](https://arxiv.org/abs/2504.07981 "ScreenSpot-Pro: GUI Grounding for Professional High-Resolution Computer Use")<br>(2025) · [Repo](https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding) | Pinpoint small controls in high-resolution professional software screenshots<br>*Click accuracy* |
| [ScreenSpot](https://arxiv.org/abs/2401.10935 "SeeClick: Harnessing GUI Grounding for Advanced Visual GUI Agents")<br>(2024) · [Repo](https://github.com/njucckevin/SeeClick) | Locate a named control in a mobile, desktop or browser screenshot<br>*Click accuracy* |
| [PSBench](https://proceedings.mlr.press/v306/zhang26x.html "PSBench: Editing Image via GUI Agents in Photoshop")<br>(2026) · [Repo](https://github.com/zyn1216/PSBench) | Edit images through Photoshop menus, layers and filters<br>*Rubric score* |
| [SciVisAgentBench](https://arxiv.org/abs/2603.29139 "SciVisAgentBench: A Benchmark for Evaluating Scientific Data Analysis and Visualization Agents")<br>(2026) · [Repo](https://github.com/KuangshiAi/SciVisAgentBench) | Analyze scientific data and generate visualizations with software tools<br>*Task score* |

[Back to top ↑](#awesome-multimodal-agent)

### Embodied action benchmarks

| Benchmark | Task and metric |
| --- | --- |
| [ObjectNav (HM3D)](https://arxiv.org/abs/2210.05633 "Habitat-Matterport 3D Semantics Dataset")<br>(2022) · [Repo](https://github.com/facebookresearch/habitat-lab) | Find an object of the requested category in a scanned indoor scene<br>*Success and SPL* |
| [R2R-CE](https://arxiv.org/abs/2004.02857 "Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments")<br>(2020) · [Repo](https://github.com/jacobkrantz/VLN-CE) | Follow route instructions using low-level movement in continuous space<br>*Success and SPL* |
| [SoundSpaces](https://arxiv.org/abs/1912.11474 "SoundSpaces: Audio-Visual Navigation in 3D Environments")<br>(2019) · [Repo](https://github.com/facebookresearch/sound-spaces) | Find a sound source by combining visual and acoustic cues<br>*SPL* |
| [Room-to-Room](https://arxiv.org/abs/1711.07280 "Vision-and-Language Navigation: Interpreting visually-grounded navigation instructions in real environments")<br>(2017) · [Repo](https://github.com/peteanderson80/Matterport3DSimulator) | Follow natural language directions between indoor panoramas<br>*Navigation success* |
| [EmbodiedBench](https://arxiv.org/abs/2502.09560 "EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents")<br>(2025) · [Repo](https://github.com/EmbodiedBench/EmbodiedBench) | Plan household tasks, navigate and manipulate objects from visual observations<br>*Task success* |
| [BEHAVIOR-1K](https://proceedings.mlr.press/v205/li23a.html "BEHAVIOR-1K: A Benchmark for Embodied AI with 1,000 Everyday Activities and Realistic Simulation")<br>(2023) · [Repo](https://github.com/StanfordVL/BEHAVIOR-1K) | Perform everyday activities such as cooking and cleaning in simulation<br>*Task score* |
| [ALFRED](https://arxiv.org/abs/1912.01734 "ALFRED: A Benchmark for Interpreting Grounded Instructions for Everyday Tasks")<br>(2019) · [Repo](https://github.com/askforalfred/alfred) | Follow household instructions by navigating rooms and changing object states<br>*Success and goal conditions* |
| [RoboDojo](https://arxiv.org/abs/2607.04434 "RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies")<br>(2026) · [Repo](https://github.com/RoboDojo-Benchmark/RoboDojo) | Execute manipulation tasks in simulation and on physical robots<br>*Mean progress and success rate* |
| [RoboTwin 2.0](https://arxiv.org/abs/2506.18088 "RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robot")<br>(2025) · [Repo](https://github.com/RoboTwin-Platform/RoboTwin) | Coordinate two robot arms under varied visual and spatial conditions<br>*Task success* |
| [RoboCasa](https://arxiv.org/abs/2406.02523 "RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots")<br>(2024) · [Repo](https://github.com/robocasa/robocasa) | Manipulate appliances and objects in simulated kitchens<br>*Task success* |
| [LIBERO](https://arxiv.org/abs/2306.03310 "LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning")<br>(2023) · [Repo](https://github.com/Lifelong-Robot-Learning/LIBERO) | Transfer manipulation skills across objects, layouts and goals<br>*Task success* |
| [CoEmbod](https://aclanthology.org/2026.emnlp-main.2247/ "CoEmbod: A Long-Horizon Benchmark for Multi-Agent Embodied Cooperation with Diverse Inter-Agent Dependencies")<br>(2026) | Divide dependent household tasks between two robots with a limited action budget<br>*Budgeted cooperative success* |
| [RoboFactory](https://arxiv.org/abs/2503.16408 "RoboFactory: Exploring Embodied Agent Collaboration with Compositional Constraints")<br>(2025) · [Repo](https://github.com/MARS-EAI/RoboFactory) | Coordinate robot arms under shared physical constraints<br>*Task success* |

[Back to top ↑](#awesome-multimodal-agent)

<!-- /benchmarks -->

## Toolkits

- [BrowserGym](https://github.com/ServiceNow/BrowserGym) provides a common interface for running browser agents on several web benchmarks.
- [AI2-THOR](https://github.com/allenai/ai2thor) lets an agent move through indoor scenes and interact with objects such as drawers and appliances.
- [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) supports training and evaluating embodied agents on navigation and rearrangement tasks.
- [LeRobot](https://github.com/huggingface/lerobot) provides tools for recording demonstrations, training robot policies and running them on hardware.

## Surveys

- **Interaction** · [Agent AI: Surveying the Horizons of Multimodal Interaction](https://arxiv.org/abs/2401.03568) (2024)
- **Agent design** · [A Survey on Agentic Multimodal Large Language Models](https://arxiv.org/abs/2510.10991) (2025)
- **Interfaces** · [GUI Agents: A Survey](https://aclanthology.org/2025.findings-acl.1158/) (2025)
- **Modalities** · [A Survey on Foundations and Frontiers of Multimodal Agentic Frameworks: Techniques and Applications](https://arxiv.org/abs/2608.20379) (2026)
- **Robotics** · [Multimodal Embodied Agents: A Unified Capability-centric Perspective from Computer-Use to Robot-Use](https://arxiv.org/abs/2610.30108) (2026)

## Contribute

[Suggest a paper or report a broken link](https://github.com/YongLD/Awesome-Multimodal-Agent/issues/new). For a new system, include a public paper and one example of how an observation changes its next action. Pull requests are welcome. See the [contribution guide](CONTRIBUTING.md).

[Back to top ↑](#awesome-multimodal-agent)
