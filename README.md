# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-01.md)

*最后自动更新时间: 2026-12-01 07:57:23*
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

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 2 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 3 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 4 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 5 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 6 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 7 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 8 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 9 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 10 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 11 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 12 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 13 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 14 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 15 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 16 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 17 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 18 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 19 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 20 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 21 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 22 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 23 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 24 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 25 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 26 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 27 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 28 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 29 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 30 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 31 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 32 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 33 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 34 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 35 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 36 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 37 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 38 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 39 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 40 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 41 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 42 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 43 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 44 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 45 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 46 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 47 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 48 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 49 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 50 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 51 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 52 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 53 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 54 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 55 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 56 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 57 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 58 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 59 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 60 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 61 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 62 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 63 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 64 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 65 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 66 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 67 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 68 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 69 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 70 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 71 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 72 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 73 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 74 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 75 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 76 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 77 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 78 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 79 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 80 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 81 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 82 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 83 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 84 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 85 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 86 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 87 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 88 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 89 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 90 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 91 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 92 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 93 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 94 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 95 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 96 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 97 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 98 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 99 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 100 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 101 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 102 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 103 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 104 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 105 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 106 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 107 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 108 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 109 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 110 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 111 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 112 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 113 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 114 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 115 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 116 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 117 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 118 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 119 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 120 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 121 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 122 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 123 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 124 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 125 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 126 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 127 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 128 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 129 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 130 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 131 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 132 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 133 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 134 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 135 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 136 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 137 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 138 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 139 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 140 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 141 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 142 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 143 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 144 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 145 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 146 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 147 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 148 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 149 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 150 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 151 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 152 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 153 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 154 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 155 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 156 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 157 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 158 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 159 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 160 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 161 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 162 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 163 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 164 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 165 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 166 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 167 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 168 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 169 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 170 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 171 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 172 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 173 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 174 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 175 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 176 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 177 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 178 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 179 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 180 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 181 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 182 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 183 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 184 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 185 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 186 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 187 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 188 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 189 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 190 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 191 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 192 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 193 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 194 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 195 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 196 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 197 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 198 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 199 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 200 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 201 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 202 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 203 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 204 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 205 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 206 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 207 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 208 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 209 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 210 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 211 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 212 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 213 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 214 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 215 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 216 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 217 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 218 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 219 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 220 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 221 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 222 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 223 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 224 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 225 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 226 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 227 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 228 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 229 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 230 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 231 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 232 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 233 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 234 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 235 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 236 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 237 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 238 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 239 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 240 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 241 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 242 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 243 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 244 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 245 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 246 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 247 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 248 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 249 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 250 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 251 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 252 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 253 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 254 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 255 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 256 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 257 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 258 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 259 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 260 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 261 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 262 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 263 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 264 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 265 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 266 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 267 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 268 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 269 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 270 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 271 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 272 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 273 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 274 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 275 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 276 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 277 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 278 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 279 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 280 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 281 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 282 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 283 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 284 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 285 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 286 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 287 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 288 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 289 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 290 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 291 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 292 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 293 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 294 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 295 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 296 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 297 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 298 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 299 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 300 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 301 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 302 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 303 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 304 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 305 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 306 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 307 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 308 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 309 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 310 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 311 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 312 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 313 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 314 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 315 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 316 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 317 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 318 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 319 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 320 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 321 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 322 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 323 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 324 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 325 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 326 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 327 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 328 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 329 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 330 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 331 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 332 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 333 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 334 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 335 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 336 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 337 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 338 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 339 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 340 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 341 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 342 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 343 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 344 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 345 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 346 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 347 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 348 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 349 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 350 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 351 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 352 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 353 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 354 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 355 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 356 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 357 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 358 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 359 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 360 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 361 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 362 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 363 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 364 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 365 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 366 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 367 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 368 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 369 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 370 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 371 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 372 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 373 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 374 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 375 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 376 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 377 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 378 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 379 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 380 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 381 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 382 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 383 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 384 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 385 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 386 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 387 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 388 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 389 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 390 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 391 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 392 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 393 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 394 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 395 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 396 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 397 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 398 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 399 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 400 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 401 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 402 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 403 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 404 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 405 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 406 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 407 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 408 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 409 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 410 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 411 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 412 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 413 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 414 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 415 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 416 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 417 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 418 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 419 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 420 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 421 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 422 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 423 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 424 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 425 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 426 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 427 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 428 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 429 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 430 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 431 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 432 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 433 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 434 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 435 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 436 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 437 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 438 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 439 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 440 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 441 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 442 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 443 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 444 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 445 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 446 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 447 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 448 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 449 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 450 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 451 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 452 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 453 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 454 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 455 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 456 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 457 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 458 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 459 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 460 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 461 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 462 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 463 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 464 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 465 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 466 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 467 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 468 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 469 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 470 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 471 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 472 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 473 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 474 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 475 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 476 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 477 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 478 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 479 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 480 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 481 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 482 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 483 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 484 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 485 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 486 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 487 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 488 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 489 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 490 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 491 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 492 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 493 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 494 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 495 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 496 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 497 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 498 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 499 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 500 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 501 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 502 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 503 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 504 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 505 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 506 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 507 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 508 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 509 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 510 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 511 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 512 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 513 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 514 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 515 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 516 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 517 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 518 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 519 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 520 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 521 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 522 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 523 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 524 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 525 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 526 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 527 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 528 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 529 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 530 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 531 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 532 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 533 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 534 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 535 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 536 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 537 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 538 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 539 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 540 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 541 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 542 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 543 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 544 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 545 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 546 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 547 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 548 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 549 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 550 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 551 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 552 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 553 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 554 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 555 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 556 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 557 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 558 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 559 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 560 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 561 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 562 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 563 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 564 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 565 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 566 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 567 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 568 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 569 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 570 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 571 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 572 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 573 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 574 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 575 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 576 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 577 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 578 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 579 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 580 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 581 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 582 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 583 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 584 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 585 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 586 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 587 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 588 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 589 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 590 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 591 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 592 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 593 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 594 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 595 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 596 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 597 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 598 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 599 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
| 600 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 601 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 602 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 603 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 604 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 605 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 606 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 607 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 608 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 609 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 610 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 611 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 612 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 613 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 614 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
