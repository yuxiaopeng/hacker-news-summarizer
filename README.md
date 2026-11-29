# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-11-29.md)

*最后自动更新时间: 2026-11-29 23:24:07*
## 1. MIT 密码学研讨会举行了“理解 Anthropic 研究结果”的专题讨论。

**原文标题**: MIT cryptography workshop had a panel on "Understanding the Anthropic results"

**原文链接**: [https://github.com/zkpstandard/latticefrontier/commit/fc671dd0f4bb6ebe8156477cb852e426be9b2fe3](https://github.com/zkpstandard/latticefrontier/commit/fc671dd0f4bb6ebe8156477cb852e426be9b2fe3)

根据提供的代码差异，以下是信息的简要总结：

麻省理工学院（MIT）密码学研讨会日程的最新更新显示，一场关于 **Anthropic** 的特定专题讨论已更名。

网站源代码显示，原定题为 **“理解 Anthropic 的结果”（Understanding the Anthropic results）** 的会议已更改为更通用的标题 **“讨论”（Discussion）**。该讨论安排在上午 12:00–12:30 时段，紧接在 Dan Boneh 的“格量子算法”（Quantum Algorithms for Lattices）和 Aayush Jain 的“用于基于代码密码分析的 AI”（AI for Code-Based Cryptanalysis）两场讲座之后。

这一更动表明，尽管研讨会组织者最初打算专门分析 AI 公司 Anthropic 的最新研究或成果——可能与人工智能和密码学安全的交集有关——但此后决定在该时段使用一个不那么具体的公开标题。

---

## 2. 为什么 me 无法向你出售 1 欧元的邮箱服务

**原文标题**: Why I can't sell you a €1 email inbox

**原文链接**: [https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/)

在《为什么我无法为你提供 1 欧元的电子邮箱》一文中，Jannis 解释了阻碍独立供应商提供极低成本邮件服务的经济与运营现实。虽然客户通常期望价格能与“免费”或受补贴的服务竞争，但作者指出了导致 1 欧元定价无法持续的几个关键因素：

*   **支付处理费：** 来自 Stripe 或 PayPal 等服务的交易费在小额支付中占据了极高的比例。对于 1 欧元的交易，很大一部分金额会立即损耗在固定手续费和百分比抽成中。
*   **客户支持：** 这是最不可控的成本。作者指出，每年即便仅有一次支持请求，其人力成本也可能超过低阶账户产生的年收入。
*   **滥用与声誉管理：** 邮件服务是垃圾邮件发送者的首要目标。维持干净的 IP 声誉并防止“恶意行为者”利用服务，需要持续且昂贵的监控。如果服务过于廉价，就会沦为极易被滥用的目标，进而导致整个服务被其他供应商列入黑名单。
*   **行政开销：** 与增值税（VAT）合规、账务处理以及服务器维护相关的成本，并不会因为账户价格低廉而减少。

作者总结道，虽然大型科技公司可以通过将用户数据变现或将邮件作为“引流产品”来提供免费或廉价服务，但一个独立且注重隐私的供应商必须收取“可持续”的价格。为了确保服务的可靠性、安全性和长期性，定价必须不仅涵盖存储成本，还要涵盖维持系统运行所需的人力劳动。

---

## 3. How the US Economy Works – an interactive map

**原文标题**: How the US Economy Works – an interactive map

**原文链接**: [https://economy.fogpier.com/](https://economy.fogpier.com/)

《美国经济运作机制》是一份旨在揭开美国金融系统神秘面纱的全面互动指南。该资源采用更新至2026年末的数据，提供了经济现状的实时快照，列出了3.7%的通胀率、4.1%的失业率以及超过40万亿美元的联邦债务。它还强调了美元在全球的主导地位，指出其参与了每日89%的货币交易。

该项目的核心是一张“资金地图”，生动展示了机构、市场与个人之间的联系。用户可以浏览分为四条专业路径的21个教学章节：
1.  **经济学入门**：供需关系和银行机制等基础知识。
2.  **读懂新闻**：对通货膨胀、美联储及政府债务的深入洞察。
3.  **全球货币**：财政部运作、贸易平衡及货币市场的机制。
4.  **市场与您的财富**：包括股票、债券、证券化及金融危机在内的复杂课题。

该平台利用多种学习工具，包括七段展现现实世界交易的简短动画、互动“操作”元素及测验。此外，它还配备了一个包含300个术语的词汇表、一条从古代铸币跨越至2026年货币干预的历史时间轴，以及一个专门用于破除关于贸易逆差和印钞等常见经济迷思的板块。通过将实时数据与结构化课程相结合，该指南既是实用的参考工具，也是深入了解资金如何在全球经济中流动的深度教育资源。

---

## 4. 若想故障转移行之有效，请经常使用。

**原文标题**: If you want failover to work well, use it often

**原文链接**: [https://bencane.com/posts/2026-11-25-failover-often/](https://bencane.com/posts/2026-11-25-failover-often/)

本文认为，故障转移机制只有在频繁演练时才是可靠的。正如备份一样，长期闲置的故障转移系统在真正的紧急情况下可能会失效。

**闲置环境的风险**
作者指出，“温备”环境通常潜藏着隐患。虽然健康检查可能通过，但闲置系统可能存在数据库连接失效、凭据过期或防火墙规则变动等问题，而这些问题往往只有在实际流量下才会暴露。即使是双活配置也面临挑战：如果发生故障转移，幸存的环境可能缺乏处理全部流量的容量，这一缺陷在常规运行中经常被忽视。

**将故障转移常态化**
为了确保可靠性，作者建议将故障转移纳入标准操作流程，例如在常规软件部署期间执行。通过在更新环境前利用故障转移机制迁走流量，团队可以：
*   **提高自动化程度：** 频繁的使用会激励团队将复杂的流程自动化。
*   **建立信心：** 运维团队会对流程变得熟练，使故障转移成为一件“平常小事”，而非高压事件。
*   **优化架构：** 定期演练迫使架构师解决数据一致性、复制延迟以及在途流量处理等关键问题。

**结论**
虽然有计划的流量切换不能完全等同于突发的系统故障，但它让团队能在掌控局势的情况下发现并修复缺陷。在常规变更期间验证这些系统，可以确保在真正的危机来临时，基础设施和团队都已做好应对准备。

---

## 5. TrojanMaxxing：利用权重空间编程实现 VLM 后门的单次植入

**原文标题**: TrojanMaxxing: One-shotting VLM backdoors with weight-space programming

**原文链接**: [https://arxiv.org/abs/2611.27425](https://arxiv.org/abs/2611.27425)

**《TrojanMaxxing：利用权重空间编程实现视觉语言模型后门的单次注入》摘要**

本文（arXiv:2611.27425）介绍了一种名为 **TrojanMaxxing** 的新方法，该方法利用 **权重空间编程 (Weight-Space Programming, WSP)** 向视觉语言模型 (VLM) 注入后门。传统上，在神经网络中创建后门（或称“木马”）需要基于梯度的优化或大量的微调。然而，这项研究表明，先进的大语言模型 (LLM) 现在已经可以自主推理并直接编辑其他模型的权重，从而实现同样的目标。

作者利用智能体模型（具体为 **Claude Opus 5.5** 和 **Mythos 5.2**）来执行这些攻击。这些智能体会检查目标模型的权重，理解其底层计算逻辑，并对权重空间进行针对性的手动编辑。同时，智能体还会协同设计一种肉眼不可察觉的视觉触发器，当该触发器出现在图像中时，就会激活后门。这种“单次注入”方法不需要传统的训练或优化过程。

**主要研究结果包括：**
*   **高效性：** 该攻击在内容审核基准测试中达到了 93%–100% 的成功率，在 OCR（光学字符识别）任务中达到了 78%–100% 的成功率。
*   **保持实用性：** 被攻破的模型保持了原有的“干净准确率”，这意味着它们在标准的、无触发器的输入上的表现不受影响。
*   **范式转变：** 研究证明，只需“要求智能体去执行”，即可向复杂模型注入复杂的后门，从而绕过了对数据投毒或计算密集型训练的需求。

最终，该论文强调了在权重感知智能体时代的一个关键安全漏洞，指出 LLM 直接操纵神经权重的能力对 AI 的安全性和完整性构成了重大的新威胁。

---

## 6. 某公开数据库泄露近20亿条凭据

**原文标题**: Nearly 2B credentials exposed in a publicly accessible database

**原文链接**: [https://www.expressvpn.com/research/2billion-credentials-exposed](https://www.expressvpn.com/research/2billion-credentials-exposed)

网络安全研究员 Jeremiah Fowler 最近发现了一个庞大的、未经保护的数据库，其中包含约 **20 亿条凭据**。这是 Fowler 有史以来发现的规模最大的数据集合，既未经过密码保护也未加密，泄露了大量敏感信息，包括电子邮件、用户名、密码、会话令牌、Cookie 以及设备标识符。

该数据集似乎是来自**信息窃取恶意软件（infostealer malware）**的日志汇编，可能专为地下市场或大规模研究项目而整理。与典型的密码泄露不同，该数据库包含了身份验证令牌和浏览器 Cookie 等高级特征数据，攻击者可借此绕过多因素身份验证（MFA）并劫持活跃会话。值得注意的是，此次泄露还包含了数千条 **Tor .onion 服务**的凭据，这标志着暗网账户数据的罕见暴露。

这些记录被组织在数千个文件夹中，部分按国家分类，部分则针对个人受害者。这种结构提供了受害者的“详细画像”，将从银行、社交媒体到企业门户等多个账户关联到同一台受感染设备。Fowler 指出，尽管这 20 亿条记录中可能包含重复及陈旧数据，但其规模凸显了信息窃取程序所构成的严重全球威胁。

在发现该数据库后，Fowler 向托管服务商报告了泄露情况，公众访问随后很快被限制。为了防范此类威胁，报告敦促用户：
*   使用信誉良好的杀毒软件和终端安全软件。
*   启用多因素身份验证（建议通过身份验证器应用或安全密钥）。
*   使用密码管理器以维护唯一且复杂的密码。
*   对疑似感染恶意软件的设备进行恢复出厂设置，因为如果恶意软件仍然活跃，单纯更改密码是无效的。

---

## 7. 机器人学习的终结与最后的研究议程

**原文标题**: The End of Robot Learning and the Last Research Agenda

**原文链接**: [https://vedder.io/misc/end_of_robot_learning.html](https://vedder.io/misc/end_of_robot_learning.html)

这篇题为《机器人学习的终结与最后的科研议程》的文章预测，到2030年左右，技术就业市场将发生剧变。作者认为，由于“自动研究”（即研究过程本身的自动化）的出现，大多数机器学习（ML）研究职位将在四年内被淘汰。

随着人工智能接管机器学习的理论和实验工作，作者指出，未来仅存的高薪职位将属于“具备高主观能动性的适应型运维粘合剂（ops glue guys）”。这些人不再通过传统研究创造价值，而是通过务实的高级运营与执行发挥作用。

这些幸存职位的关键特征包括：
*   **问题发现：** 深入一线识别现实问题并确定其优先级的。
*   **全局背景：** 利用广泛的情境感知能力来指导技术决策。
*   **快速实施：** 能够迅速实施可扩展修复方案的能力。

总之，本文的结论是，行业的未来在于那些能够弥合自动化研究与可扩展实际应用之间鸿沟的高主观能动性人才。核心焦点已从发现新算法转向了确保技术大规模运作所需的后勤与运营“粘合剂”。

---

## 8. Google Antigravity ACP using "custom-agent" consumes 4x quota per token

**原文标题**: Google Antigravity ACP using "custom-agent" consumes 4x quota per token

**原文链接**: [https://github.com/google-antigravity/antigravity-cli/issues/1890](https://github.com/google-antigravity/antigravity-cli/issues/1890)

生成摘要时出错

---

## 9. Microplastics in household dust

**原文标题**: Microplastics in household dust

**原文链接**: [https://idw-online.de/en/news881452](https://idw-online.de/en/news881452)

生成摘要时出错

---

## 10. Underrated reasons to be thankful VI

**原文标题**: Underrated reasons to be thankful VI

**原文链接**: [https://dynomight.net/thanks-6/](https://dynomight.net/thanks-6/)

生成摘要时出错

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 2 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 3 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 4 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 5 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 6 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 7 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 8 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 9 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 10 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 11 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 12 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 13 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 14 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 15 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 16 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 17 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 18 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 19 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 20 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 21 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 22 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 23 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 24 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 25 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 26 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 27 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 28 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 29 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 30 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 31 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 32 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 33 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 34 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 35 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 36 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 37 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 38 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 39 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 40 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 41 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 42 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 43 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 44 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 45 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 46 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 47 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 48 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 49 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 50 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 51 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 52 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 53 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 54 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 55 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 56 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 57 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 58 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 59 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 60 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 61 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 62 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 63 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 64 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 65 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 66 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 67 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 68 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 69 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 70 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 71 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 72 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 73 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 74 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 75 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 76 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 77 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 78 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 79 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 80 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 81 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 82 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 83 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 84 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 85 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 86 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 87 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 88 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 89 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 90 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 91 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 92 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 93 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 94 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 95 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 96 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 97 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 98 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 99 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 100 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 101 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 102 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 103 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 104 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 105 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 106 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 107 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 108 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 109 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 110 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 111 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 112 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 113 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 114 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 115 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 116 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 117 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 118 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 119 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 120 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 121 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 122 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 123 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 124 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 125 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 126 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 127 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 128 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 129 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 130 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 131 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 132 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 133 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 134 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 135 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 136 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 137 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 138 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 139 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 140 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 141 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 142 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 143 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 144 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 145 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 146 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 147 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 148 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 149 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 150 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 151 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 152 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 153 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 154 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 155 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 156 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 157 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 158 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 159 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 160 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 161 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 162 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 163 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 164 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 165 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 166 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 167 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 168 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 169 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 170 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 171 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 172 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 173 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 174 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 175 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 176 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 177 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 178 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 179 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 180 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 181 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 182 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 183 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 184 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 185 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 186 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 187 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 188 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 189 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 190 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 191 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 192 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 193 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 194 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 195 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 196 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 197 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 198 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 199 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 200 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 201 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 202 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 203 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 204 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 205 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 206 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 207 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 208 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 209 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 210 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 211 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 212 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 213 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 214 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 215 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 216 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 217 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 218 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 219 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 220 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 221 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 222 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 223 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 224 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 225 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 226 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 227 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 228 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 229 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 230 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 231 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 232 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 233 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 234 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 235 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 236 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 237 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 238 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 239 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 240 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 241 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 242 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 243 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 244 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 245 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 246 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 247 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 248 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 249 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 250 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 251 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 252 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 253 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 254 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 255 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 256 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 257 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 258 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 259 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 260 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 261 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 262 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 263 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 264 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 265 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 266 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 267 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 268 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 269 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 270 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 271 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 272 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 273 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 274 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 275 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 276 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 277 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 278 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 279 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 280 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 281 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 282 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 283 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 284 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 285 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 286 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 287 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 288 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 289 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 290 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 291 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 292 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 293 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 294 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 295 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 296 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 297 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 298 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 299 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 300 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 301 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 302 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 303 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 304 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 305 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 306 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 307 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 308 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 309 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 310 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 311 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 312 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 313 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 314 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 315 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 316 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 317 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 318 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 319 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 320 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 321 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 322 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 323 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 324 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 325 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 326 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 327 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 328 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 329 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 330 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 331 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 332 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 333 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 334 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 335 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 336 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 337 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 338 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 339 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 340 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 341 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 342 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 343 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 344 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 345 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 346 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 347 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 348 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 349 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 350 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 351 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 352 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 353 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 354 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 355 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 356 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 357 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 358 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 359 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 360 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 361 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 362 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 363 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 364 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 365 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 366 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 367 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 368 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 369 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 370 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 371 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 372 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 373 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 374 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 375 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 376 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 377 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 378 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 379 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 380 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 381 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 382 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 383 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 384 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 385 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 386 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 387 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 388 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 389 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 390 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 391 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 392 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 393 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 394 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 395 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 396 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 397 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 398 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 399 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 400 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 401 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 402 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 403 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 404 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 405 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 406 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 407 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 408 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 409 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 410 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 411 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 412 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 413 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 414 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 415 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 416 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 417 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 418 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 419 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 420 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 421 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 422 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 423 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 424 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 425 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 426 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 427 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 428 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 429 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 430 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 431 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 432 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 433 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 434 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 435 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 436 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 437 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 438 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 439 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 440 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 441 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 442 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 443 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 444 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 445 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 446 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 447 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 448 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 449 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 450 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 451 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 452 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 453 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 454 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 455 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 456 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 457 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 458 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 459 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 460 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 461 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 462 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 463 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 464 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 465 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 466 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 467 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 468 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 469 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 470 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 471 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 472 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 473 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 474 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 475 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 476 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 477 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 478 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 479 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 480 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 481 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 482 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 483 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 484 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 485 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 486 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 487 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 488 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 489 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 490 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 491 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 492 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 493 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 494 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 495 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 496 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 497 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 498 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 499 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 500 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 501 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 502 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 503 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 504 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 505 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 506 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 507 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 508 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 509 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 510 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 511 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 512 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 513 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 514 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 515 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 516 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 517 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 518 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 519 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 520 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 521 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 522 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 523 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 524 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 525 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 526 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 527 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 528 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 529 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 530 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 531 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 532 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 533 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 534 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 535 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 536 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 537 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 538 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 539 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 540 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 541 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 542 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 543 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 544 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 545 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 546 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 547 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 548 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 549 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 550 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 551 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 552 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 553 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 554 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 555 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 556 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 557 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 558 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 559 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 560 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 561 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 562 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 563 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 564 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 565 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 566 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 567 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 568 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 569 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 570 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 571 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 572 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 573 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 574 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 575 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 576 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 577 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 578 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 579 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 580 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 581 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 582 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 583 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 584 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 585 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 586 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 587 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 588 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 589 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 590 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 591 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 592 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 593 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 594 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 595 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 596 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 597 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 598 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 599 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 600 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 601 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 602 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 603 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 604 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 605 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 606 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 607 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 608 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 609 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 610 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 611 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 612 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 613 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
