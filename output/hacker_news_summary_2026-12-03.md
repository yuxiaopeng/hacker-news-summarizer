# Hacker News 热门文章摘要 (2026-12-03)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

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

## 11. Show HN: ArchLang – floor plans as code, compiled to SVG/DXF/PDF

**原文标题**: Show HN: ArchLang – floor plans as code, compiled to SVG/DXF/PDF

**原文链接**: [https://playground.archlang.uk/](https://playground.archlang.uk/)

生成摘要时出错

---

## 12. I wish we’d stop talking about how we’re going to cure cancer

**原文标题**: I wish we’d stop talking about how we’re going to cure cancer

**原文链接**: [https://www.science.org/content/blog-post/stop-it-just-stop-it](https://www.science.org/content/blog-post/stop-it-just-stop-it)

生成摘要时出错

---

## 13. Bayer's 'Feed a Bee' campaign was used to fight bee protections

**原文标题**: Bayer's 'Feed a Bee' campaign was used to fight bee protections

**原文链接**: [https://www.grilled.media/feed-a-bee/](https://www.grilled.media/feed-a-bee/)

生成摘要时出错

---

## 14. What Could Object Pascal Look Like in 2030?

**原文标题**: What Could Object Pascal Look Like in 2030?

**原文链接**: [https://blogs.remobjects.com/2026/12/02/a-vision-for-pascal-2030-at-ekon/](https://blogs.remobjects.com/2026/12/02/a-vision-for-pascal-2030-at-ekon/)

生成摘要时出错

---

## 15. Transferring Human Thoughts into Qwen

**原文标题**: Transferring Human Thoughts into Qwen

**原文链接**: [https://ruxytrace.com/research/thought-transfer/](https://ruxytrace.com/research/thought-transfer/)

生成摘要时出错

---

## 16. Post-quantum key exchange in Tailscale v1.106

**原文标题**: Post-quantum key exchange in Tailscale v1.106

**原文链接**: [https://tailscale.com/blog/pqc-key-exchange](https://tailscale.com/blog/pqc-key-exchange)

生成摘要时出错

---

## 17. Anatomy of an AI Kill Chain

**原文标题**: Anatomy of an AI Kill Chain

**原文链接**: [https://ai-killchain.airwars.org](https://ai-killchain.airwars.org)

生成摘要时出错

---

## 18. Show HN: misa77 – Up to 3x faster decompression than zstd, with better ratios

**原文标题**: Show HN: misa77 – Up to 3x faster decompression than zstd, with better ratios

**原文链接**: [https://github.com/welcome-to-the-sunny-side/misa77/tree/main](https://github.com/welcome-to-the-sunny-side/misa77/tree/main)

生成摘要时出错

---

## 19. Adobe Acrobat Pro 2020 perpetual license no longer supported

**原文标题**: Adobe Acrobat Pro 2020 perpetual license no longer supported

**原文链接**: [https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778)

生成摘要时出错

---

## 20. Show HN: Even More Gestures – Mac trackpad gestures with presets for 60 apps

**原文标题**: Show HN: Even More Gestures – Mac trackpad gestures with presets for 60 apps

**原文链接**: [https://github.com/parterburn/even-more-gestures](https://github.com/parterburn/even-more-gestures)

生成摘要时出错

---

## 21. Mistral Crash Dynamics, aka Crashtral

**原文标题**: Mistral Crash Dynamics, aka Crashtral

**原文链接**: [https://mistral.ai/news/mistral-crash-dynamics/](https://mistral.ai/news/mistral-crash-dynamics/)

生成摘要时出错

---

## 22. Show HN: Simulating a 1975 dungeon board game to fix its class balance

**原文标题**: Show HN: Simulating a 1975 dungeon board game to fix its class balance

**原文链接**: [https://github.com/someben/dungeon-bang](https://github.com/someben/dungeon-bang)

生成摘要时出错

---

## 23. Sift: The Lisp formatter I kept trying to write (+lint and LSP)

**原文标题**: Sift: The Lisp formatter I kept trying to write (+lint and LSP)

**原文链接**: [https://jointhefreeworld.org/blog/articles/lisps/sift-the-lisp-formatter-i-kept-trying-to-write/](https://jointhefreeworld.org/blog/articles/lisps/sift-the-lisp-formatter-i-kept-trying-to-write/)

生成摘要时出错

---

## 24. NSA advises immediate transition to post-quantum cryptography

**原文标题**: NSA advises immediate transition to post-quantum cryptography

**原文链接**: [https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

The National Security Agency (NSA) has issued a critical advisory urging the immediate transition to post-quantum cryptography (PQC) for all National Security Systems (NSS). This move is designed to defend against the future threat of Cryptanalytically Relevant Quantum Computers (CRQCs), which will be capable of breaking the public-key cryptography currently used to secure digital communications.

The cornerstone of this transition is the **Commercial National Security Algorithm Suite 2.0 (CNSA 2.0)**. Following the National Institute of Standards and Technology’s (NIST) recent release of finalized PQC standards, the NSA has identified the specific algorithms required for the next generation of security:

*   **ML-KEM** (formerly Kyber) for key encapsulation and public key encryption.
*   **ML-DSA** (formerly Dilithium) for digital signatures.
*   **SLH-DSA** (formerly SPHINCS+) as a secondary, stateless hash-based digital signature option.

The NSA emphasizes that the transition is not a distant goal but an immediate necessity. This urgency is driven by the risk of "harvest now, decrypt later" attacks, where adversaries collect encrypted data today with the intent of decrypting it once quantum technology matures. 

The advisory serves as a roadmap for vendors, developers, and government agencies to phase out legacy algorithms—such as RSA and Elliptic Curve—and implement CNSA 2.0-compliant solutions. By starting the migration now, the NSA aims to ensure that the nation’s most sensitive data remains protected against both classical and future quantum-based threats. This guidance aligns with mandates established in National Security Memorandum 10 (NSM-10) and the Quantum Computing Cybersecurity Preparedness Act.

---

## 25. Rex is now publicly available

**原文标题**: Rex is now publicly available

**原文链接**: [https://www.superlogical.com/rex](https://www.superlogical.com/rex)

生成摘要时出错

---

## 26. Jiga (YC W21) Is Hiring Staff Product Manager to Make Manufacturing Great Again

**原文标题**: Jiga (YC W21) Is Hiring Staff Product Manager to Make Manufacturing Great Again

**原文链接**: [https://jiga.io/about-us/](https://jiga.io/about-us/)

生成摘要时出错

---

## 27. Goldman Sachs is seeing the first signs of AI taking American jobs

**原文标题**: Goldman Sachs is seeing the first signs of AI taking American jobs

**原文链接**: [https://finance.yahoo.com/markets/article/goldman-sachs-is-seeing-the-first-signs-of-ai-taking-american-jobs-191438734.html](https://finance.yahoo.com/markets/article/goldman-sachs-is-seeing-the-first-signs-of-ai-taking-american-jobs-191438734.html)

生成摘要时出错

---

## 28. Agent harnesses need their eBPF

**原文标题**: Agent harnesses need their eBPF

**原文链接**: [https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/)

生成摘要时出错

---

## 29. We moved 1.7 TB off pgvector to our own Rust search engine

**原文标题**: We moved 1.7 TB off pgvector to our own Rust search engine

**原文链接**: [https://circleback.ai/blog/moving-meeting-search-off-postgres-and-pgvector](https://circleback.ai/blog/moving-meeting-search-off-postgres-and-pgvector)

生成摘要时出错

---

## 30. The E-ink Computing Challenge

**原文标题**: The E-ink Computing Challenge

**原文链接**: [https://riddle.press/the-e-ink-computing-challenge/](https://riddle.press/the-e-ink-computing-challenge/)

生成摘要时出错

---

## 31. Bickering Buildings: A Dialogue Between the Churches of Athens in 1854

**原文标题**: Bickering Buildings: A Dialogue Between the Churches of Athens in 1854

**原文链接**: [https://publicdomainreview.org/essay/bickering-buildings/](https://publicdomainreview.org/essay/bickering-buildings/)

生成摘要时出错

---

## 32. Tiny UV light chip could help shrink quantum computers

**原文标题**: Tiny UV light chip could help shrink quantum computers

**原文链接**: [https://www.sciencedaily.com/releases/2026/11/261126063333.htm](https://www.sciencedaily.com/releases/2026/11/261126063333.htm)

生成摘要时出错

---

## 33. Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

**原文标题**: Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

**原文链接**: [https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)

生成摘要时出错

---

## 34. After a year of tinkering, my factory is finally running smoothly

**原文标题**: After a year of tinkering, my factory is finally running smoothly

**原文链接**: [https://twitter.com/Steve_Yegge/status/2127977854944288923](https://twitter.com/Steve_Yegge/status/2127977854944288923)

生成摘要时出错

---

## 35. HTML esoterica – en-GB vs. en_GB

**原文标题**: HTML esoterica – en-GB vs. en_GB

**原文链接**: [https://www.htmhell.dev/adventcalendar/2026/1/](https://www.htmhell.dev/adventcalendar/2026/1/)

生成摘要时出错

---

## 36. Creating Logic Using Waves: Photonic Gates [video]

**原文标题**: Creating Logic Using Waves: Photonic Gates [video]

**原文链接**: [https://www.youtube.com/watch?v=ln0zZcQXv38](https://www.youtube.com/watch?v=ln0zZcQXv38)

生成摘要时出错

---

## 37. Why the NSA Wants You to Hurry

**原文标题**: Why the NSA Wants You to Hurry

**原文链接**: [https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/](https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/)

生成摘要时出错

---

## 38. What to Make of the NSA Advisory

**原文标题**: What to Make of the NSA Advisory

**原文链接**: [https://words.filippo.io/nsa-advisory/](https://words.filippo.io/nsa-advisory/)

生成摘要时出错

---

## 39. Vatican finds 'exploding' caseload of nuns and friars in religious orders abused

**原文标题**: Vatican finds 'exploding' caseload of nuns and friars in religious orders abused

**原文链接**: [https://apnews.com/article/vatican-abuse-nuns-vulnerability-pope-76ddbc2abb7e96102c1dc03ddc352460](https://apnews.com/article/vatican-abuse-nuns-vulnerability-pope-76ddbc2abb7e96102c1dc03ddc352460)

生成摘要时出错

---

## 40. Joint statement on transition to post-quantum cryptography

**原文标题**: Joint statement on transition to post-quantum cryptography

**原文链接**: [https://openai.com/index/joint-statement-post-quantum-cryptography/](https://openai.com/index/joint-statement-post-quantum-cryptography/)

生成摘要时出错

---

## 41. All software sucks (2007)

**原文标题**: All software sucks (2007)

**原文链接**: [https://harmful.cat-v.org/software/](https://harmful.cat-v.org/software/)

生成摘要时出错

---

## 42. Zig gets improved float parser/formatter

**原文标题**: Zig gets improved float parser/formatter

**原文链接**: [https://codeberg.org/ziglang/zig/pulls/37793](https://codeberg.org/ziglang/zig/pulls/37793)

生成摘要时出错

---

## 43. Dev behind unofficial GTA 6 PC port allegedly arrested over Claude AI exploit

**原文标题**: Dev behind unofficial GTA 6 PC port allegedly arrested over Claude AI exploit

**原文链接**: [https://www.dexerto.com/gta/dev-behind-unofficial-gta-6-pc-port-allegedly-arrested-over-600000-claude-ai-exploit-3433669/](https://www.dexerto.com/gta/dev-behind-unofficial-gta-6-pc-port-allegedly-arrested-over-600000-claude-ai-exploit-3433669/)

生成摘要时出错

---

## 44. Detroit woman's personalized plate triggers traffic stops, gunpoint encounters

**原文标题**: Detroit woman's personalized plate triggers traffic stops, gunpoint encounters

**原文链接**: [https://www.clickondetroit.com/news/local/2026/12/02/detroit-womans-personalized-plate-triggers-repeated-traffic-stops-gunpoint-encounters/](https://www.clickondetroit.com/news/local/2026/12/02/detroit-womans-personalized-plate-triggers-repeated-traffic-stops-gunpoint-encounters/)

生成摘要时出错

---

## 45. Anthropic and OpenAI should release their secret internal models

**原文标题**: Anthropic and OpenAI should release their secret internal models

**原文链接**: [https://www.dwarkesh.com/p/no-internal-external-gap](https://www.dwarkesh.com/p/no-internal-external-gap)

生成摘要时出错

---

## 46. Show HN: HyScribe – A drop-in replacement for WordPress, written in Rust

**原文标题**: Show HN: HyScribe – A drop-in replacement for WordPress, written in Rust

**原文链接**: [https://github.com/hyscaler/HyScribe](https://github.com/hyscaler/HyScribe)

生成摘要时出错

---

## 47. Mozilla is accelerating its post-quantum transition after NSA advisory

**原文标题**: Mozilla is accelerating its post-quantum transition after NSA advisory

**原文链接**: [https://blog.mozilla.org/en/mozilla/post-quantum-transition/](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

生成摘要时出错

---

## 48. Navigating Stanisław Lem

**原文标题**: Navigating Stanisław Lem

**原文链接**: [https://pankajpipada.com/posts/2026-11-30-stanislaw-lem-works/](https://pankajpipada.com/posts/2026-11-30-stanislaw-lem-works/)

生成摘要时出错

---

## 49. Show HN: Mallard 1.0 – Qwen 3.8 with 5.2x smaller KV cache, similar performance

**原文标题**: Show HN: Mallard 1.0 – Qwen 3.8 with 5.2x smaller KV cache, similar performance

**原文链接**: [https://huggingface.co/obitresearch/Obit-Mallard-1.0-27B](https://huggingface.co/obitresearch/Obit-Mallard-1.0-27B)

生成摘要时出错

---

## 50. Giant methane cloud spotted in gas supply fueling xAI data center

**原文标题**: Giant methane cloud spotted in gas supply fueling xAI data center

**原文链接**: [https://blog.datadesk.eco/p/xai-data-centre-methane](https://blog.datadesk.eco/p/xai-data-centre-methane)

生成摘要时出错

---

## 51. Amber Eye: a Slay the Spire engine approaching top-level play

**原文标题**: Amber Eye: a Slay the Spire engine approaching top-level play

**原文链接**: [https://8e9f.github.io/amber_eye/](https://8e9f.github.io/amber_eye/)

生成摘要时出错

---

## 52. Dfdu: Fast disk usage browser for the terminal and desktop

**原文标题**: Dfdu: Fast disk usage browser for the terminal and desktop

**原文链接**: [https://github.com/jordond/dfdu](https://github.com/jordond/dfdu)

生成摘要时出错

---

## 53. Optimizing Decision Models by Asking Side Questions

**原文标题**: Optimizing Decision Models by Asking Side Questions

**原文链接**: [https://www.cmpnd.ai/blog/optimizing-decision-models-side-questions.html](https://www.cmpnd.ai/blog/optimizing-decision-models-side-questions.html)

生成摘要时出错

---

## 54. The bitter lesson ate your AI factory

**原文标题**: The bitter lesson ate your AI factory

**原文链接**: [https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/)

生成摘要时出错

---

## 55. AI adoption is an org design problem

**原文标题**: AI adoption is an org design problem

**原文链接**: [https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem](https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem)

生成摘要时出错

---

## 56. Show HN: Open-source guitar practice studio with stem extraction and NAM rigs

**原文标题**: Show HN: Open-source guitar practice studio with stem extraction and NAM rigs

**原文链接**: [https://guitarist.tools](https://guitarist.tools)

生成摘要时出错

---

## 57. The end of freelance web development

**原文标题**: The end of freelance web development

**原文链接**: [https://marcarea.com/weblog/2026/11/04/ai-and-me](https://marcarea.com/weblog/2026/11/04/ai-and-me)

生成摘要时出错

---

## 58. Simple Bar Graphs with HTML and CSS Variables

**原文标题**: Simple Bar Graphs with HTML and CSS Variables

**原文链接**: [https://ohheybrian.com/blog/](https://ohheybrian.com/blog/)

生成摘要时出错

---

## 59. Meta Announces IRL App

**原文标题**: Meta Announces IRL App

**原文链接**: [https://irl.meta.com/](https://irl.meta.com/)

生成摘要时出错

---

## 60. Nvidia partners with SpaceX to launch datacenters into space

**原文标题**: Nvidia partners with SpaceX to launch datacenters into space

**原文链接**: [https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880)

生成摘要时出错

---

## 61. NYC mayor's office first-ever Public Artist in Residence: a data journalist

**原文标题**: NYC mayor's office first-ever Public Artist in Residence: a data journalist

**原文链接**: [https://www.fastcompany.com/91651614/the-nyc-mayors-office-just-named-its-first-ever-artist-in-residence-mona-chalabi](https://www.fastcompany.com/91651614/the-nyc-mayors-office-just-named-its-first-ever-artist-in-residence-mona-chalabi)

生成摘要时出错

---

## 62. Memory Safety for Skeptics – Queue

**原文标题**: Memory Safety for Skeptics – Queue

**原文链接**: [https://queue.acm.org/doi/10.1145/3773095](https://queue.acm.org/doi/10.1145/3773095)

生成摘要时出错

---

## 63. Free weekly UK online supermarket shelf-price index (CC BY 4.0 CSV)

**原文标题**: Free weekly UK online supermarket shelf-price index (CC BY 4.0 CSV)

**原文链接**: [https://data.yappman.com/shelf-price-index/](https://data.yappman.com/shelf-price-index/)

生成摘要时出错

---

## 64. GameMaker adopts Godot's AI policy, hoping to establish consistency

**原文标题**: GameMaker adopts Godot's AI policy, hoping to establish consistency

**原文链接**: [https://gamemaker.io/en/blog/gamemaker-ai-contributions](https://gamemaker.io/en/blog/gamemaker-ai-contributions)

生成摘要时出错

---

## 65. Subminute CI

**原文标题**: Subminute CI

**原文链接**: [https://engineering.moab.com/posts/subminute-ci/](https://engineering.moab.com/posts/subminute-ci/)

生成摘要时出错

---

## 66. Taxing Animal Burps

**原文标题**: Taxing Animal Burps

**原文链接**: [https://opinion.inquirer.net/178735/taxing-animal-burps](https://opinion.inquirer.net/178735/taxing-animal-burps)

生成摘要时出错

---

## 67. Finding faster quantum algorithms with agents and formal verification

**原文标题**: Finding faster quantum algorithms with agents and formal verification

**原文链接**: [https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)

生成摘要时出错

---

## 68. Show HN: Pryzmera – Fast PDF viewer fully rendering on the GPU

**原文标题**: Show HN: Pryzmera – Fast PDF viewer fully rendering on the GPU

**原文链接**: [https://pryzmera.com/](https://pryzmera.com/)

生成摘要时出错

---

## 69. New Organ Transplant Rule Allows Organ Procurement Surgeons to Cause Brain Death

**原文标题**: New Organ Transplant Rule Allows Organ Procurement Surgeons to Cause Brain Death

**原文链接**: [https://nrlc.org/nrlnewstoday/2026/11/new-organ-transplant-rule-allows-organ-procurement-surgeons-to-cause-brain-death/](https://nrlc.org/nrlnewstoday/2026/11/new-organ-transplant-rule-allows-organ-procurement-surgeons-to-cause-brain-death/)

生成摘要时出错

---

## 70. Kagi Us-East4 Outage

**原文标题**: Kagi Us-East4 Outage

**原文链接**: [https://status.kagi.com/cmx6g51q90c2t1bp7gdhw9x95](https://status.kagi.com/cmx6g51q90c2t1bp7gdhw9x95)

生成摘要时出错

---

## 71. Amazon Ergo: A fast, cost-effective open-weights model

**原文标题**: Amazon Ergo: A fast, cost-effective open-weights model

**原文链接**: [https://www.aboutamazon.com/amazon-ergo](https://www.aboutamazon.com/amazon-ergo)

生成摘要时出错

---

## 72. Truss: A programming language optimized for agent-written software

**原文标题**: Truss: A programming language optimized for agent-written software

**原文链接**: [https://github.com/finiteloop/truss](https://github.com/finiteloop/truss)

生成摘要时出错

---

## 73. Show HN: Self-hosted Docker image registry. One container, two simple accounts

**原文标题**: Show HN: Self-hosted Docker image registry. One container, two simple accounts

**原文链接**: [https://github.com/dellarb/registreasy](https://github.com/dellarb/registreasy)

生成摘要时出错

---

## 74. The Michigan Left is a clever highway fix for cutting left-turn crashes

**原文标题**: The Michigan Left is a clever highway fix for cutting left-turn crashes

**原文链接**: [https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/](https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/)

生成摘要时出错

---

## 75. Open source theater: How to fake a multinational on a hobby budget

**原文标题**: Open source theater: How to fake a multinational on a hobby budget

**原文链接**: [https://jcoffey.dev/articles/open-source-theater/](https://jcoffey.dev/articles/open-source-theater/)

生成摘要时出错

---

## 76. Don't Trust People Who Talk Like This

**原文标题**: Don't Trust People Who Talk Like This

**原文链接**: [https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this)

生成摘要时出错

---

## 77. World's largest wildlife crossing–over California Highway 101–opened yesterday

**原文标题**: World's largest wildlife crossing–over California Highway 101–opened yesterday

**原文链接**: [https://www.washingtonpost.com/nation/2026/12/02/worlds-largest-wildlife-crossing-aims-improve-dating-lives-cougars/](https://www.washingtonpost.com/nation/2026/12/02/worlds-largest-wildlife-crossing-aims-improve-dating-lives-cougars/)

生成摘要时出错

---

## 78. OpenSSH Post-Quantum Cryptography

**原文标题**: OpenSSH Post-Quantum Cryptography

**原文链接**: [https://www.openssh.org/pq.html](https://www.openssh.org/pq.html)

生成摘要时出错

---

## 79. CellGemma – Model built to help accelerate discovery of new cancer therapies

**原文标题**: CellGemma – Model built to help accelerate discovery of new cancer therapies

**原文链接**: [https://deepmind.google/models/gemma/cellgemma/](https://deepmind.google/models/gemma/cellgemma/)

生成摘要时出错

---

## 80. Four wallets dormant for 17 years move 50 BTC each after NSA quantum alert

**原文标题**: Four wallets dormant for 17 years move 50 BTC each after NSA quantum alert

**原文链接**: [https://www.coindesk.com/markets/2026/12/03/four-satoshi-era-wallets-move-50-btc-each-after-nearly-17-years](https://www.coindesk.com/markets/2026/12/03/four-satoshi-era-wallets-move-50-btc-each-after-nearly-17-years)

生成摘要时出错

---

## 81. Julia 1.13 brings REPL improvements and more

**原文标题**: Julia 1.13 brings REPL improvements and more

**原文链接**: [https://lwn.net/Articles/1108153/](https://lwn.net/Articles/1108153/)

生成摘要时出错

---

## 82. Laravel Go

**原文标题**: Laravel Go

**原文链接**: [https://github.com/laravel/go](https://github.com/laravel/go)

生成摘要时出错

---

## 83. The Uberization of Software

**原文标题**: The Uberization of Software

**原文链接**: [https://lsrx.net/blog/the-uberization-of-software](https://lsrx.net/blog/the-uberization-of-software)

生成摘要时出错

---

## 84. The Moat Is Sinking

**原文标题**: The Moat Is Sinking

**原文链接**: [https://sharamp.com/personal/moat/](https://sharamp.com/personal/moat/)

生成摘要时出错

---

## 85. Building z86: Lessons from Implementing an Out-of-Order x86 CPU on FPGA

**原文标题**: Building z86: Lessons from Implementing an Out-of-Order x86 CPU on FPGA

**原文链接**: [https://nand2mario.github.io/posts/2026/z86/](https://nand2mario.github.io/posts/2026/z86/)

生成摘要时出错

---

## 86. Workers' share of economic pie has slid to less than 50%

**原文标题**: Workers' share of economic pie has slid to less than 50%

**原文链接**: [https://www.wsj.com/economy/jobs/american-workers-gross-domestic-income-73176236](https://www.wsj.com/economy/jobs/american-workers-gross-domestic-income-73176236)

生成摘要时出错

---

## 87. B.C. home suspected of hosting North Korean 'laptop farm' raided by RCMP

**原文标题**: B.C. home suspected of hosting North Korean 'laptop farm' raided by RCMP

**原文链接**: [https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396](https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396)

生成摘要时出错

---

## 88. Bitcoin drops to 2 year low after NSA warns AI discoveries threaten cryptography

**原文标题**: Bitcoin drops to 2 year low after NSA warns AI discoveries threaten cryptography

**原文链接**: [https://www.euronews.com/2026/12/03/bitcoin-plunges-to-two-year-low-after-nsa-warns-ai-discoveries-threaten-cryptography](https://www.euronews.com/2026/12/03/bitcoin-plunges-to-two-year-low-after-nsa-warns-ai-discoveries-threaten-cryptography)

生成摘要时出错

---

## 89. Show HN: Warpspec – TLA+ model checking on a GPU, 4,600× faster than TLC

**原文标题**: Show HN: Warpspec – TLA+ model checking on a GPU, 4,600× faster than TLC

**原文链接**: [https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/](https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/)

生成摘要时出错

---

## 90. Newspaper design elements that often didn't make the transition to the web

**原文标题**: Newspaper design elements that often didn't make the transition to the web

**原文链接**: [https://www.newsonaut.com/articles/newspaper-design-elements-that-often-didnt-make-the-transition-to-the-web](https://www.newsonaut.com/articles/newspaper-design-elements-that-often-didnt-make-the-transition-to-the-web)

生成摘要时出错

---

## 91. A Step-by-Step Guide to Ruining Your Best Team

**原文标题**: A Step-by-Step Guide to Ruining Your Best Team

**原文链接**: [https://jamesjboyer.substack.com/p/a-step-by-step-guide-to-ruining-your-best-team](https://jamesjboyer.substack.com/p/a-step-by-step-guide-to-ruining-your-best-team)

生成摘要时出错

---

## 92. Dutch company sues OpenAI for 155M euros and wants its data out of ChatGPT

**原文标题**: Dutch company sues OpenAI for 155M euros and wants its data out of ChatGPT

**原文链接**: [https://maccus.fr/en/icecat-openai-lawsuit/](https://maccus.fr/en/icecat-openai-lawsuit/)

生成摘要时出错

---

## 93. Getting to Go: The Journey of Go's Garbage Collector (2018)

**原文标题**: Getting to Go: The Journey of Go's Garbage Collector (2018)

**原文链接**: [https://go.dev/blog/ismmkeynote](https://go.dev/blog/ismmkeynote)

生成摘要时出错

---

## 94. JOP – Java Optimized Processor

**原文标题**: JOP – Java Optimized Processor

**原文链接**: [https://www.jopdesign.com/](https://www.jopdesign.com/)

生成摘要时出错

---

## 95. Sans AI is a font to use on websites that AI crawlers can't read

**原文标题**: Sans AI is a font to use on websites that AI crawlers can't read

**原文链接**: [https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)

生成摘要时出错

---

## 96. Task Force Realizing AI's Promise for All Americans

**原文标题**: Task Force Realizing AI's Promise for All Americans

**原文链接**: [https://www.scsp.ai/realizing-ai-promise-for-all-americans/](https://www.scsp.ai/realizing-ai-promise-for-all-americans/)

生成摘要时出错

---

## 97. Apple honors Warren Buffett on their homepage

**原文标题**: Apple honors Warren Buffett on their homepage

**原文链接**: [https://www.apple.com](https://www.apple.com)

生成摘要时出错

---

## 98. John V. Blankenbaker, the maker of the Kenbak-1 computer, has died

**原文标题**: John V. Blankenbaker, the maker of the Kenbak-1 computer, has died

**原文链接**: [https://www.kenbak.com/johnblankenbaker](https://www.kenbak.com/johnblankenbaker)

生成摘要时出错

---

## 99. Show HN: Learn Japanese kanji by understanding their parts

**原文标题**: Show HN: Learn Japanese kanji by understanding their parts

**原文链接**: [https://p.migdal.pl/kanly/](https://p.migdal.pl/kanly/)

生成摘要时出错

---

## 100. Advent of Code 2026

**原文标题**: Advent of Code 2026

**原文链接**: [https://adventofcode.com/](https://adventofcode.com/)

生成摘要时出错

---

