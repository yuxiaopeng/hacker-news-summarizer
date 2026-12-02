# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-02.md)

*最后自动更新时间: 2026-12-02 14:47:36*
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

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 2 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 3 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 4 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 5 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 6 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 7 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 8 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 9 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 10 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 11 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 12 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 13 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 14 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 15 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 16 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 17 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 18 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 19 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 20 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 21 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 22 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 23 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 24 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 25 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 26 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 27 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 28 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 29 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 30 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 31 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 32 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 33 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 34 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 35 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 36 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 37 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 38 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 39 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 40 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 41 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 42 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 43 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 44 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 45 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 46 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 47 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 48 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 49 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 50 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 51 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 52 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 53 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 54 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 55 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 56 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 57 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 58 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 59 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 60 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 61 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 62 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 63 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 64 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 65 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 66 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 67 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 68 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 69 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 70 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 71 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 72 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 73 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 74 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 75 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 76 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 77 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 78 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 79 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 80 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 81 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 82 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 83 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 84 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 85 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 86 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 87 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 88 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 89 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 90 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 91 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 92 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 93 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 94 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 95 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 96 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 97 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 98 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 99 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 100 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 101 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 102 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 103 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 104 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 105 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 106 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 107 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 108 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 109 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 110 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 111 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 112 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 113 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 114 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 115 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 116 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 117 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 118 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 119 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 120 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 121 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 122 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 123 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 124 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 125 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 126 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 127 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 128 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 129 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 130 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 131 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 132 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 133 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 134 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 135 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 136 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 137 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 138 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 139 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 140 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 141 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 142 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 143 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 144 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 145 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 146 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 147 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 148 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 149 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 150 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 151 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 152 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 153 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 154 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 155 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 156 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 157 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 158 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 159 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 160 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 161 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 162 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 163 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 164 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 165 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 166 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 167 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 168 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 169 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 170 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 171 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 172 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 173 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 174 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 175 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 176 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 177 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 178 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 179 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 180 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 181 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 182 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 183 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 184 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 185 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 186 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 187 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 188 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 189 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 190 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 191 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 192 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 193 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 194 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 195 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 196 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 197 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 198 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 199 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 200 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 201 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 202 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 203 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 204 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 205 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 206 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 207 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 208 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 209 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 210 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 211 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 212 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 213 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 214 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 215 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 216 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 217 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 218 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 219 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 220 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 221 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 222 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 223 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 224 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 225 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 226 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 227 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 228 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 229 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 230 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 231 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 232 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 233 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 234 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 235 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 236 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 237 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 238 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 239 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 240 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 241 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 242 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 243 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 244 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 245 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 246 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 247 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 248 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 249 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 250 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 251 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 252 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 253 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 254 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 255 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 256 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 257 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 258 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 259 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 260 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 261 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 262 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 263 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 264 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 265 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 266 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 267 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 268 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 269 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 270 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 271 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 272 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 273 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 274 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 275 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 276 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 277 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 278 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 279 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 280 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 281 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 282 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 283 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 284 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 285 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 286 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 287 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 288 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 289 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 290 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 291 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 292 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 293 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 294 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 295 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 296 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 297 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 298 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 299 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 300 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 301 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 302 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 303 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 304 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 305 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 306 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 307 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 308 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 309 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 310 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 311 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 312 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 313 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 314 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 315 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 316 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 317 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 318 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 319 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 320 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 321 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 322 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 323 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 324 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 325 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 326 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 327 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 328 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 329 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 330 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 331 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 332 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 333 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 334 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 335 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 336 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 337 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 338 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 339 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 340 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 341 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 342 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 343 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 344 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 345 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 346 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 347 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 348 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 349 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 350 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 351 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 352 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 353 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 354 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 355 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 356 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 357 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 358 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 359 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 360 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 361 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 362 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 363 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 364 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 365 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 366 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 367 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 368 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 369 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 370 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 371 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 372 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 373 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 374 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 375 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 376 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 377 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 378 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 379 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 380 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 381 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 382 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 383 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 384 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 385 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 386 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 387 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 388 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 389 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 390 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 391 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 392 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 393 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 394 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 395 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 396 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 397 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 398 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 399 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 400 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 401 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 402 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 403 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 404 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 405 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 406 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 407 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 408 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 409 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 410 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 411 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 412 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 413 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 414 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 415 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 416 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 417 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 418 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 419 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 420 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 421 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 422 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 423 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 424 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 425 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 426 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 427 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 428 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 429 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 430 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 431 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 432 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 433 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 434 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 435 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 436 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 437 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 438 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 439 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 440 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 441 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 442 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 443 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 444 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 445 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 446 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 447 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 448 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 449 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 450 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 451 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 452 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 453 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 454 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 455 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 456 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 457 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 458 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 459 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 460 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 461 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 462 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 463 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 464 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 465 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 466 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 467 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 468 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 469 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 470 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 471 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 472 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 473 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 474 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 475 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 476 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 477 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 478 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 479 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 480 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 481 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 482 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 483 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 484 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 485 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 486 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 487 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 488 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 489 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 490 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 491 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 492 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 493 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 494 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 495 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 496 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 497 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 498 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 499 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 500 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 501 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 502 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 503 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 504 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 505 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 506 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 507 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 508 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 509 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 510 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 511 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 512 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 513 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 514 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 515 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 516 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 517 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 518 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 519 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 520 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 521 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 522 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 523 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 524 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 525 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 526 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 527 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 528 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 529 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 530 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 531 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 532 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 533 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 534 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 535 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 536 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 537 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 538 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 539 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 540 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 541 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 542 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 543 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 544 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 545 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 546 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 547 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 548 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 549 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 550 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 551 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 552 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 553 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 554 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 555 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 556 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 557 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 558 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 559 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 560 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 561 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 562 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 563 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 564 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 565 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 566 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 567 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 568 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 569 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 570 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 571 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 572 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 573 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 574 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 575 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 576 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 577 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 578 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 579 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 580 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 581 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 582 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 583 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 584 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 585 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 586 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 587 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 588 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 589 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 590 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 591 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 592 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 593 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 594 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 595 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 596 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 597 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 598 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 599 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 600 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 601 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
| 602 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 603 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 604 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 605 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 606 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 607 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 608 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 609 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 610 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 611 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 612 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 613 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 614 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 615 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
