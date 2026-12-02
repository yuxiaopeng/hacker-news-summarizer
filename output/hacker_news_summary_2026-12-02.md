# Hacker News 热门文章摘要 (2026-12-02)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. CellGemma：旨在加速新型癌症疗法研发的模型

**原文标题**: CellGemma – Model built to help accelerate discovery of new cancer therapies

**原文链接**: [https://deepmind.google/models/gemma/cellgemma/](https://deepmind.google/models/gemma/cellgemma/)

**CellGemma** 是一款旨在加速癌症疗法发现的新型 AI 模型。该模型基于 **Gemma 4 E4B 架构**构建，并针对低计算占用进行了优化，使生物学研究人员能够快速且经济地开展大规模虚拟筛选。

CellGemma 的一个关键优势在于其易用性；它可以在**单台现代工作站 GPU** 上直接运行，让全球科学家无需依赖昂贵的大规模计算基础设施，即可进行复杂的药物研发研究。

---

## 2. 不要相信这样说话的人

**原文标题**: Don't Trust People Who Talk Like This

**原文链接**: [https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this)

在《别相信这么说话的人》一文中，特德·乔亚批判了技术驱动型高管对创意产业的掌控，指出这些人将商业黑话置于艺术完整性之上。以大卫·埃里森收购派拉蒙/华纳兄弟事件为切入点，乔亚认为，现代好莱坞语言中充斥着“垂直领域”、“内容引擎”和“线性资产组合”等术语，这预示着一种危险的艺术去人性化倾向。

乔亚将这种技术官僚式的词汇与历史上对创造力的敬畏进行了对比。莎士比亚和毕加索等大师将艺术视为一种“神圣的疯狂”或缪斯的馈赠，而当今的CEO们却将其视为待优化的“内容”。这种转变反映出一种将艺术家视为碍手的“人力资本”的心态，认为其应当被缩减或由人工智能取代。乔亚指出，即便是过去的“暴徒”也明白艺术家才是核心价值的提供者，而如今的技术领袖却将“价值链”本身视为终极目标。

作者警告称，技术利益对文化的“过度理性化”威胁到了脆弱而神奇的创作过程。他坚称，我们需要为创作者建立一个“平行生态系统”，以保护文化价值不被技术利益所吞噬。最后，乔亚敦促回归“名副其实”，提醒业界：如果没有艺术家的灵感，“内容引擎”将无物可动。

---

## 3. Amazon Ergo：一款快速、高性价比的开放权重模型

**原文标题**: Amazon Ergo: A fast, cost-effective open-weights model

**原文链接**: [https://www.aboutamazon.com/amazon-ergo](https://www.aboutamazon.com/amazon-ergo)

亚马逊发布了 Ergo，这是一款专为软件开发和企业工作流优化的高性能智能体推理模型。作为一款完全开源权重的模型，Ergo 为用户提供了极高的灵活性，使其能够在自有硬件上运行模型，并利用私有数据进行定制。

**核心亮点：**

*   **顶级性能：** Ergo 在七项已公布的编程基准测试中位列美国开源权重模型第一。在亚马逊真实任务的留存评估中，它的表现超越了 GPT-5.5 和 Opus 4.8 等前代模型，并能与 GPT-6 Astra 等当前前沿模型并驾齐驱。
*   **速度与效率：** 该模型旨在实现高性价比和快速执行。在 AI 软件工程基准测试中，Ergo 的处理速度比 Kimi K3.1 Pro 快 50%，且单次任务成本降低了约 10%。
*   **自主问题解决：** Ergo 能够自主执行复杂的多步任务，包括问题探索、工作验证和自我修正。
*   **多场景应用：** 文中通过多项无需人工干预、仅凭单条提示词即可完成的任务展示了 Ergo 的能力。这些任务包括：
    *   **编程：** 构建功能齐全的国际象棋游戏、创建符合物理规律的星光折射模拟，以及开发限流库。
    *   **专业办公：** 自动处理应付账款（对 62 份发票进行三方匹配），以及对多语言海量支持收件箱进行分流处理。

通过将开源权重的自主掌控力与前沿的推理能力及领先的速度相结合，亚马逊 Ergo 成为开发人员和企业客户部署自主 AI 智能体的强大工具。

---

## 4. TinyGo 0.45.0

**原文标题**: TinyGo 0.45.0

**原文链接**: [https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0](https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0)

TinyGo 0.45.0 是该项目迄今为止规模最大的版本，包含超过 560 次提交，并引入了多项重大的功能与性能升级。一项关键的破坏性变更是 TinyGo 现在要求 **Go 1.26 或更高版本**。

**核心包改进**
`reflect` 包迎来了大规模更新，现已支持运行时类型创建（通过 `StructOf`、`FuncOf`、`MapOf` 等）、动态函数调用（`Value.Call`、`MakeFunc`）以及通道操作。Linux 平台上的 `os` 包现在利用 `posix_spawn` 实现了 `Wait`、`Kill` 和 `Signal` 等进程管理功能。

**编译器与运行时**
编译器运行速度更快，并改进了逃逸分析，以便将更多变量保留在栈上。运行时经过优化，引入了新的 `Pinner`、更智能的堆增长机制，并为定时器实现了最小堆以提高效率。

**硬件与设备支持**
硬件支持范围显著扩大：
*   **ESP32 系列：** 初步支持 **ESP32-P4** 芯片；为原生 ESP32 提供多核调度器支持；并为 WROVER、ESP32-S3 Octal 和 Pico Plus 2 提供 PSRAM 支持。
*   **新特性：** 增加了专门的 `machine/watchdog` 包，支持 ESP32/S3 的电容式触摸，并扩展了 ESP32-C6 的 WiFi/PWM/SPI 支持。
*   **修复：** 针对 AVR 和 ESP32 目标进行了大量的 I2C 可靠性修复。

**新支持的开发板**
新支持的硬件包括 Arduino Nano R4、Adafruit ESP32-S3 Feather TFT、Waveshare ESP32-P4-NANO 和 Elecrow CrowPanel ESP32-P4。

此版本显著缩小了 TinyGo 与标准 Go 之间的差距，同时继续针对资源受限的嵌入式环境进行优化。

---

## 5. 苦涩的教训吞噬了你的 AI 工厂

**原文标题**: The Bitter Lesson Ate Your AI Factory

**原文链接**: [https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/)

在这篇博文（背景设定在虚构的2026年10月）中，Stanislav Zmiev指出，Rich Sutton的“苦涩的教训”——即扩展计算规模和模型容量的效果始终优于人类设计的领域知识——现在同样适用于AI工作流和“工厂”。

Zmiev的核心论点是：随着前沿模型能力的提升，我们为了管理模型而构建的复杂框架、护栏和“束缚机制”实际上阻碍了它们的表现。他通过一个虚构的AI演进时间线阐述了这一观点：
* **推理自动化：** OpenAI o1和GPT-5.4等模型通过原生处理规划和任务跟踪，使“思维链”提示词和规范驱动开发（spec-driven development）变得不再必要。
* **智能体自主性：** Opus 5.5和GPT-5.6 Sol等模型的发布，凭借其卓越的决策和浏览器使用能力，使“评审者”工作流和手动工具使用框架（如MCP）走向过时。
* **约束悖论：** Zmiev引用Dan Luu和Kun Chen的研究指出，僵化的工作流（如TDD或“软件工厂”）往往会导致智能体表现下降，因为它们限制了模型寻找最优、非线性解决方案的能力。

文章强调了“工作流滞后”现象，即在新型号发布导致旧方法失效后的数月里，开发者仍死守过时的模式。Zmiev总结道，对于前沿模型的使用者而言，一个简单、简洁的提示词现在比任何过度工程化的工厂模式都更有效。虽然专用工作流对较小的本地模型（如通义千问系列）仍有价值，但前沿AI已进化到人类定义的规则只会“无谓地束缚”模型卓越推理能力的程度。为了保持与时俱进，用户应关注模型发布日志，而非那些面世即过时的静态书籍或课程。

---

## 6. Advent of Code 2026

**原文标题**: Advent of Code 2026

**原文链接**: [https://adventofcode.com/](https://adventofcode.com/)

这段文字代表了“Advent of Code 2026”（一个年度节日主题编程谜题系列活动）虚构或未来版本的可视化进度图。

内容使用了该活动的标志性特征——ASCII 艺术，来追踪用户在挑战赛前几天的进度：

*   **完成状态：** 文中显示用户已完成第 1 天和第 2 天的挑战，因为两者都标记了两颗星 (**)。在 Advent of Code 中，每天提供两个谜题，获得两颗星意味着当天任务已全部完成。
*   **当前进度：** 第 3 天列在最后且没有星标，表明这是当天的挑战或尚未完成。
*   **视觉元素：** ASCII 艺术使用斜杠 (`/`)、井号 (`#`) 和竖线 (`|`) 等字符描绘了一个正在展开的场景，可能是一座建筑、一列火车或一段风景。这些符号通常在活动网站上构成一个完整的画面，随着参与者不断解决每日谜题，画面会显现更多细节。

总之，该文档是一份状态更新或“地图”，展示了在 Advent of Code 2026 竞赛中成功获得前四颗星的进度。

---

## 7. OpenMono：开源等宽字体

**原文标题**: OpenMono: The open-source mono font

**原文链接**: [https://openmono.com/](https://openmono.com/)

OpenMono 是由 Anomaly 为 OpenCode 项目开发的一款 100% 免费、开源的等宽字体家族。它基于 Iosevka 构建，专为开发者和设计师打造，适用于终端、代码编辑器、应用程序和网页图形。

该系列包含 **90 种样式**，涵盖九种字重（从 Thin 到 Black）和五种字宽（从 Normal 到 UltraCondensed）。主要特点包括：

*   **技术规格：** 包含跨多种语系（包括拉丁语、西里尔语、希腊语和越南语）的 3,527 个字符，并默认开启 55 种代码连字。
*   **定制化：** 虽然基于 Iosevka，但 OpenMono 采用了更宽的 600 单位字符单元以提升可读性，拥有特定的字符形状（如点状数字 0 和带衬线的字母 i），并针对小字号的清晰度优化了重音符号。
*   **三个不同的系列：** 
    *   **OpenMono：** 适用于编辑器和应用程序的标准版本。
    *   **OpenMono Nerd：** 专为终端设计，包含 10,876 个图标，并严格遵循单单元间距。
    *   **OpenMono Kinky：** 一种风格化变体，在 11 个特定字母上采用了曲线、字尾和环状设计。

该字体采用 **SIL Open Font License 1.1** 授权，可免费用于个人、开源及商业用途。它以独立的 TTF 和 WOFF2 文件形式分发，而非可变字体，以确保每种样式都能精确呈现。本文提供了适用于 macOS、Windows 和 Linux 的完整安装指南，以及网页开发和 VS Code 的配置代码片段。

---

## 8. Code-driven AI illustrations are more useful than images from image models

**原文标题**: Code-driven AI illustrations are more useful than images from image models

**原文链接**: [https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)

在这篇（虚构日期为2026年11月的）文章中，作者指出，与Midjourney或DALL-E等传统的基于位图的图像模型相比，通过SVG、HTML/CSS或脚本创建的代码驱动型AI插图在专业设计领域已变得更加实用。

代码驱动图像的核心优势在于**精确的可编辑性**。图像模型的输出通常是“扁平”的，往往存在视觉瑕疵、排版不一致且缺乏图层控制，而基于代码的资产则允许直接操作。用户可以在Adobe Illustrator等工具中打开AI生成的SVG来微调特定元素，或要求大语言模型（LLM）在不影响图像其他部分的情况下优化特定的代码行。

关键点包括：
*   **视觉推理：** 现代前沿模型（如Gemini 4 Neon、GPT-6 Astra）现在具备了仅通过代码即可生成极具美感的设计和精确3D游戏资产的推理能力。
*   **事实准确性：** 由于这些模型可以浏览网页，它们能将现实世界的数据（如环保统计数据）直接整合到设计中，确保内容既美观又具信息量。
*   **多功能性：** 代码驱动的生成范围已超越简单的图标，涵盖了UI组件、20世纪70年代风格的海报、着色器（shaders）以及演示文稿。
*   **战略转型：** 作者强调了Anthropic等公司如何通过专注于代码驱动的设计系统（如Claude Design），而非专门的图像引擎，来保持竞争力。

虽然专门的图像模型在照片级写实感方面仍是标杆，但作者总结认为，对于图表、游戏资产和UI等“实用性”设计工作，代码生成视觉效果所提供的控制力和灵活性使其成为了更优的选择。

---

## 9. Economist finds locking up students' phones adds 1–2 weeks of learning a year

**原文标题**: Economist finds locking up students' phones adds 1–2 weeks of learning a year

**原文链接**: [https://cepr.harvard.edu/news/2026/11/strict-cell-phone-bans-seem-plug-about-half-leak-harvard-economist-finds-locking](https://cepr.harvard.edu/news/2026/11/strict-cell-phone-bans-seem-plug-about-half-leak-harvard-economist-finds-locking)

生成摘要时出错

---

## 10. Autostep (YC P26) Is Hiring – AI/Software Engineering Contractor

**原文标题**: Autostep (YC P26) Is Hiring – AI/Software Engineering Contractor

**原文链接**: [https://jobs.dover.com/autostep/6464a6d6-7483-4496-83c3-4e373e7b9244](https://jobs.dover.com/autostep/6464a6d6-7483-4496-83c3-4e373e7b9244)

生成摘要时出错

---

## 11. Bacteria linked to inflammatory bowel disease identified with help from gamers

**原文标题**: Bacteria linked to inflammatory bowel disease identified with help from gamers

**原文链接**: [https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers)

生成摘要时出错

---

## 12. Ty 1.0: Fast Python type checker and language server

**原文标题**: Ty 1.0: Fast Python type checker and language server

**原文链接**: [https://astral.sh/blog/ty-1.0](https://astral.sh/blog/ty-1.0)

生成摘要时出错

---

## 13. Paprika Powers This Village in Serbia

**原文标题**: Paprika Powers This Village in Serbia

**原文链接**: [https://www.nytimes.com/interactive/2026/11/28/dining/paprika-pepper-serbia.html](https://www.nytimes.com/interactive/2026/11/28/dining/paprika-pepper-serbia.html)

生成摘要时出错

---

## 14. Show HN: Code like a Viking (Hávamál programming language)

**原文标题**: Show HN: Code like a Viking (Hávamál programming language)

**原文链接**: [https://joisig.com/code-like-a-viking](https://joisig.com/code-like-a-viking)

Hávamál 是一种新开发的“谜题编程语言”，旨在为编程重新带回挑战与美学，特别适用于 Advent of Code (AoC) 等活动。作为对 AI 简化了传统编程的回应，Hávamál 要求开发者在确保功能正确性的同时，必须满足古诺斯诗歌形式的严格约束。

**核心特性与机制：**
*   **诗歌结构：** 该语言基于 *ljóðháttur*（一种冰岛诗律）。代码必须遵循特定的节奏模式和头韵规则（*stuðlar* 和 *höfuðstafir*）。
*   **编程范式：** 这是一种级联式、基于栈的语言，灵感源自 APL、Joy 和 BQN。
*   **开发工作流：** 用户可以先用一种名为 *Kjarni* 的简化内部表示编写逻辑，然后再将其转换为诗歌般的 Hávamál 形式。
*   **适配 AoC 的工具：** 该语言包含了针对复杂谜题的专门功能，例如优先队列（*Dísir*）、记忆化函数（*Munins*）和位运算（*hamskipti*）。

创建者通过解决 2020 年 AoC 的全套题目验证了该语言，确保其稳健性足以应对高难度的解题挑战。用户可以使用在线编辑器在浏览器中本地编写、调试并运行 Hávamál 程序，或通过 GitHub 获取其源代码。最终，Hávamál 将编程转化为了一个艺术项目，使最终的解决方案读起来如同古老的智慧。

---

## 15. 迈克尔·莱文的“柏拉图空间假设”旨在解释涌现行为。

**原文标题**: Michael Levin's "Platonic Space Hypothesis" aims to explain emergent behavior

**原文链接**: [https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/)

生成摘要时出错

---

## 16. Cryptopocalypse

**原文标题**: Cryptopocalypse

**原文链接**: [https://www.argmin.net/p/cryptopocalypse](https://www.argmin.net/p/cryptopocalypse)

生成摘要时出错

---

## 17. Finding your ISP router's credentials

**原文标题**: Finding your ISP router's credentials

**原文链接**: [https://xetera.dev/article/finding-your-isp-routers-credentials](https://xetera.dev/article/finding-your-isp-routers-credentials)

生成摘要时出错

---

## 18. ATProto 的私有数据协议现已开启 Beta 测试

**原文标题**: ATProto's private data protocol is now in beta

**原文链接**: [https://atproto.com/blog/the-spaces-public-beta-is-now-live](https://atproto.com/blog/the-spaces-public-beta-is-now-live)

生成摘要时出错

---

## 19. The Moat Is Sinking

**原文标题**: The Moat Is Sinking

**原文链接**: [https://sharamp.com/personal/moat/](https://sharamp.com/personal/moat/)

生成摘要时出错

---

## 20. CellGemma: Predicting cell responses to help accelerate cancer research

**原文标题**: CellGemma: Predicting cell responses to help accelerate cancer research

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)

生成摘要时出错

---

## 21. Microcontrôland: A fictional country simulated by 7 ESP32 microcontrollers

**原文标题**: Microcontrôland: A fictional country simulated by 7 ESP32 microcontrollers

**原文链接**: [https://www.microcontroland.org/en/projet.html](https://www.microcontroland.org/en/projet.html)

生成摘要时出错

---

## 22. Micromorts – visualizing your chances of dying doing everyday activities

**原文标题**: Micromorts – visualizing your chances of dying doing everyday activities

**原文链接**: [https://hugo0.com/micromorts](https://hugo0.com/micromorts)

生成摘要时出错

---

## 23. Show HN: Learn Japanese kanji by understanding their parts

**原文标题**: Show HN: Learn Japanese kanji by understanding their parts

**原文链接**: [https://p.migdal.pl/kanly/](https://p.migdal.pl/kanly/)

生成摘要时出错

---

## 24. Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses

**原文标题**: Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses

**原文链接**: [https://www.requesty.ai/blog/claude-5-minute-prompt-cache](https://www.requesty.ai/blog/claude-5-minute-prompt-cache)

生成摘要时出错

---

## 25. Caveling-2-Mini (post-trained/fine-tuned Inkling-2-Mini)

**原文标题**: Caveling-2-Mini (post-trained/fine-tuned Inkling-2-Mini)

**原文链接**: [https://caveman.so/news/introducing-caveling-2-mini](https://caveman.so/news/introducing-caveling-2-mini)

生成摘要时出错

---

## 26. TCP/IP over the air with LinHT

**原文标题**: TCP/IP over the air with LinHT

**原文链接**: [https://m17project.org/2026/11/27/tcp-ip-over-the-air-with-linht/](https://m17project.org/2026/11/27/tcp-ip-over-the-air-with-linht/)

生成摘要时出错

---

## 27. Repository Is Maintained by the New Official Heretic Community

**原文标题**: Repository Is Maintained by the New Official Heretic Community

**原文链接**: [https://github.com/Vinay-Umrethe/heretic](https://github.com/Vinay-Umrethe/heretic)

生成摘要时出错

---

## 28. The cost of a story, and how it’s gone since we removed the paywall

**原文标题**: The cost of a story, and how it’s gone since we removed the paywall

**原文链接**: [https://www.sltrib.com/annual-report-2026/](https://www.sltrib.com/annual-report-2026/)

生成摘要时出错

---

## 29. Amazon S3 now supports reading parts of multipart uploads in progress

**原文标题**: Amazon S3 now supports reading parts of multipart uploads in progress

**原文链接**: [https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/)

生成摘要时出错

---

## 30. Writing a primitive Forth in JavaScript (2024)

**原文标题**: Writing a primitive Forth in JavaScript (2024)

**原文链接**: [https://www.onirom.fr/wiki/blog/16-11-2024_writing_a_primitive_forth_in_javascript/](https://www.onirom.fr/wiki/blog/16-11-2024_writing_a_primitive_forth_in_javascript/)

生成摘要时出错

---

## 31. Goals don't work. Rely on your values

**原文标题**: Goals don't work. Rely on your values

**原文链接**: [https://adam.ci/train/goals-do-not-work/](https://adam.ci/train/goals-do-not-work/)

生成摘要时出错

---

## 32. Warren Buffett has died

**原文标题**: Warren Buffett has died

**原文链接**: [https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html)

生成摘要时出错

---

## 33. Can we stop with the vulnerability fear, uncertainty and doubt, please

**原文标题**: Can we stop with the vulnerability fear, uncertainty and doubt, please

**原文链接**: [https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/](https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/)

生成摘要时出错

---

## 34. Cause of FAA systems failure that grounded flights identified, L3Harris says

**原文标题**: Cause of FAA systems failure that grounded flights identified, L3Harris says

**原文链接**: [https://www.local3news.com/regional-national/cause-of-faa-systems-failure-that-grounded-flights-nationwide-identified-contractor-says/article_194bc6e5-67cd-57e0-9cf9-ee66f381e067.html](https://www.local3news.com/regional-national/cause-of-faa-systems-failure-that-grounded-flights-nationwide-identified-contractor-says/article_194bc6e5-67cd-57e0-9cf9-ee66f381e067.html)

生成摘要时出错

---

## 35. So you just bought a $450M Leonardo da Vinci painting. Now what? (2017)

**原文标题**: So you just bought a $450M Leonardo da Vinci painting. Now what? (2017)

**原文链接**: [https://news.artnet.com/market/so-you-just-bought-a-450-million-da-vinci-now-what-1156268](https://news.artnet.com/market/so-you-just-bought-a-450-million-da-vinci-now-what-1156268)

生成摘要时出错

---

## 36. Unnatural Maths

**原文标题**: Unnatural Maths

**原文链接**: [https://www.lrb.co.uk/blog/2026/december/unnatural-maths](https://www.lrb.co.uk/blog/2026/december/unnatural-maths)

生成摘要时出错

---

## 37. Z2RAM Claims SRAM Memory Speeds at Much Greater Density

**原文标题**: Z2RAM Claims SRAM Memory Speeds at Much Greater Density

**原文链接**: [https://spectrum.ieee.org/sram-memory-z2ram](https://spectrum.ieee.org/sram-memory-z2ram)

生成摘要时出错

---

## 38. Show HN: Gully Cricket

**原文标题**: Show HN: Gully Cricket

**原文链接**: [https://varun.ca/gully-cricket/](https://varun.ca/gully-cricket/)

生成摘要时出错

---

## 39. C++ needs to catch up

**原文标题**: C++ needs to catch up

**原文链接**: [https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast)

生成摘要时出错

---

## 40. Michael Caine has died

**原文标题**: Michael Caine has died

**原文链接**: [https://deadline.com/2026/12/michael-caine-dead-2-1237237066/](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/)

生成摘要时出错

---

## 41. Roald Dahl's contribution to neurosurgery: the Wade-Dahl-Till shunt

**原文标题**: Roald Dahl's contribution to neurosurgery: the Wade-Dahl-Till shunt

**原文链接**: [https://pmc.ncbi.nlm.nih.gov/articles/PMC3029661/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029661/)

生成摘要时出错

---

## 42. Baggins End

**原文标题**: Baggins End

**原文链接**: [https://www.bagginsend.net/](https://www.bagginsend.net/)

生成摘要时出错

---

## 43. Navigating Stanisław Lem: Books, English Translations, and Reading Order

**原文标题**: Navigating Stanisław Lem: Books, English Translations, and Reading Order

**原文链接**: [https://pankajpipada.com/posts/2026-11-30-stanislaw-lem-works/](https://pankajpipada.com/posts/2026-11-30-stanislaw-lem-works/)

生成摘要时出错

---

## 44. Squashfs: Fix a lot of AI issues and AI style issues

**原文标题**: Squashfs: Fix a lot of AI issues and AI style issues

**原文链接**: [https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html)

生成摘要时出错

---

## 45. GTA 6 and the weaponization of copyright

**原文标题**: GTA 6 and the weaponization of copyright

**原文链接**: [https://blog.dera.page/posts/gta-6-weaponization-of-copyright/](https://blog.dera.page/posts/gta-6-weaponization-of-copyright/)

生成摘要时出错

---

## 46. GitHub Is Down, Again

**原文标题**: GitHub Is Down, Again

**原文链接**: [https://www.githubstatus.com/incidents/4vb3myg6142y](https://www.githubstatus.com/incidents/4vb3myg6142y)

生成摘要时出错

---

## 47. Cyclospora Forever?

**原文标题**: Cyclospora Forever?

**原文链接**: [https://ambrook.com/offrange/crops/cyclospora-forever](https://ambrook.com/offrange/crops/cyclospora-forever)

生成摘要时出错

---

## 48. How Neo4j built a graph database in 20 years and 10 weeks

**原文标题**: How Neo4j built a graph database in 20 years and 10 weeks

**原文链接**: [https://gdb-engines.com/blog/how-neo4j-built-a-graph-database/](https://gdb-engines.com/blog/how-neo4j-built-a-graph-database/)

生成摘要时出错

---

## 49. Anthropic suspended us in the busiest week of the year

**原文标题**: Anthropic suspended us in the busiest week of the year

**原文链接**: [https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/)

生成摘要时出错

---

## 50. Show HN: A GUI for polishing the text your coding agent writes

**原文标题**: Show HN: A GUI for polishing the text your coding agent writes

**原文链接**: [https://draftmux.raine.dev/](https://draftmux.raine.dev/)

生成摘要时出错

---

## 51. The invention of the supermarket

**原文标题**: The invention of the supermarket

**原文链接**: [https://www.worksinprogress.news/p/the-invention-of-the-supermarket](https://www.worksinprogress.news/p/the-invention-of-the-supermarket)

生成摘要时出错

---

## 52. Swarm Scaling

**原文标题**: Swarm Scaling

**原文链接**: [https://www.tobyord.com/writing/swarm-scaling](https://www.tobyord.com/writing/swarm-scaling)

生成摘要时出错

---

## 53. Nuclear magnetic resonance on a single atom with a local probe

**原文标题**: Nuclear magnetic resonance on a single atom with a local probe

**原文链接**: [https://www.nature.com/articles/s41467-026-78801-5](https://www.nature.com/articles/s41467-026-78801-5)

生成摘要时出错

---

## 54. Remembering Yale E360's Founding Editor Roger Cohn

**原文标题**: Remembering Yale E360's Founding Editor Roger Cohn

**原文链接**: [https://e360.yale.edu/features/remembering-roger-cohn](https://e360.yale.edu/features/remembering-roger-cohn)

生成摘要时出错

---

## 55. Best Buy putting 4k UHD discs back on store shelves

**原文标题**: Best Buy putting 4k UHD discs back on store shelves

**原文链接**: [https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/)

生成摘要时出错

---

## 56. Jovial J73 Compiler

**原文标题**: Jovial J73 Compiler

**原文链接**: [https://github.com/Zaneham/jovial-compiler](https://github.com/Zaneham/jovial-compiler)

生成摘要时出错

---

## 57. Over 600 scientists warn against EU Chat Control

**原文标题**: Over 600 scientists warn against EU Chat Control

**原文链接**: [https://en.odfoundation.eu/a/729402,over-600-scientists-warn-against-eu-chat-control/](https://en.odfoundation.eu/a/729402,over-600-scientists-warn-against-eu-chat-control/)

生成摘要时出错

---

## 58. Bob's Company

**原文标题**: Bob's Company

**原文链接**: [https://lucumr.pocoo.org/2026/11/28/bob/](https://lucumr.pocoo.org/2026/11/28/bob/)

生成摘要时出错

---

## 59. Chez from a Clojurian perspective

**原文标题**: Chez from a Clojurian perspective

**原文链接**: [https://get-aksh.com/blog/chez-from-a-clojurian-perspective](https://get-aksh.com/blog/chez-from-a-clojurian-perspective)

生成摘要时出错

---

## 60. 'Big fat lady' hawk who ate too many chickens to fly soars free once again

**原文标题**: 'Big fat lady' hawk who ate too many chickens to fly soars free once again

**原文链接**: [https://www.cbc.ca/radio/asithappens/hefty-hawk-released-9.7439479](https://www.cbc.ca/radio/asithappens/hefty-hawk-released-9.7439479)

生成摘要时出错

---

## 61. Easl – Enhanced Abstraction Shader Language

**原文标题**: Easl – Enhanced Abstraction Shader Language

**原文链接**: [https://easl-lang.org/](https://easl-lang.org/)

生成摘要时出错

---

## 62. The cost of misdiagnosing a performance problem

**原文标题**: The cost of misdiagnosing a performance problem

**原文链接**: [https://www.modernleader.is/p/the-cost-of-misdiagnosing-a-performance-problem](https://www.modernleader.is/p/the-cost-of-misdiagnosing-a-performance-problem)

生成摘要时出错

---

## 63. Backblaze sending the names of files on B2 to an ad tracker again

**原文标题**: Backblaze sending the names of files on B2 to an ad tracker again

**原文链接**: [https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b)

生成摘要时出错

---

## 64. Fake Meta Ads Manager apps passed App Store review; two ran as Apple's top ad

**原文标题**: Fake Meta Ads Manager apps passed App Store review; two ran as Apple's top ad

**原文链接**: [https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/)

生成摘要时出错

---

## 65. The Seattle-based Goodreads engineering team has been laid off

**原文标题**: The Seattle-based Goodreads engineering team has been laid off

**原文链接**: [https://goodereader.com/blog/amazon-news/the-entire-seattle-based-goodreads-engineering-team-has-been-laid-off](https://goodereader.com/blog/amazon-news/the-entire-seattle-based-goodreads-engineering-team-has-been-laid-off)

生成摘要时出错

---

## 66. Post-quantum cryptography is still safe

**原文标题**: Post-quantum cryptography is still safe

**原文链接**: [https://blog.cloudflare.com/pq-is-still-safe/](https://blog.cloudflare.com/pq-is-still-safe/)

生成摘要时出错

---

## 67. Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs

**原文标题**: Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs

**原文链接**: [https://github.com/QuixiAI/nvdriver](https://github.com/QuixiAI/nvdriver)

生成摘要时出错

---

## 68. Show HN: Open-Source Tour of Python

**原文标题**: Show HN: Open-Source Tour of Python

**原文链接**: [https://tourofpython.dev](https://tourofpython.dev)

生成摘要时出错

---

## 69. Satmux: 3.6x faster inflight Wi-Fi via BBR TCP multiplexing

**原文标题**: Satmux: 3.6x faster inflight Wi-Fi via BBR TCP multiplexing

**原文链接**: [https://github.com/Th0rgal/satmux](https://github.com/Th0rgal/satmux)

生成摘要时出错

---

## 70. Neural Amp Modeler (Nam) Architecture 2 (A2)

**原文标题**: Neural Amp Modeler (Nam) Architecture 2 (A2)

**原文链接**: [https://www.tone3000.com/blog/introducing-neural-amp-modeler-nam-architecture-2-a2](https://www.tone3000.com/blog/introducing-neural-amp-modeler-nam-architecture-2-a2)

生成摘要时出错

---

## 71. Initial Assessment of Anthropic's Findings on Lattice Cryptography

**原文标题**: Initial Assessment of Anthropic's Findings on Lattice Cryptography

**原文链接**: [https://cirg.org/statements/1/](https://cirg.org/statements/1/)

生成摘要时出错

---

## 72. Take care redacting WebP images

**原文标题**: Take care redacting WebP images

**原文链接**: [https://octet-stream.net/b/scb/2026-11-29-take-care-redacting-webp-images.html](https://octet-stream.net/b/scb/2026-11-29-take-care-redacting-webp-images.html)

生成摘要时出错

---

## 73. Why is the keyboard and telephone numbers in a different order? (2020)

**原文标题**: Why is the keyboard and telephone numbers in a different order? (2020)

**原文链接**: [https://retrocomputing.stackexchange.com/questions/15611](https://retrocomputing.stackexchange.com/questions/15611)

生成摘要时出错

---

## 74. Netflix turns low-fidelity media into production-grade HDR with GlowNet

**原文标题**: Netflix turns low-fidelity media into production-grade HDR with GlowNet

**原文链接**: [https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)

生成摘要时出错

---

## 75. Hetzner Inference API

**原文标题**: Hetzner Inference API

**原文链接**: [https://www.hetzner.com/ai/inference-api/](https://www.hetzner.com/ai/inference-api/)

生成摘要时出错

---

## 76. CrowdGPT – A Collaboratively Trained AI

**原文标题**: CrowdGPT – A Collaboratively Trained AI

**原文链接**: [https://www.crowdgpt.net/](https://www.crowdgpt.net/)

生成摘要时出错

---

## 77. Adhesive coatings in naval archaeology: Materials from Roman Republican wreck

**原文标题**: Adhesive coatings in naval archaeology: Materials from Roman Republican wreck

**原文链接**: [https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2026.1758862/full](https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2026.1758862/full)

生成摘要时出错

---

## 78. The Exponential Rise of Agent Instruction Files

**原文标题**: The Exponential Rise of Agent Instruction Files

**原文链接**: [https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html](https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html)

生成摘要时出错

---

## 79. Native regions: a borrow-checked sublanguage inside Clojure

**原文标题**: Native regions: a borrow-checked sublanguage inside Clojure

**原文链接**: [https://yogthos.net/posts/2026-11-28-native-regions.html](https://yogthos.net/posts/2026-11-28-native-regions.html)

生成摘要时出错

---

## 80. Coalescing small writes on object storage

**原文标题**: Coalescing small writes on object storage

**原文链接**: [https://s2.dev/blog/segment-packing](https://s2.dev/blog/segment-packing)

生成摘要时出错

---

## 81. US public sector cyberdefenders can find vulnerabilities with Mythos in GovCloud

**原文标题**: US public sector cyberdefenders can find vulnerabilities with Mythos in GovCloud

**原文链接**: [https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)

生成摘要时出错

---

## 82. Philip Emanuel Weidmann has died

**原文标题**: Philip Emanuel Weidmann has died

**原文链接**: [https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/)

生成摘要时出错

---

## 83. German company sets its sights on super heavy rocket after historic launch

**原文标题**: German company sets its sights on super heavy rocket after historic launch

**原文链接**: [https://arstechnica.com/space/2026/12/germanys-isar-aerospace-unveils-plan-for-europes-first-super-heavy-rocket/](https://arstechnica.com/space/2026/12/germanys-isar-aerospace-unveils-plan-for-europes-first-super-heavy-rocket/)

生成摘要时出错

---

## 84. Red heads are linked to a mutation that makes them resistant to anesthesia (2024)

**原文标题**: Red heads are linked to a mutation that makes them resistant to anesthesia (2024)

**原文链接**: [https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia)

生成摘要时出错

---

## 85. The camera caps Kenyans are paid to wear while going about daily lives

**原文标题**: The camera caps Kenyans are paid to wear while going about daily lives

**原文链接**: [https://www.tuko.co.ke/people/family/647605-nairobi-mysterious-camera-caps-kenyans-paid-wear-daily-lives/](https://www.tuko.co.ke/people/family/647605-nairobi-mysterious-camera-caps-kenyans-paid-wear-daily-lives/)

生成摘要时出错

---

## 86. Return to Boston After 50+ Years: What can we learn from VLDB 1975? [pdf]

**原文标题**: Return to Boston After 50+ Years: What can we learn from VLDB 1975? [pdf]

**原文链接**: [https://www.vldb.org/pvldb/vol19/p4983-srivastava.pdf](https://www.vldb.org/pvldb/vol19/p4983-srivastava.pdf)

生成摘要时出错

---

## 87. Experts 'wargamed' the collapse of a vital Atlantic current (AMOC)

**原文标题**: Experts 'wargamed' the collapse of a vital Atlantic current (AMOC)

**原文链接**: [https://www.theguardian.com/environment/2026/dec/02/100-experts-wargame-collapse-atlantic-meridional-overturning-circulation-amoc-europe-us-climate](https://www.theguardian.com/environment/2026/dec/02/100-experts-wargame-collapse-atlantic-meridional-overturning-circulation-amoc-europe-us-climate)

生成摘要时出错

---

## 88. Show HN: GoModel – an open-source AI gateway – LiteLLM alternative

**原文标题**: Show HN: GoModel – an open-source AI gateway – LiteLLM alternative

**原文链接**: [https://gomodel.enterpilot.io/](https://gomodel.enterpilot.io/)

生成摘要时出错

---

## 89. Show HN: Device, a free open-source DAW for Mac, Windows and Linux

**原文标题**: Show HN: Device, a free open-source DAW for Mac, Windows and Linux

**原文链接**: [https://devicedaw.github.io/](https://devicedaw.github.io/)

生成摘要时出错

---

## 90. Clairic and Clairic-flash are now open-weight

**原文标题**: Clairic and Clairic-flash are now open-weight

**原文链接**: [https://blog.cloudflare.com/open-clairic/](https://blog.cloudflare.com/open-clairic/)

生成摘要时出错

---

## 91. We Must Pace the Frontier, Part 2

**原文标题**: We Must Pace the Frontier, Part 2

**原文链接**: [https://darioamodei.com/post/we-must-pace-the-frontier-part-2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)

生成摘要时出错

---

## 92. Minimal dark mode styles for Hacker News

**原文标题**: Minimal dark mode styles for Hacker News

**原文链接**: [https://antonz.org/hn-dark-mode/](https://antonz.org/hn-dark-mode/)

生成摘要时出错

---

## 93. iOS on iPod Nano

**原文标题**: iOS on iPod Nano

**原文链接**: [https://github.com/nfzerox/iOSOniPodNano](https://github.com/nfzerox/iOSOniPodNano)

生成摘要时出错

---

## 94. Reading unreadable tapes: A universal reader for mini QIC cartridges

**原文标题**: Reading unreadable tapes: A universal reader for mini QIC cartridges

**原文链接**: [https://dmitrybrant.com/2026/11/28/mini-qic-universal-reader](https://dmitrybrant.com/2026/11/28/mini-qic-universal-reader)

生成摘要时出错

---

## 95. AlexNot is a pure-symbolic ARC-AGI-1/2 solver

**原文标题**: AlexNot is a pure-symbolic ARC-AGI-1/2 solver

**原文链接**: [https://ncase.me/alexnot-paper/AlexNot2026.pdf](https://ncase.me/alexnot-paper/AlexNot2026.pdf)

生成摘要时出错

---

## 96. Show HN: Compunity – Windows Search on Steroids (Local AI)

**原文标题**: Show HN: Compunity – Windows Search on Steroids (Local AI)

**原文链接**: [https://compunity.ai/](https://compunity.ai/)

生成摘要时出错

---

## 97. Baidu's Unlimited SVG generates SVGs from images stroke by stroke

**原文标题**: Baidu's Unlimited SVG generates SVGs from images stroke by stroke

**原文链接**: [https://huggingface.co/baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)

生成摘要时出错

---

## 98. I built an LLM where Gemini 4 wrote the initial weights as code

**原文标题**: I built an LLM where Gemini 4 wrote the initial weights as code

**原文链接**: [https://weights-as-code.pages.dev/](https://weights-as-code.pages.dev/)

生成摘要时出错

---

## 99. Usb2shell: Root on Linux from a USB Plug-In

**原文标题**: Usb2shell: Root on Linux from a USB Plug-In

**原文链接**: [https://usb2shell.com/](https://usb2shell.com/)

生成摘要时出错

---

## 100. Show HN: Understanding FAT16 – an interactive filesystem explainer

**原文标题**: Show HN: Understanding FAT16 – an interactive filesystem explainer

**原文链接**: [https://fat16.asciitweezers.com/](https://fat16.asciitweezers.com/)

生成摘要时出错

---

