# Hacker News 热门文章摘要 (2026-12-01)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. 对 Anthropic 格密码学研究发现的初步评估

**原文标题**: Initial Assessment of Anthropic's Findings on Lattice Cryptography

**原文链接**: [https://cirg.org/statements/1/](https://cirg.org/statements/1/)

Anthropic 最近披露了一项研究，发现了一种新的量子拟多项式时间算法，用于攻击结构化模格问题，而这些问题正是 NIST 后量子密码（PQC）标准（ML-KEM 和 ML-DSA）的基础。

尽管在理论上具有重大意义，但该攻击目前在规模上属于“天文级”，所需的量子计算资源远超现有方法，对当前的 NIST 标准不构成即时威胁。由于这些标准通过增加“秩”而非“度”来进行扩展，它们目前并不会受到所发现的特定渐近改进的影响。此外，该研究未发现新的经典（非量子）威胁，也未改进针对非结构化格的攻击；事实上，这些发现强化了非结构化格系统的理论安全基础。

**关键建议：**

*   **持续 PQC 转型：** 不要推迟向后量子系统的迁移，因为传统系统比新的 NIST 标准更容易受到量子攻击。
*   **最大化安全性：** 组织应采用其应用所能支持的最高安全级别，并利用结合不同数学基础的混合方案。
*   **密码敏捷性：** 系统设计应允许在未来出现技术突破时，能够快速更换单个加密方案。
*   **多元化：** NIST 和其他机构应优先标准化多样化的加密系统（即使是那些效率较低的系统），以便在结构化格安全性被进一步削弱时提供替代方案。
*   **协作：** 鼓励 AI 实验室与密码学界开展透明合作，以评估并构建具有韧性的系统。

总体而言，虽然研究结果突显了结构化格在长期理论上的脆弱性，但当前的 PQC 标准仍然是抵御未来量子计算机即时威胁最可行的防御手段。

---

## 2. 百思买将再次在门店正式销售实体媒体。

**原文标题**: Best Buy will officially sell physical media in stores again

**原文链接**: [https://media4k.pages.dev/best-buy-will-officially-sell-physical-media-in-stores-again/](https://media4k.pages.dev/best-buy-will-officially-sell-physical-media-in-stores-again/)

百思买（Best Buy）正式撤回了其在2024年做出的退出实体媒体市场的决定，宣布将电影光盘重新上架其实体门店。根据2026年11月30日的报道，该零售商正有针对性地转向高端市场，重新引入 **4K Ultra HD 蓝光发行版**，而非标准 DVD。

这一战略转型源于11月17日《奥德赛》（The Odyssey）在货架上成功“回归”后的表现。首席执行官杰森·邦菲格（Jason Bonfig）在公司财报电话会议上证实了这一举措，并指出收藏者兴趣正显著复苏。为了把握这一趋势，百思买还在14个地点开设“沉浸式音乐商店”，并将 4K UHD 新品带回其大部分门店。

此次复苏的关键亮点包括：
*   **直接线上销售：** 百思买已恢复通过其官网直接销售影片（此前仅限于第三方卖家），主打作品包括《超级马里奥银河大电影》、《挽救计划》（Project Hail Mary）以及《教父》等经典电影的 4K 套装。
*   **市场增长：** 尽管在流媒体时代实体媒体的总体销量有所下降，但 2026 年第三季度 4K UHD 的消费支出增长了 7.6%。
*   **行业支持：** Studio Distribution Services 总裁埃迪·坎宁安（Eddie Cunningham）对这一举措表示赞赏，并指出提高零售曝光度对于高端实体媒体领域至关重要。

这一反转标志着百思买对 2023 年声明的重大改变，当时该公司原计划逐步淘汰光盘，以腾出店面空间展示现代科技产品。公司现在承认，虽然休闲观影已转向流媒体，但一群充满热情的垂直领域收藏家仍在持续推动对高品质实体副本的需求。

---

## 3. Cloudflare Clairic System One 提取模型现已开放权重

**原文标题**: Cloudflare Clairic System One Extraction Models Are Now Open-Weight

**原文链接**: [https://blog.cloudflare.com/open-clairic/](https://blog.cloudflare.com/open-clairic/)

Cloudflare 宣布发布其 **Clairic System One** 提取模型的开放权重版本，标志着其向专注于前沿 AI 研究的“新实验室 (neolab)”转型。此次发布包含两个主要模型：更新后的 270 亿参数模型 **Clairic**，以及新型、更快速的 90 亿参数模型 **Clairic-flash**。

这些模型专为从非结构化来源进行高精度数据提取而设计，现在每条请求可处理 PDF 文档和多达四张图像。关键技术改进包括转向**并行槽位自回归架构 (parallel slot autoregressive architecture)**，这提升了文本和数字字段的准确度，并增加了用于处理算术、时长和预测的专用头。

此次发布的主要亮点包括：
*   **性能**：内部基准测试显示，这些模型在保持亚秒级延迟的同时，提取准确度显著优于 Liquid AI 和 Scaledown 等竞争对手。
*   **易用性**：两款模型均可通过 Cloudflare 的 Workers AI 平台获取，并作为开放权重模型发布在 Hugging Face 上。
*   **定价**：Cloudflare 采用“System One”计费模式，仅对输入 token 计费。虽然 27B 模型的标准价格为每百万输入 token 0.24 美元，9B 模型为 0.10 美元，但 Cloudflare 正在提供促销优惠，即在 2026 年 12 月 1 日前，**两款模型的价格均为每百万输入 token 0.10 美元**。

这些模型由更名后的 **Workers AI 超人工智能团队**开发，旨在为开发者提供高效、针对特定任务的替代方案，以取代昂贵的通用大语言模型（LLM）来处理数据提取工作负载。

---

## 4. 针对整数格与模格的银河级准多项式量子算法 [pdf]

**原文标题**: Galactic quasi-polynomial quantum algorithms for integral and module lattices [pdf]

**原文链接**: [https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

本文由**陈一镭**（Yilei Chen）撰写，介绍了一种突破性的量子算法，该算法显著提高了解决基于格的密码学（Lattice-based cryptography）中基本问题的理论效率，特别是**最短向量问题（SVP）**和**最近向量问题（CVP）**。

基于格的密码学是大多数现代后量子密码标准（如 Kyber 和 Dilithium）的基础。其安全性源于一个假设：在高维格中寻找最短向量在计算上是不可行的。此前，已知的最优量子算法只能在多项式时间内达到**指数级**逼近因子。陈一镭的研究展示了一种能够在量子多项式时间内达到**拟多项式**（quasi-polynomial）逼近因子（$2^{\tilde{O}(\log^c n)}$）的量子算法。

**技术要点：**
*   **目标问题：** 该算法适用于整数格和模格（后者因效率优势被广泛应用于实际密码学方案）。
*   **方法论：** 该方法在量子框架下利用复高斯函数和“滑动窗”技术，并通过离散高斯分布和对偶格的特性来提取短向量的信息。
*   **“银河级”特性：** 术语“银河级”（Galactic）意指该算法虽然是理论上的巨大飞跃，但目前并不具备实用性。其涉及的常数因子和开销巨大，无法在任何可预见的硬件上运行以破解当前的密码密钥。

**意义：**
该论文代表了量子密码分析领域的重大转折。虽然它并未立即“破解”后量子加密，但从理论上降低了基于格的加密方案的安全底线。这表明格问题的硬度与量子计算机能力之间的差距比此前预想的更窄，可能需要重新评估基于格的协议的长期安全参数。

---

## 5. 红发人群与一种使其对麻醉具有抗性的基因突变相关 (2024)

**原文标题**: Red heads are linked to a mutation that makes them resistant to anesthesia (2024)

**原文链接**: [https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia)

研究表明，天生红发的人由于特定的基因突变，通常需要更多的麻醉剂，并且对疼痛的敏感度也与常人不同。这种联系主要归因于**黑素皮质素1受体 (MC1R) 基因**。虽然这种突变会导致身体产生红色素（褐黑素），但它也会影响大脑中其他影响疼痛感知的黑素皮质素受体。

文章的主要发现包括：

*   **全身麻醉：** 2004年的一项里程碑式研究发现，红发者在手术期间可能需要多出约 **20% 的全身麻醉剂**才能维持镇静状态。
*   **局部麻醉：** 红发者通常对利多卡因等局部麻醉药物具有更强的抵抗力。这些药物可能需要更长时间才能生效，或者整体效果较差，尤其是在牙科治疗中。
*   **疼痛敏感度：** 研究表明，红发者对热痛（冷和热）的耐受力可能较低，但在对电刺激等其他类型疼痛的敏感度方面则没有显著差异。
*   **数据不一致性：** 虽然轶事证据和早期研究支持上述观点，但近期的一些研究（2012年、2020年）发现了不一致的结果，这表明疼痛敏感度和发色有时可能源于互不相关的基因变化。

麻醉研究专家丹尼尔·塞斯勒 (Daniel Sessler) 博士建议红发者主动告知医生和牙医自己的发色。他建议预留更多时间让局部麻醉剂“起效”，并强调麻醉师是实时个性化调整剂量的专家，能够确保患者的舒适度。总之，患者不应因担心疼痛管理不足而畏惧必要的医疗或牙科护理。

---

## 6. CrowdGPT – 协同训练的人工智能

**原文标题**: CrowdGPT – A Collaboratively Trained AI

**原文链接**: [https://www.crowdgpt.net/](https://www.crowdgpt.net/)

**CrowdGPT** 是一个协作式 AI 训练计划，配备了旨在兼顾易用性与系统安全的精简自动化安装程序。安装过程分为三个主要阶段：

1.  **硬件优化：** 安装程序会自动检测用户的显卡，以确保调用正确的硬件特定依赖项和 PyTorch 版本。
2.  **隔离式安装：** 为保护用户系统，该工具会在隔离的虚拟环境中安装 Python、Git 及必要的库。这可以防止项目干扰现有的系统软件。
3.  **自动化训练：** 软件启动后将自动从 HuggingFace 下载模型权重和数据集分块。这让用户能够立即开始为协作训练过程贡献力量，并可随时灵活停止。

总而言之，CrowdGPT 降低了技术门槛，让用户能够通过安全且自动化的工作流，为 AI 发展贡献自己的算力。

---

## 7. 谜题降临 —— 包含25道逻辑谜题的圣诞倒数日历

**原文标题**: Advent of Puzzles – An advent calendar with 25 logic puzzles

**原文链接**: [https://adventofpuzzles.io/](https://adventofpuzzles.io/)

**《解谜降临节》**（Advent of Puzzles）是一款互动式数字降临节日历，在圣诞节前的25天里每天提供一个逻辑谜题。活动从12月1日开始一直持续到12月25日，每天都会解锁一个新谜题。

活动第一天以“连点”挑战开启，后续谜题将按计划依次开放。这款季节性合集为希望在整个节日期间享受互动娱乐的用户提供了每日脑力挑战活动。

---

## 8. Usb2shell：通过 USB 插入获取 Linux Root 权限

**原文标题**: Usb2shell: Root on Linux from a USB Plug-In

**原文链接**: [https://usb2shell.com/](https://usb2shell.com/)

《Usb2shell：通过插入 USB 设备获取 Linux 根权限》一文详细介绍了 Linux 内核中的一个关键物理安全漏洞（CVE-2026-98232）。该漏洞由 Drivesec 研究团队发现，攻击者只需将特制的 USB 设备插入目标系统，即可获得 root 权限。

### **核心漏洞**
该缺陷存在于 `scsi_cdl_enable()` 函数中，该函数于 Linux 6.5 版本引入，用于支持命令持续时间限制（CDL）。当内核扫描声明支持 CDL 的新 SCSI 设备时，未能正确验证设备响应中的长度字段。这会导致内核栈内存泄漏和一字节栈溢出。

### **影响与范围**
*   **目标系统：** 任何运行 Linux 内核 6.5 或更高版本（至修复前）且启用 USB 大容量存储支持的系统。受影响的版本包括 6.6.y、6.12.y、6.18.y 和 7.2.y 分支。
*   **执行：** 攻击在设备扫描期间自动触发，无需用户交互或挂载操作。
*   **严重程度：** 在标准 Linux 发行版上，它可以绕过 KASLR 并实现 root 命令执行。在 Android 上，由于特定的编译器边界检查，目前其影响仅限于内存泄漏。

### **缓解与修复**
该漏洞已于 2026 年 9 月修复（上游提交为 `3d676e458fe0`）。建议用户：
1.  **更新：** 迁移至已修复的内核版本（例如 6.6.158+、6.12.112+ 或 7.3+）。
2.  **禁用模块：** 如果不需要大容量存储，请防止 `usb-storage` 或 `uas` 驱动程序自动加载。
3.  **白名单：** 使用 USBGuard 等工具或设置 `authorized_default=0` 来阻止未经授权的设备。

研究人员在 Debian 系统上使用 Cynthion USB 设备演示了该漏洞利用，证明了该缺陷可以在移除设备时稳定地将权限提升至 root。

---

## 9. Satmux: 3.6x faster inflight Wi-Fi via BBR TCP multiplexing

**原文标题**: Satmux: 3.6x faster inflight Wi-Fi via BBR TCP multiplexing

**原文链接**: [https://github.com/Th0rgal/satmux](https://github.com/Th0rgal/satmux)

生成摘要时出错

---

## 10. We Must Pace the Frontier, Part 2

**原文标题**: We Must Pace the Frontier, Part 2

**原文链接**: [https://darioamodei.com/post/we-must-pace-the-frontier-part-2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)

生成摘要时出错

---

## 11. Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second

**原文标题**: Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second

**原文链接**: [https://bel.belfortlabs.com/](https://bel.belfortlabs.com/)

生成摘要时出错

---

## 12. Post-quantum cryptography is still safe

**原文标题**: Post-quantum cryptography is still safe

**原文链接**: [https://blog.cloudflare.com/pq-is-still-safe/](https://blog.cloudflare.com/pq-is-still-safe/)

Cloudflare recently addressed research published by Anthropic concerning lattice-based cryptography, the foundation for post-quantum standards like **ML-KEM** and **ML-DSA**. While the research introduces new theoretical quantum strategies to solve the underlying mathematical problems (Module-LWE and Module-SIS), Cloudflare emphasizes that current encrypted data and internet connections remain secure.

The article identifies two primary reasons why these new algorithms do not pose a practical threat:

1.  **Hardware Limitations:** The proposed attacks require billions of logical qubits. Current quantum computers possess only thousands. Because of this gap, classical systems like RSA would likely be compromised long before lattice-based systems.
2.  **Computational Runtime:** These are described as "galactic algorithms," meaning their theoretical efficiency only materializes at scales far beyond reality. For currently deployed security parameters, these new methods are actually orders of magnitude slower than existing classical (non-quantum) attacks.

Cloudflare views this AI-assisted research as a positive development. By acting as an aggregator of human knowledge, AI can connect disparate mathematical fields to uncover vulnerabilities faster than malicious actors can. This allows the industry to reinforce cryptographic standards, which are intentionally designed with high security margins to withstand such advancements.

Beyond cryptanalysis, Anthropic’s papers contribute to the future of the field by providing stronger foundations for advanced primitives, such as **fully homomorphic encryption** and **indistinguishability obfuscation**.

Cloudflare remains committed to its post-quantum migration, noting that **73% of its human traffic** is already post-quantum encrypted. The company concludes that the core mathematical techniques behind lattice-based cryptography remain robust and that the new research serves to strengthen, rather than undermine, confidence in the system.

---

## 13. People must remain in control of the future

**原文标题**: People must remain in control of the future

**原文链接**: [https://openai.com/index/people-must-remain-in-control-of-the-future/](https://openai.com/index/people-must-remain-in-control-of-the-future/)

生成摘要时出错

---

## 14. Writing a paper is no longer a signal

**原文标题**: Writing a paper is no longer a signal

**原文链接**: [https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/](https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/)

生成摘要时出错

---

## 15. Netflix利用GlowNet将低保真媒体提升为制作级HDR

**原文标题**: Netflix turns low-fidelity media into production-grade HDR with GlowNet

**原文链接**: [https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)

Netflix’s technical blog introduces **GlowNet**, a deep-learning model designed to transform low-fidelity, Standard Dynamic Range (SDR) content into production-grade High Dynamic Range (HDR). While HDR offers superior brightness and color, much of the world’s legacy media and user-generated content remains in SDR. Manual color grading for these assets is expensive and time-consuming, while standard mathematical upscaling often produces unnatural results.

GlowNet utilizes a "Global-to-Local" neural network architecture to solve this. The **global component** analyzes the overall scene context and lighting distribution, while the **local component** focuses on preserving intricate textures and fine details. This dual approach allows the model to perform "inverse tone mapping," expanding the dynamic range and color gamut while maintaining the original creative intent of the footage.

Key features and technical highlights include:
*   **Data-Driven Training:** The model was trained using Netflix’s vast library of professional HDR-SDR pairs, allowing it to learn the nuances of high-end color grading.
*   **Temporal Stability:** To prevent the "flickering" artifacts common in AI-processed video, the architecture ensures consistency across consecutive frames.
*   **Quality Preservation:** It avoids common pitfalls of automated upscaling, such as hue shifts, contouring, or over-saturation in highlights.

By implementing GlowNet, Netflix can efficiently upscale diverse media sources—including licensed titles and older catalog content—to match the visual standards of modern HDR displays. This technology ensures a more immersive and consistent viewing experience for members across Netflix's evolving content library.

---

## 16. Why is the keyboard and telephone numbers in a different order? (2020)

**原文标题**: Why is the keyboard and telephone numbers in a different order? (2020)

**原文链接**: [https://retrocomputing.stackexchange.com/questions/15611](https://retrocomputing.stackexchange.com/questions/15611)

生成摘要时出错

---

## 17. DoorDash reduced LLM search costs by 98% without losing accuracy

**原文标题**: DoorDash reduced LLM search costs by 98% without losing accuracy

**原文链接**: [https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/)

DoorDash 成功地将其大语言模型驱动的搜索助手的运营成本降低了 **98%**，同时保持了准确性并显著降低了延迟。主要的挑战在于，使用昂贵的前沿模型（如 GPT-4）在 DoorDash 海量的商户和商品目录中处理复杂查询时，存在成本高昂且响应缓慢的问题。

为了实现这一成果，DoorDash 将“单一模型适用所有场景”的方法转向了**多层级、专门化的架构**，并采用了以下策略：

1.  **模型蒸馏（教师-学生框架）：** DoorDash 利用高性能的“教师”模型（GPT-4）生成高质量的合成数据和标签。这些数据随后被用于微调更小、更高效的“学生”模型，以处理特定任务，如查询重写和意图分类。
2.  **LLM 作为裁判（LLM-as-a-Judge）：** 他们实现了一个自动化的自我修正闭环，由较大的模型评估较小模型的输出。这使得团队能够快速迭代并保持高质量，而无需大量的人工手动标注。
3.  **高级查询重写：** 通过将复杂、模糊的用户查询拆分为结构化的搜索词，系统能够从其向量数据库中检索到更相关的信息。这减少了发送给大模型的“噪声”和不必要的 Token 消耗。
4.  **优化的 RAG 流水线：** 通过完善其检索增强生成（RAG）流程，DoorDash 确保提示词（Prompt）中仅包含最相关的上下文，从而进一步降低了 Token 消耗。

**结果：**
通过将大部分工作负载从昂贵的通用模型转移到专门的小型模型，DoorDash 将成本大幅削减了 98%。此外，较小的模型提供了更快的推理速度，在不牺牲搜索结果精准度的前提下，带来了更灵敏的用户体验。

---

## 18. Krenov's Hand Planes

**原文标题**: Krenov's Hand Planes

**原文链接**: [https://www.thekrenovfoundation.org/krenov100/hand-planes](https://www.thekrenovfoundation.org/krenov100/hand-planes)

生成摘要时出错

---

## 19. Show HN: Device, a free open-source DAW for Mac, Windows and Linux

**原文标题**: Show HN: Device, a free open-source DAW for Mac, Windows and Linux

**原文链接**: [https://devicedaw.github.io/](https://devicedaw.github.io/)

生成摘要时出错

---

## 20. Show HN: Understanding FAT16 – an interactive filesystem explainer

**原文标题**: Show HN: Understanding FAT16 – an interactive filesystem explainer

**原文链接**: [https://fat16.asciitweezers.com/](https://fat16.asciitweezers.com/)

生成摘要时出错

---

## 21. 'Tremendous' sight of bird 106 miles from home

**原文标题**: 'Tremendous' sight of bird 106 miles from home

**原文链接**: [https://www.bbc.co.uk/news/articles/c54gnz3r8ml2o](https://www.bbc.co.uk/news/articles/c54gnz3r8ml2o)

生成摘要时出错

---

## 22. Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs

**原文标题**: Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs

**原文链接**: [https://github.com/QuixiAI/nvdriver](https://github.com/QuixiAI/nvdriver)

生成摘要时出错

---

## 23. A Visual Guide to Agent Harnesses

**原文标题**: A Visual Guide to Agent Harnesses

**原文链接**: [https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses)

生成摘要时出错

---

## 24. Cause of FAA systems failure that grounded flights nationwide identified

**原文标题**: Cause of FAA systems failure that grounded flights nationwide identified

**原文链接**: [https://www.local3news.com/regional-national/cause-of-faa-systems-failure-that-grounded-flights-nationwide-identified-contractor-says/article_194bc6e5-67cd-57e0-9cf9-ee66f381e067.html](https://www.local3news.com/regional-national/cause-of-faa-systems-failure-that-grounded-flights-nationwide-identified-contractor-says/article_194bc6e5-67cd-57e0-9cf9-ee66f381e067.html)

生成摘要时出错

---

## 25. US public sector cyberdefenders can find vulnerabilities with Mythos in GovCloud

**原文标题**: US public sector cyberdefenders can find vulnerabilities with Mythos in GovCloud

**原文链接**: [https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)

生成摘要时出错

---

## 26. iOS on iPod Nano

**原文标题**: iOS on iPod Nano

**原文链接**: [https://github.com/nfzerox/iOSOniPodNano](https://github.com/nfzerox/iOSOniPodNano)

生成摘要时出错

---

## 27. ItaliaCiv

**原文标题**: ItaliaCiv

**原文链接**: [https://italiaciv.it/](https://italiaciv.it/)

生成摘要时出错

---

## 28. Fractal Cluster

**原文标题**: Fractal Cluster

**原文链接**: [https://hasen.dev/fractal-cluster/](https://hasen.dev/fractal-cluster/)

生成摘要时出错

---

## 29. Uncovering Hidden TCP Throttling in the Linux Kernel

**原文标题**: Uncovering Hidden TCP Throttling in the Linux Kernel

**原文链接**: [https://www.cdn77.com/blog/debugging-nginx-linux-contribution](https://www.cdn77.com/blog/debugging-nginx-linux-contribution)

生成摘要时出错

---

## 30. Notes on the Martinez-Rueda Polygon Clipping Algorithm: Segments to Paths

**原文标题**: Notes on the Martinez-Rueda Polygon Clipping Algorithm: Segments to Paths

**原文链接**: [https://liorsinai.github.io/mathematics/2026/11/28/graph-computation.html](https://liorsinai.github.io/mathematics/2026/11/28/graph-computation.html)

生成摘要时出错

---

## 31. FujiKit – Open-source Fujifilm X-series protocol spec, Swift SDK, and CLI

**原文标题**: FujiKit – Open-source Fujifilm X-series protocol spec, Swift SDK, and CLI

**原文链接**: [https://github.com/maam00/fujikit](https://github.com/maam00/fujikit)

生成摘要时出错

---

## 32. Advent of Code 2026

**原文标题**: Advent of Code 2026

**原文链接**: [https://adventofcode.com/](https://adventofcode.com/)

生成摘要时出错

---

## 33. A 5090 has more transistors than existed on the planet in 1972

**原文标题**: A 5090 has more transistors than existed on the planet in 1972

**原文链接**: [https://piyh.github.io/transistor-history-vs-flagship-devices/](https://piyh.github.io/transistor-history-vs-flagship-devices/)

生成摘要时出错

---

## 34. How to Crochet Hyperbolic Space

**原文标题**: How to Crochet Hyperbolic Space

**原文链接**: [https://crochetcoralreef.org/artscience/hyperbolicspace/](https://crochetcoralreef.org/artscience/hyperbolicspace/)

生成摘要时出错

---

## 35. Rail Cube in Prolog

**原文标题**: Rail Cube in Prolog

**原文链接**: [https://chen.cat/prolog/railcube/](https://chen.cat/prolog/railcube/)

生成摘要时出错

---

## 36. Behringer shuts down its German development center after 37 Years

**原文标题**: Behringer shuts down its German development center after 37 Years

**原文链接**: [https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html](https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html)

生成摘要时出错

---

## 37. Cryptanalytic result from Anthropic: paper title leaked

**原文标题**: Cryptanalytic result from Anthropic: paper title leaked

**原文链接**: [https://twitter.com/justalexoki/status/2127397764250456277](https://twitter.com/justalexoki/status/2127397764250456277)

生成摘要时出错

---

## 38. AlexNot is a pure-symbolic ARC-AGI-1/2 solver

**原文标题**: AlexNot is a pure-symbolic ARC-AGI-1/2 solver

**原文链接**: [https://ncase.me/alexnot-paper/AlexNot2026.pdf](https://ncase.me/alexnot-paper/AlexNot2026.pdf)

生成摘要时出错

---

## 39. Philip Emanuel Weidmann, developer of Heretic, found dead

**原文标题**: Philip Emanuel Weidmann, developer of Heretic, found dead

**原文链接**: [https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/)

生成摘要时出错

---

## 40. From one Claude Code session to a team of agents

**原文标题**: From one Claude Code session to a team of agents

**原文链接**: [https://rjcorwin.github.io/blog/from-one-claude-code-session-to-a-team-of-agents.html](https://rjcorwin.github.io/blog/from-one-claude-code-session-to-a-team-of-agents.html)

生成摘要时出错

---

## 41. I built an LLM where Gemini 4 wrote the initial weights as code

**原文标题**: I built an LLM where Gemini 4 wrote the initial weights as code

**原文链接**: [https://weights-as-code.pages.dev/](https://weights-as-code.pages.dev/)

生成摘要时出错

---

## 42. How tech lost its dream job status

**原文标题**: How tech lost its dream job status

**原文链接**: [https://exaltitude.substack.com/p/why-fun-tech-jobs-went-extinct](https://exaltitude.substack.com/p/why-fun-tech-jobs-went-extinct)

生成摘要时出错

---

## 43. How we got RCE in ARTEX

**原文标题**: How we got RCE in ARTEX

**原文链接**: [https://baldur.dk/blog/artex-go-hack-yourself/](https://baldur.dk/blog/artex-go-hack-yourself/)

生成摘要时出错

---

## 44. No WiFi on British Airways today: SSL certificate expired

**原文标题**: No WiFi on British Airways today: SSL certificate expired

**原文链接**: [https://twitter.com/andrewjscott/status/2127358922671497266](https://twitter.com/andrewjscott/status/2127358922671497266)

生成摘要时出错

---

## 45. How Engineers Designed a Mission to One of Jupiter's Icy Moons

**原文标题**: How Engineers Designed a Mission to One of Jupiter's Icy Moons

**原文链接**: [https://spectrum.ieee.org/jupiter-europa-clipper-mission-jpl](https://spectrum.ieee.org/jupiter-europa-clipper-mission-jpl)

生成摘要时出错

---

## 46. Antigravity updates its Terms of Service

**原文标题**: Antigravity updates its Terms of Service

**原文链接**: [https://twitter.com/_mohansolo/status/2127598572006744189](https://twitter.com/_mohansolo/status/2127598572006744189)

生成摘要时出错

---

## 47. If It Floats

**原文标题**: If It Floats

**原文链接**: [https://blog.coredump.cx/p/if-it-floats](https://blog.coredump.cx/p/if-it-floats)

生成摘要时出错

---

## 48. Opus 5.5 is the most condescending model

**原文标题**: Opus 5.5 is the most condescending model

**原文链接**: [https://micjm.com/blog/opus-5.5-most-condescending/](https://micjm.com/blog/opus-5.5-most-condescending/)

生成摘要时出错

---

## 49. Flipper One to ship with half the advertised RAM

**原文标题**: Flipper One to ship with half the advertised RAM

**原文链接**: [https://www.reddit.com/r/flipperone/comments/1y9i0h1/flipper_one_8gb_shown_everywhere_4gb_delivered_im/](https://www.reddit.com/r/flipperone/comments/1y9i0h1/flipper_one_8gb_shown_everywhere_4gb_delivered_im/)

生成摘要时出错

---

## 50. Open-source, GPU-first EM simulation and automated meshing for KiCad

**原文标题**: Open-source, GPU-first EM simulation and automated meshing for KiCad

**原文链接**: [https://github.com/0xSufi/fieldforge](https://github.com/0xSufi/fieldforge)

生成摘要时出错

---

## 51. PyTorch in One Hour: From Tensors to Training Neural Networks on Multiple GPUs

**原文标题**: PyTorch in One Hour: From Tensors to Training Neural Networks on Multiple GPUs

**原文链接**: [https://sebastianraschka.com/teaching/pytorch-1h/](https://sebastianraschka.com/teaching/pytorch-1h/)

生成摘要时出错

---

## 52. Philip Emanuel Weidmann, author of Heretic, was found dead

**原文标题**: Philip Emanuel Weidmann, author of Heretic, was found dead

**原文链接**: [https://twitter.com/intcyberdigest/status/2127476165279387681](https://twitter.com/intcyberdigest/status/2127476165279387681)

生成摘要时出错

---

## 53. Roc version 0.1.0, eight years in the making

**原文标题**: Roc version 0.1.0, eight years in the making

**原文链接**: [https://rtfeldman.com/roc-0.1.0](https://rtfeldman.com/roc-0.1.0)

生成摘要时出错

---

## 54. The state of Rust allocators in 2026: stabilised

**原文标题**: The state of Rust allocators in 2026: stabilised

**原文链接**: [https://cetra3.github.io/blog/state-of-allocators-2026-finally-stabilised/](https://cetra3.github.io/blog/state-of-allocators-2026-finally-stabilised/)

生成摘要时出错

---

## 55. Zen of Palm (2003) [pdf]

**原文标题**: Zen of Palm (2003) [pdf]

**原文链接**: [https://aresluna.org/ui-style-guides/Palm%20OS/Zen%20of%20Palm%20(2003).pdf](https://aresluna.org/ui-style-guides/Palm%20OS/Zen%20of%20Palm%20(2003).pdf)

生成摘要时出错

---

## 56. TrenTorch: Learn machine learning by building it

**原文标题**: TrenTorch: Learn machine learning by building it

**原文链接**: [https://trentorch.com/](https://trentorch.com/)

生成摘要时出错

---

## 57. The TV Mahjong Game: Straight and to the Point

**原文标题**: The TV Mahjong Game: Straight and to the Point

**原文链接**: [https://nicole.express/2026/girlfriend-mode-activated.html](https://nicole.express/2026/girlfriend-mode-activated.html)

生成摘要时出错

---

## 58. Georgia Waffle House cuts cooling energy use 40% with new salt-based A/C system

**原文标题**: Georgia Waffle House cuts cooling energy use 40% with new salt-based A/C system

**原文链接**: [https://techxplore.com/news/2026-11-georgia-waffle-house-cooling-energy.html](https://techxplore.com/news/2026-11-georgia-waffle-house-cooling-energy.html)

生成摘要时出错

---

## 59. Show HN: Web app to practice piano from a MIDI file

**原文标题**: Show HN: Web app to practice piano from a MIDI file

**原文链接**: [https://piano.alexitc.com](https://piano.alexitc.com)

生成摘要时出错

---

## 60. Show HN: Comentr – community+forum based discussions and deeply nested comments

**原文标题**: Show HN: Comentr – community+forum based discussions and deeply nested comments

**原文链接**: [https://www.comentr.com/](https://www.comentr.com/)

生成摘要时出错

---

## 61. Claude silently prevents security camera code from describing ethnicity, age

**原文标题**: Claude silently prevents security camera code from describing ethnicity, age

**原文链接**: [https://twitter.com/anorthwall/status/2127113022972088758](https://twitter.com/anorthwall/status/2127113022972088758)

生成摘要时出错

---

## 62. A Better UTF-8 Automaton

**原文标题**: A Better UTF-8 Automaton

**原文链接**: [https://orlp.net/blog/utf8-dfa/](https://orlp.net/blog/utf8-dfa/)

生成摘要时出错

---

## 63. Atmosphere Groups: An open spec for groups on ATProto

**原文标题**: Atmosphere Groups: An open spec for groups on ATProto

**原文链接**: [https://www.atmospheregroups.org/](https://www.atmospheregroups.org/)

生成摘要时出错

---

## 64. L3Harris Updated Statement Related to the Nov. 13 Ground Stop

**原文标题**: L3Harris Updated Statement Related to the Nov. 13 Ground Stop

**原文链接**: [https://www.l3harris.com/newsroom/press-release/2026/11/l3harris-updated-statement-related-nov-13-ground-stop](https://www.l3harris.com/newsroom/press-release/2026/11/l3harris-updated-statement-related-nov-13-ground-stop)

生成摘要时出错

---

## 65. Polykatamari – Roll up the world, one vertex at a time

**原文标题**: Polykatamari – Roll up the world, one vertex at a time

**原文链接**: [https://polykatamari.bisks.net/](https://polykatamari.bisks.net/)

生成摘要时出错

---

## 66. Cloth Simulation with XBPD

**原文标题**: Cloth Simulation with XBPD

**原文链接**: [https://ricar.do/2026/11/26/cloth-sim.html](https://ricar.do/2026/11/26/cloth-sim.html)

生成摘要时出错

---

## 67. Every Dog in New York City

**原文标题**: Every Dog in New York City

**原文链接**: [https://everydog.nyc/](https://everydog.nyc/)

生成摘要时出错

---

## 68. Emulator for Symbolics XL-1200 Lisp machine

**原文标题**: Emulator for Symbolics XL-1200 Lisp machine

**原文链接**: [https://unya.github.io/xl1200-emu/](https://unya.github.io/xl1200-emu/)

生成摘要时出错

---

## 69. Sudoku's Hidden Rule

**原文标题**: Sudoku's Hidden Rule

**原文链接**: [https://cyrusjavan.com/posts/solving-with-uniqueness/](https://cyrusjavan.com/posts/solving-with-uniqueness/)

生成摘要时出错

---

## 70. AI is now smarter than me

**原文标题**: AI is now smarter than me

**原文链接**: [https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html)

生成摘要时出错

---

## 71. Letter to a Junior Technical Writer

**原文标题**: Letter to a Junior Technical Writer

**原文链接**: [https://passo.uno/letter-to-a-junior-tech-writer/](https://passo.uno/letter-to-a-junior-tech-writer/)

生成摘要时出错

---

## 72. Compare AI models side by side in a spreadsheet format

**原文标题**: Compare AI models side by side in a spreadsheet format

**原文链接**: [https://gentable.ai/](https://gentable.ai/)

生成摘要时出错

---

## 73. Show HN: ZAR – A new archive format with history, deduplication, encryption

**原文标题**: Show HN: ZAR – A new archive format with history, deduplication, encryption

**原文链接**: [https://github.com/brmmm3/zar-rs](https://github.com/brmmm3/zar-rs)

生成摘要时出错

---

## 74. Google CEO promises changes after user's automated account ban goes viral

**原文标题**: Google CEO promises changes after user's automated account ban goes viral

**原文链接**: [https://www.businessinsider.com/google-account-bans-locking-users-out-changes-sundar-pichai-2026-11](https://www.businessinsider.com/google-account-bans-locking-users-out-changes-sundar-pichai-2026-11)

生成摘要时出错

---

## 75. Why I can't sell you a €1 email inbox

**原文标题**: Why I can't sell you a €1 email inbox

**原文链接**: [https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/)

生成摘要时出错

---

## 76. Cryptography Incident Review Group Review Group

**原文标题**: Cryptography Incident Review Group Review Group

**原文链接**: [https://cirgrg.org/](https://cirgrg.org/)

生成摘要时出错

---

## 77. Underrated reasons to be thankful VI

**原文标题**: Underrated reasons to be thankful VI

**原文链接**: [https://dynomight.net/thanks-6/](https://dynomight.net/thanks-6/)

生成摘要时出错

---

## 78. Universal 3D nanoscale assembly with DNA polycubes

**原文标题**: Universal 3D nanoscale assembly with DNA polycubes

**原文链接**: [https://www.science.org/doi/10.1126/scirobotics.aeh7974](https://www.science.org/doi/10.1126/scirobotics.aeh7974)

生成摘要时出错

---

## 79. Self-hosted software development factory

**原文标题**: Self-hosted software development factory

**原文链接**: [https://kudmitry.com/articles/self-hosted-software-development-factory/](https://kudmitry.com/articles/self-hosted-software-development-factory/)

生成摘要时出错

---

## 80. Steam Next Fest: February 2027 – Cancelled

**原文标题**: Steam Next Fest: February 2027 – Cancelled

**原文链接**: [https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/feb_2027](https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/feb_2027)

生成摘要时出错

---

## 81. People report Claude sabotages any ML-related projects/tasks

**原文标题**: People report Claude sabotages any ML-related projects/tasks

**原文链接**: [https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/)

生成摘要时出错

---

## 82. After 25 Years GIMP Adds a Shape Tool

**原文标题**: After 25 Years GIMP Adds a Shape Tool

**原文链接**: [https://www.gimp.org/news/2026/11/29/dev-update-shape-tool/](https://www.gimp.org/news/2026/11/29/dev-update-shape-tool/)

生成摘要时出错

---

## 83. Historic Great Lakes Bulker Departs for Boneyard

**原文标题**: Historic Great Lakes Bulker Departs for Boneyard

**原文链接**: [https://maritime-executive.com/article/historic-great-lakes-bulker-set-to-depart-for-boneyard](https://maritime-executive.com/article/historic-great-lakes-bulker-set-to-depart-for-boneyard)

生成摘要时出错

---

## 84. Claude and I found a dwarf planet candidate

**原文标题**: Claude and I found a dwarf planet candidate

**原文链接**: [https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate)

生成摘要时出错

---

## 85. If you want failover to work well, use it often

**原文标题**: If you want failover to work well, use it often

**原文链接**: [https://bencane.com/posts/2026-11-25-failover-often/](https://bencane.com/posts/2026-11-25-failover-often/)

生成摘要时出错

---

## 86. Anthropic Papers on Lattice Attacks

**原文标题**: Anthropic Papers on Lattice Attacks

**原文链接**: [https://github.com/anthropics/formal-math/tree/main/lattices](https://github.com/anthropics/formal-math/tree/main/lattices)

生成摘要时出错

---

## 87. Get a Cable Modem Go to Jail (1999)

**原文标题**: Get a Cable Modem Go to Jail (1999)

**原文链接**: [http://telecom.csail.mit.edu/judy-sammel.html](http://telecom.csail.mit.edu/judy-sammel.html)

生成摘要时出错

---

## 88. So, I rewrote my game in C3

**原文标题**: So, I rewrote my game in C3

**原文链接**: [https://www.madrigalgames.com/blog/so-i-rewrote-my-game-in-c3/](https://www.madrigalgames.com/blog/so-i-rewrote-my-game-in-c3/)

生成摘要时出错

---

## 89. Lessons from Charlie Munger's Harvard School Commencement Speech

**原文标题**: Lessons from Charlie Munger's Harvard School Commencement Speech

**原文链接**: [https://www.umr.io/blog/charlie-munger-harvard-speech](https://www.umr.io/blog/charlie-munger-harvard-speech)

生成摘要时出错

---

## 90. Mass Destruction of Weapons

**原文标题**: Mass Destruction of Weapons

**原文链接**: [https://computer.rip/2026-11-22-mass-destruction-of-weapons.html](https://computer.rip/2026-11-22-mass-destruction-of-weapons.html)

生成摘要时出错

---

## 91. Post-quantum encryption adoption

**原文标题**: Post-quantum encryption adoption

**原文链接**: [https://radar.cloudflare.com/post-quantum](https://radar.cloudflare.com/post-quantum)

生成摘要时出错

---

## 92. Software's Industrial Revolution

**原文标题**: Software's Industrial Revolution

**原文链接**: [https://arcentry.com/blog/softwares-industrial-revolution/](https://arcentry.com/blog/softwares-industrial-revolution/)

生成摘要时出错

---

## 93. Self-improving software is inevitable

**原文标题**: Self-improving software is inevitable

**原文链接**: [https://boristane.com/blog/self-improving-software-is-inevitable/](https://boristane.com/blog/self-improving-software-is-inevitable/)

生成摘要时出错

---

## 94. Audible removes download option for purchased audiobooks

**原文标题**: Audible removes download option for purchased audiobooks

**原文链接**: [https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks)

生成摘要时出错

---

## 95. Microplastics in household dust

**原文标题**: Microplastics in household dust

**原文链接**: [https://idw-online.de/en/news881452](https://idw-online.de/en/news881452)

生成摘要时出错

---

## 96. Show HN: Dictate, an iPhone dictation keyboard that cleans up text on-device

**原文标题**: Show HN: Dictate, an iPhone dictation keyboard that cleans up text on-device

**原文链接**: [https://github.com/satviksinha/dictate](https://github.com/satviksinha/dictate)

生成摘要时出错

---

## 97. Google Antigravity ACP using "custom-agent" consumes 4x quota per token

**原文标题**: Google Antigravity ACP using "custom-agent" consumes 4x quota per token

**原文链接**: [https://github.com/google-antigravity/antigravity-cli/issues/1890](https://github.com/google-antigravity/antigravity-cli/issues/1890)

生成摘要时出错

---

## 98. John v Blankenbaker, the maker of the Kenbak-1 computer, has died

**原文标题**: John v Blankenbaker, the maker of the Kenbak-1 computer, has died

**原文链接**: [https://www.kenbak.com/johnblankenbaker](https://www.kenbak.com/johnblankenbaker)

生成摘要时出错

---

## 99. Canadian Governenment says it has detected suspected AI-assisted cyberattack

**原文标题**: Canadian Governenment says it has detected suspected AI-assisted cyberattack

**原文链接**: [https://www.cbc.ca/news/canada/federal-government-suspected-ai-cyberattack-9.7442795](https://www.cbc.ca/news/canada/federal-government-suspected-ai-cyberattack-9.7442795)

生成摘要时出错

---

## 100. Marmot, an Alternative Go Compiler

**原文标题**: Marmot, an Alternative Go Compiler

**原文链接**: [https://marmot.gaurav.zip/](https://marmot.gaurav.zip/)

生成摘要时出错

---

