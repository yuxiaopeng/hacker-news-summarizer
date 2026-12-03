# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-03.md)

*最后自动更新时间: 2026-12-03 19:05:31*
## 1. Prelude 9B 开源欧洲模型

**原文标题**: Prelude 9B open European model

**原文链接**: [https://openeurollm.eu/blog/prelude-announcement](https://openeurollm.eu/blog/prelude-announcement)

OpenEuroLLM 联盟宣布发布其首个官方开源语言模型 **Prelude 9B**。作为一款稠密型纯文本基座模型，Prelude 9B 采用 Apache 2.0 许可证发布，通过公开权重、训练数据、代码、日志及评估结果，实现了完全的透明化。

**技术规格与训练**
该模型基于 Qwen 3 架构，在欧洲超级计算机 **Leonardo** 上利用 1,024 个 GPU 训练而成。它处理了约 10 万亿个 token，并采用了针对欧洲语言优化的自定义 256k 分词器。虽然其初始训练上下文为 4k，但目前已扩展至支持最高 256k token。

**数据组合与性能**
训练数据强调“欧洲特色”，涵盖 35 种语言。其组合比例为：80% 的英语、数学和代码，其余 20% 专注于其他欧洲语言。因此，Prelude 9B 在 Global MMLU 和 Belebele 等多语言基准测试中位居最强开源模型之列，在多语种（尤其是高资源语言）方面表现尤为出色。

**用途与局限性**
作为一款**基座模型**，Prelude 9B 尚未经过指令微调、对齐或安全过滤。它专为“下一个 token 预测”而设计，而非对话用途，且不具备拒绝行为。它旨在作为下游微调的研究基础，而非直接用于高风险决策的部署就绪型助手。

**未来展望**
在欧盟的共同资助下，OpenEuroLLM 计划在未来几周内发布该模型的指令微调版本。目前，Prelude 9B 已兼容包括 transformers、vLLM 和 SGLang 在内的标准框架。

---

## 2. COBOL 版 Laravel

**原文标题**: Laravel for COBOL

**原文链接**: [https://github.com/pihedy/laravel-cobol](https://github.com/pihedy/laravel-cobol)

**Laravel for COBOL** 是一款非官方的讽刺性 Web 框架，通过将 Laravel 富有表现力的哲学引入这门拥有 65 年历史的企业级语言，以此戏仿现代开发趋势。作为“Laravel for Laravel Ports”系列项目的一部分，该项目幽默地将自己定位为“AI 优先”的框架。

其核心前提是：在 AI 智能体编写大部分代码的时代，COBOL 极其冗长的特性（传统上被视为缺点）现在变成了一项优势。该项目认为，相比简洁的现代语言，数千行 COBOL 代码能为 AI 智能体提供更丰富的“上下文”来进行推理。其指导哲学是：“自信发布，随缘理解。”

该框架的主要特性包括：
*   **Cobtisan：** 一个模仿 Laravel Artisan 的命令行工具，用于迁移、测试和脚手架搭建。
*   **富有表现力的路由：** 在 `PROCEDURE DIVISION`（过程部）中声明路由。
*   **Eloquent ORM：** 使用 VSAM 风格的索引文件和 COBOL copybooks 进行数据管理。
*   **大型机集成：** 支持兼容 RACF 的身份验证、z/OS 部署以及“ABEND”错误处理（附带完整的存储转储）。
*   **性能：** 讽刺性的基准测试声称，虽然 PHP 的平均速度更快，但 COBOL 通过将每个 Web 请求视为“批处理任务”，提供了更优的尾延迟（p99）。

在技术层面，该框架通过 Docker 使用 GnuCOBOL 和 lighttpd 运行，并经由 CGI 将请求传递给 COBOL。虽然它包含 Blade 模板和中间件等功能组件，但它本质上仍是一个讽刺作品，旨在探讨 AI 时代编程语言相关性的减弱。该项目根据 MIT 许可证开源，与 Laravel Holdings Inc. 无关。

---

## 3. 开放权重模型落后了多少？

**原文标题**: How Far Behind Are Open-Weight Models?

**原文链接**: [https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html)

本文利用“人工智能分析进展指数v1”分析了闭源前沿AI模型与开放权重模型之间的性能差距。通过追踪“滞后时间”——即闭源模型达到特定基准与开放权重模型追平该基准之间的时间跨度——作者量化了开源社区落后于行业领先者的程度。

分析显示，旗舰级开放权重模型的发布通常比闭源前沿模型晚2到6个月。关键数据点包括：
*   **Llama 3.1 405B：** 滞后71天。
*   **DeepSeek-R1：** 滞后130天。
*   **Kimi K3.1 Pro（中国领跑者）：** 发布时滞后64天（到2026年12月增至93天）。
*   **Amazon Ergo（美国领跑者）：** 发布时滞后175天（到2026年12月增至177天）。

一个重要的发现是国际开放权重领军模型之间的性能差异。截至2026年底，中国领先的模型（Kimi K3.1 Pro）表现优于美国领先的开放权重模型（Amazon Ergo），领先优势约为三个月。

总之，虽然像虚构的“Claude Fable”系列这样的闭源模型继续设定行业天花板，但开放权重模型依然极具竞争力，其发布窗口与闭源模型相比仅保持着几个月的微小差距。

---

## 4. Cloudflare 将在 2027 年全面实现后量子化

**原文标题**: Cloudflare will be fully post-quantum in 2027

**原文链接**: [https://blog.cloudflare.com/project-quantum-leap/](https://blog.cloudflare.com/project-quantum-leap/)

Cloudflare 宣布正在加速向全面后量子基础设施的转型，将目标完成日期从 2029 年提前至 **2027 年**。这一转变主要受到 AI 加速研究所带来的威胁，以及美国国家安全机构（NSA 和 CISA）近期针对经典 RSA 和椭圆曲线加密漏洞警告的驱动。

基于十年的研究，Cloudflare 已有 73% 的浏览器流量采用了后量子加密。虽然此前优先部署加密是为了防止“现在获取，稍后解密”的攻击，但该公司目前正加速推进**后量子身份验证**，以确保数字身份的安全。这项工作的核心是开发 Merkle 树证书 (MTCs) 和后量子证书颁发机构。

**关键里程碑：**
*   **2026 年：** 内部系统和证书颁发机构将全面支持后量子密码学 (PQC)。
*   **2027 年第 1 季度：** Cloudflare 将开始签发后量子 MTC 证书以支持 WebPKI。
*   **2027 年第 2 季度：** 所有接口（JWT 令牌、TLS 和 SSH）都将支持后量子协议。
*   **2027 年底：** 所有产品、内部基础设施和关键供应商必须全面实现后量子化。

Cloudflare 强调，这些升级将**不收取额外费用**，以履行其构建更安全互联网的承诺。目前，客户已在“访客到 Cloudflare”的连接中受益于 PQC，公司正通过 Cloudflare Tunnel 和其他企业网络工具，扩大对“Cloudflare 到源站”连接的支持。通过与标准制定机构和开源供应商合作，Cloudflare 旨在引领全球迁移，保护数据免受未来量子计算的威胁。

---

## 5. 隆重推出 MiniMax M4

**原文标题**: Introducing MiniMax M4

**原文链接**: [https://github.com/MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4)

MiniMax 宣布推出 **MiniMax-M4**，这是一款高性能、开放权重、原生多模态的混合专家 (MoE) 模型。该模型拥有 **2.74 万亿总参数量**，每 token 的**激活参数量为 660 亿**，并支持高达 **100 万 token 的超长上下文窗口**。

关键技术与性能亮点包括：

*   **硬件效率：** 通过深度的模型-系统协同设计和硬件感知架构，M4 最大化了在各类加速器上的计算利用率。为解决存储限制，MiniMax 引入了 **MiniMax 稀疏注意力机制 2 (MSA2)** 和 **MFlashKV**，允许将 KV 缓存卸载到 SSD 而不增加延迟。
*   **创新训练：** 该模型采用“先扩展后收缩”的策略开发。首先在多个集群上并行训练专业化模型，随后通过**多教师同分布蒸馏 (MOPD)** 将其专业能力整合至单个模型中。
*   **性能：** M4 在长序列编程和智能体任务中展现出极具竞争力的能力。该模型专为高推理效率而设计；例如，在昇腾 950DT 加速器上，它的吞吐量更高、延迟更低，性能优于许多在 GB300 硬件上运行的更小规模模型。

MiniMax 计划于近期发布模型权重，这标志着开放权重 AI 社区的一次重大进步。

---

## 6. Rex 现已向所有人开放。

**原文标题**: Rex is now available to everyone

**原文链接**: [https://www.superlogical.com/updates/rex-available-to-everyone](https://www.superlogical.com/updates/rex-available-to-everyone)

Rex 已正式取消候补名单，现已向公众开放，无需账号或邀请。Rex 被描述为一款“神奇”的终端，它将高性能原生前端与强大的多路复用后端相结合，旨在让远程机器的使用体验如同本地主机一般。

**核心功能与平台：**
*   **可用性：** Rex 目前作为原生旗舰应用支持 macOS（需 macOS 15+）以及 iOS/iPadOS。
*   **Rex Server：** 用户可以在 Linux、Windows 和 FreeBSD 上运行 Rex Server，通过 SSH 或 Tailscale 管理远程工作负载。
*   **持久性：** 会话在服务器上运行，这意味着即使断开连接，工作仍会继续。在发生崩溃或重启后，编辑器和进程会恢复到之前中断的确切位置。
*   **原生体验：** macOS 应用拥有流畅的动画、命令面板、41 种主题以及“活动模式”（Activity Mode），该模式可按状态（正在工作、等待中或已完成）对进程进行分类。
*   **自动化：** Rex 专为脚本和 AI 代理驱动而设计，其 CLI 允许进行底层交互，例如通过 API 而非屏幕抓取来打开窗格和流式传输事件。

**隐私与成本：**
Rex 完全免费且无需账号。开发者强调隐私保护，声明该应用不包含任何遥测、分析或追踪功能。所有数据均由用户自行托管，保持私密。

**未来路线图：**
虽然 Rex Server 已支持多种操作系统，但原生 Windows 客户端目前正处于 Alpha 阶段（目标定于 2027 年），原生 Linux 客户端则计划在未来一年内开始开发。

---

## 7. 大海牛：人类导致的首例海洋哺乳动物历史性灭绝

**原文标题**: Steller's sea cow: First historical extinction of a marine mammal at human hands

**原文链接**: [https://www.nhm.ac.uk/discover/stellers-sea-cow-first-historical-extinction-of-marine-mammal-at-human-hands.html](https://www.nhm.ac.uk/discover/stellers-sea-cow-first-historical-extinction-of-marine-mammal-at-human-hands.html)

The article chronicles the tragic disappearance of **Steller’s sea cow**, the first marine mammal in recorded history to be driven to extinction by human activity. 

First described by naturalist Georg Wilhelm Steller during a 1741 Russian expedition, the species was completely eradicated by **1768**. This total extinction occurred just **27 years** after its discovery by Westerners.

A massive relative of modern manatees and dugongs, Steller's sea cow was targeted by sailors and fur traders who prized the animal for its abundant meat, fat, and skin. Because the animals were slow-moving and lived in shallow waters around the Commander Islands, they were easy targets for overexploitation. 

The rapid loss of this unique mega-mammal serves as a stark early example of the **Anthropocene**, highlighting the devastating speed at which human intervention and unregulated hunting can permanently destroy a species.

---

## 8. Launching S3 Wormhole

**原文标题**: Launching S3 Wormhole

**原文链接**: [https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html)

生成摘要时出错

---

## 9. This Lady Is Hitting Every Shop in NYC (2024)

**原文标题**: This Lady Is Hitting Every Shop in NYC (2024)

**原文链接**: [https://annekadet.substack.com/p/locavore](https://annekadet.substack.com/p/locavore)

In her article "This Lady Is Hitting Every Shop in NYC," Anne Kadet profiles Sibel Mithat, a New Yorker on an ambitious quest to visit every retail storefront in New York City. Estimating the total number of shops at nearly 80,000, Mithat’s "locavore" mission is an effort to deeply engage with the city’s geography and support its local business ecosystem.

Driven by a distaste for the sterile convenience of online shopping and the dominance of Amazon, Mithat treats her exploration as a personal challenge and a celebration of urban life. She systematically tackles the city neighborhood by neighborhood, often purchasing a small item or "token" to support the merchants she encounters. Her journey is documented on Instagram, where she highlights the unique, quirky, and obscure businesses that provide the city with its distinct character.

The project highlights the staggering scale of New York’s commercial landscape and the constant state of flux within its neighborhoods. Despite the physical toll and the seemingly impossible timeline of the task, Mithat views the endeavor as a means of discovery and human connection. By choosing to step inside every door—from high-end boutiques to humble hardware stores—she advocates for the preservation of the "brick-and-mortar" experience and celebrates the serendipity found only through physical exploration. Ultimately, the article portrays Mithat’s journey as a love letter to the diversity and resilience of New York City’s streets.

---

## 10. Show HN: Nixorium – NixOS fleet management, in daily use in my school's labs

**原文标题**: Show HN: Nixorium – NixOS fleet management, in daily use in my school's labs

**原文链接**: [https://github.com/giovantenne/nixorium](https://github.com/giovantenne/nixorium)

Nixorium is an open-source, NixOS-based fleet management system designed to manage school computer labs as a single, unified machine. Developed by a teacher in 2024 and currently used in Italian schools, it addresses the challenges of maintaining identical, reproducible desktop environments in settings where internet access is often restricted or unreliable.

**Core Functionality**
The system uses a "local-first" architecture consisting of one **controller** and multiple **student PCs**. The controller maintains the entire lab's configuration—software, accounts, and desktop settings—in a single private repository. It serves as a local package cache and deployment server, allowing student PCs to be installed and updated over the local network via PXE boot or USB without needing direct internet access.

**Key Features for Administrators**
*   **Declarative Consistency:** NixOS ensures all machines remain identical and prevents "configuration drift."
*   **Guided Management:** A dedicated menu handles everyday tasks like software updates and system recovery.
*   **AI Assistant:** An optional paid add-on allows admins to request lab customizations using natural language.
*   **Stateless Desktops:** Student PCs return to a clean state at every boot, though the system saves snapshots to recover lost student files.

**Classroom Management for Teachers**
Nixorium includes a classroom dashboard that allows teachers to:
*   Monitor student screens in real-time.
*   Take remote control or lock workstations.
*   Share their screen or distribute/collect files.
*   Toggle internet access for specific PCs.

Licensed under the MIT License, Nixorium leverages robust NixOS tools like Harmonia for caching and Disko for disk partitioning. It provides a modern, reproducible alternative to traditional manual imaging, specifically tailored for the technical and budgetary constraints of educational environments.

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 2 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 3 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 4 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 5 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 6 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 7 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 8 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 9 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 10 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 11 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 12 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 13 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 14 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 15 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 16 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 17 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 18 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 19 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 20 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 21 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 22 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 23 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 24 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 25 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 26 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 27 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 28 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 29 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 30 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 31 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 32 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 33 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 34 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 35 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 36 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 37 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 38 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 39 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 40 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 41 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 42 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 43 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 44 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 45 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 46 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 47 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 48 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 49 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 50 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 51 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 52 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 53 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 54 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 55 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 56 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 57 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 58 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 59 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 60 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 61 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 62 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 63 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 64 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 65 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 66 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 67 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 68 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 69 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 70 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 71 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 72 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 73 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 74 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 75 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 76 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 77 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 78 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 79 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 80 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 81 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 82 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 83 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 84 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 85 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 86 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 87 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 88 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 89 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 90 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 91 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 92 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 93 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 94 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 95 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 96 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 97 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 98 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 99 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 100 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 101 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 102 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 103 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 104 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 105 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 106 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 107 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 108 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 109 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 110 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 111 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 112 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 113 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 114 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 115 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 116 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 117 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 118 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 119 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 120 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 121 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 122 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 123 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 124 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 125 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 126 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 127 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 128 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 129 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 130 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 131 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 132 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 133 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 134 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 135 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 136 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 137 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 138 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 139 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 140 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 141 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 142 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 143 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 144 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 145 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 146 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 147 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 148 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 149 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 150 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 151 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 152 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 153 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 154 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 155 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 156 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 157 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 158 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 159 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 160 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 161 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 162 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 163 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 164 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 165 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 166 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 167 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 168 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 169 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 170 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 171 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 172 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 173 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 174 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 175 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 176 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 177 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 178 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 179 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 180 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 181 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 182 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 183 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 184 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 185 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 186 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 187 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 188 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 189 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 190 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 191 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 192 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 193 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 194 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 195 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 196 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 197 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 198 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 199 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 200 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 201 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 202 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 203 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 204 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 205 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 206 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 207 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 208 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 209 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 210 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 211 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 212 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 213 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 214 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 215 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 216 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 217 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 218 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 219 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 220 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 221 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 222 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 223 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 224 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 225 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 226 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 227 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 228 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 229 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 230 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 231 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 232 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 233 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 234 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 235 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 236 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 237 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 238 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 239 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 240 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 241 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 242 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 243 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 244 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 245 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 246 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 247 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 248 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 249 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 250 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 251 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 252 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 253 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 254 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 255 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 256 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 257 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 258 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 259 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 260 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 261 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 262 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 263 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 264 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 265 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 266 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 267 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 268 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 269 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 270 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 271 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 272 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 273 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 274 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 275 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 276 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 277 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 278 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 279 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 280 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 281 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 282 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 283 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 284 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 285 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 286 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 287 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 288 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 289 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 290 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 291 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 292 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 293 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 294 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 295 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 296 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 297 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 298 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 299 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 300 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 301 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 302 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 303 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 304 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 305 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 306 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 307 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 308 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 309 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 310 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 311 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 312 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 313 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 314 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 315 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 316 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 317 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 318 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 319 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 320 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 321 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 322 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 323 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 324 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 325 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 326 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 327 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 328 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 329 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 330 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 331 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 332 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 333 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 334 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 335 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 336 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 337 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 338 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 339 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 340 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 341 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 342 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 343 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 344 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 345 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 346 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 347 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 348 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 349 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 350 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 351 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 352 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 353 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 354 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 355 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 356 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 357 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 358 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 359 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 360 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 361 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 362 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 363 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 364 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 365 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 366 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 367 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 368 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 369 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 370 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 371 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 372 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 373 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 374 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 375 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 376 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 377 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 378 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 379 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 380 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 381 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 382 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 383 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 384 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 385 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 386 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 387 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 388 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 389 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 390 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 391 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 392 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 393 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 394 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 395 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 396 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 397 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 398 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 399 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 400 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 401 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 402 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 403 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 404 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 405 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 406 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 407 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 408 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 409 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 410 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 411 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 412 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 413 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 414 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 415 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 416 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 417 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 418 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 419 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 420 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 421 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 422 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 423 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 424 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 425 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 426 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 427 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 428 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 429 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 430 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 431 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 432 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 433 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 434 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 435 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 436 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 437 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 438 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 439 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 440 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 441 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 442 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 443 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 444 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 445 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 446 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 447 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 448 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 449 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 450 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 451 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 452 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 453 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 454 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 455 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 456 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 457 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 458 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 459 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 460 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 461 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 462 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 463 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 464 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 465 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 466 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 467 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 468 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 469 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 470 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 471 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 472 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 473 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 474 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 475 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 476 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 477 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 478 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 479 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 480 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 481 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 482 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 483 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 484 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 485 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 486 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 487 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 488 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 489 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 490 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 491 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 492 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 493 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 494 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 495 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 496 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 497 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 498 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 499 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 500 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 501 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 502 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 503 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 504 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 505 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 506 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 507 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 508 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 509 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 510 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 511 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 512 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 513 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 514 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 515 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 516 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 517 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 518 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 519 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 520 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 521 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 522 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 523 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 524 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 525 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 526 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 527 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 528 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 529 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 530 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 531 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 532 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 533 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 534 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 535 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 536 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 537 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 538 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 539 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 540 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 541 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 542 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 543 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 544 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 545 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 546 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 547 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 548 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 549 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 550 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 551 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 552 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 553 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 554 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 555 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 556 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 557 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 558 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 559 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 560 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 561 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 562 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 563 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 564 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 565 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 566 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 567 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 568 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 569 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 570 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 571 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 572 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 573 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 574 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 575 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 576 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 577 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 578 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 579 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 580 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 581 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 582 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 583 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 584 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 585 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 586 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 587 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 588 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 589 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 590 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 591 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 592 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 593 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 594 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 595 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 596 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 597 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 598 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 599 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 600 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 601 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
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
| 616 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
