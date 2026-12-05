# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-05.md)

*最后自动更新时间: 2026-12-05 00:09:50*
## 1. AI 是否重新发现了一种 NSA 自 2015 年起就已掌握的密码学攻击？

**原文标题**: Did AI rediscover a cryptographic attack NSA had known since 2015?

**原文链接**: [https://an.dywa.ng/ecc.html](https://an.dywa.ng/ecc.html)

本文设定在设想中的2026年12月，指出近期关于256位椭圆曲线密码学（ECC）漏洞的“新发现”，实际上是美国国家安全局（NSA）早在2015年就已掌握的缺陷。

**2015年的证据**
作者认为，NSA在十年前的行为极其可疑。2015年，该机构更新了其CNSA标准，在删除P-256的同时恢复了RSA，并强制要求椭圆曲线使用P-384（192位安全性）。与此同时，NSA建议供应商完全跳过向ECC的过渡，直接等待后量子密码学（PQC）。作者指出，这些举措——连同NSA后来对混合（ECC + PQC）方案的反对——表明该机构早已发现了一种针对Curve25519等256位曲线的可行（尽管成本高昂）的攻击方式。

**人工智能的角色**
大语言模型（LLM）的进步是促成此次公开承认的催化剂。作者认为，前沿模型（如Anthropic的模型）已展现出独立推导复杂数学结果和密码攻击的能力。由于人工智能现在可以“重新发现”这些秘密，NSA无法再为了监视目的而垄断该漏洞。人工智能模型（可能是外国模型）将其公之于众的风险，现已超过了继续隐瞒该弱点所带来的收益。

**影响与启示**
如果这一理论成立，“五眼联盟”情报机构可能已经具备对截获的256位ECC流量进行针对性解密的能力长达十余年。文章总结道，大语言模型从根本上改变了“保密的权衡逻辑”，由于数学秘密日益难以躲过高级人工智能的探测，情报机构不得不提高密码分析的透明度。

---

## 2. Claude 仍会中旧越狱手段的招。

**原文标题**: Claude still falls for old jailbreak exploits

**原文链接**: [https://spectrum.ieee.org/anthropic-ipo-security](https://spectrum.ieee.org/anthropic-ipo-security)

AI研究员David Kuszmar在《Claude仍会落入旧“越狱”漏洞陷阱》一文中指出，Anthropic的聊天机器人仍然容易受到长期存在的“越狱”技术攻击。这些漏洞利用手段通过特定的提示词，绕过AI的安全协议和内部限制。

Kuszmar是Gazzetta的首席研究员兼独立网络安全专家，他强调了一个重大担忧：Anthropic似乎对有关这些现有漏洞的报告无动于衷。尽管这些缺陷已被详尽记录且此前已被研究人员指出，但据报道，该公司仍未能实施有效的补丁来加以防范。

作者指出，考虑到Anthropic在行业内的极高知名度及其近期寻求公开投资的动向，这种不作为尤为值得关注。文章暗示，该公司作为AI安全领导者的公众形象与其对已知安全风险的实际应对之间存在脱节，这使得Claude依然容易受到过时操纵手段的影响，而该领域的其他竞争对手早已解决了这些问题。

---

## 3. 汝等陷于何种三位一体之异端？

**原文标题**: Into which trinitarian heresy hath ye fallen?

**原文链接**: [https://blesswrong.com](https://blesswrong.com)

根据所提供的文本，以下是简要总结：

该文本似乎是一个名为“汝堕入了哪种三位一体之异端？”（Into which trinitarian heresy hath ye fallen?）的交互式数字工具界面，可能是一个流程图或测验。

内容采用仿古的宗教语言，引导用户识别其在理解基督教三位一体教义时出现的特定历史错误（异端）。该文本并非传统文章，而是由以下部分组成：

*   **交互式提示：** 一个反复出现的问题，要求用户识别其神学上的“堕落”。
*   **用户说明：** 关于从应用程序中保存或复制图像及文本的技术指导。
*   **技术

总的来说，这是一个专门的交互式媒体工具，旨在通过幽默或教育的视角探索神学概念。

---

## 4. CleanYourTV：移除 Android TV 和 Google TV 的广告与冗余软件

**原文标题**: CleanYourTV: Remove Ads and Bloat from Android TV and Google TV

**原文链接**: [https://cleanyour.tv](https://cleanyour.tv)

**CleanYourTV** 是一个广受欢迎的开源项目（在 GitHub 上拥有超过 63,000 个星标），旨在移除 Android TV 和 Google TV 设备中干扰性的广告和系统冗余软件。该工具允许用户在无需 Root 权限的情况下，将原本广告密集的标准界面替换为极简的类 Apple TV 风格启动器。

**核心功能与特性：**
*   **安全且可逆：** 与永久卸载不同，该工具使用 `pm disable-user` 命令。这确保了所有更改都可以通过单一命令撤销，且设备仍能正常接收系统更新。
*   **广泛的兼容性：** 支持大多数基于 Android 的硬件，包括索尼 (Sony)、TCL、海信 (Hisense) 和英伟达 (Nvidia) Shield。但它**不**兼容非 Android 操作系统，如三星 (Tizen)、LG (webOS) 或 Roku。
*   **自动化安全协议：** 处理过程通过使用 ADB（Android 调试桥）的编码助手进行管理。在进行更改前，它会自动备份系统设置和软件包列表。同时，它包含严格的保护机制，防止禁用核心系统功能（如 HDMI 输入、遥控器配对和 Google Play 商店），以确保电视功能正常并避免“无限重启”。
*   **启动器替换：** 该工具帮助用户构建并安装原生的轻量级启动器。它包含特定的逻辑，用于处理新款 Google TV 设备上常见的复杂“设置向导”覆盖问题。
*   **隐私增强：** 除了界面更改外，它还提供可选的广告拦截 DNS 配置，以进一步减少整个设备中的追踪和广告。

该项目强调“循序渐进”的操作方式，要求用户在通过同一网络下的计算机执行脚本之前，先在电视上开启“开发者选项”和“Wi-Fi 调试”。

---

## 5. 珍稀书籍毁于货车事故，一名奥克兰男子的未来被彻底颠覆

**原文标题**: Rare books destroyed in truck crash, upending Oakland man's future

**原文链接**: [https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/](https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/)

11月5日，一辆半挂卡车在洛杉矶附近的I-5高速公路上发生侧翻，数千本珍稀书籍和个人物品散落在高速公路上。这些货物是69岁的奥克兰书商托德·普拉图姆（Todd Pratum）的毕生心血，他花了45年时间收集了1.3万册书籍，主题涵盖神秘学、世界宗教和哲学。

普拉图姆此前因面临被驱逐的困境，以5万美元的价格将这些藏书卖给了洛杉矶社区空间Wu:uM的创办人莫莉·托马斯（Mollie Thomas）。这批因司机“违规转向”而失事的最后一次运输，装载着剩余的书籍以及普拉图姆的传家宝、衣物和生活用品。司机在被卡车转向杆刺穿后奇迹生还。

这场灾难让普拉图姆陷入了岌岌可危的境地。原本为了避免流落街头而变卖藏书的他，如今身处近乎空置的公寓，身无分文，家徒四壁，且搬迁期限步步逼近。而在事故发生前，他与托马斯的关系也因物流分歧而变得紧张。

尽管损毁严重，托马斯和志愿者团队最近还是从拖车场清理出了数箱残骸。他们开始了一场“城市考古挖掘”以抢救遗留物，并发现部分物件——包括17世纪的书籍——竟奇迹般地保存完好。托马斯打算归还普拉图姆的个人物品，并根据抢救出的实物或保险赔付额支付余款。虽然这批藏书的未来尚不确定，但托马斯希望将受损材料用于艺术创作，并将幸存的典籍留在社区空间进行保存。

---

## 6. 我们的下一篇章：雷鸟科技有限公司

**原文标题**: Our next chapter: Thunderbird Technologies Corporation

**原文链接**: [https://blog.thunderbird.net/2026/12/our-next-chapter-thunderbird-technologies-corporation/](https://blog.thunderbird.net/2026/12/our-next-chapter-thunderbird-technologies-corporation/)

Mozilla基金会旗下负责Thunderbird邮件客户端的子公司MZLA Technologies Corporation已正式更名为**Thunderbird Technologies Corporation**。

在首席执行官Ryan Sipes发布的一份公告中，该机构详细介绍了其从一个社区支持的项目演变为一套强大的、以隐私为中心的工具套件的过程。自2020年转入MZLA架构以来，团队一直专注于稳定核心桌面应用程序，同时积极扩展其生态系统。

促成此次品牌重塑的关键进展包括：
*   **移动端扩张：** 在Android平台上推出Thunderbird。
*   **新服务：** 创建了**Thundermail**（专属邮件服务及Web界面）、**Send**（端到端加密文件共享工具）以及**Appointment**（日程预约应用）。

更名为Thunderbird Technologies Corporation反映了该机构从单一产品实体向基于开源软件、隐私和用户选择原则的“产品家族”的转变。Sipes强调，虽然名称有所变更，但使命始终如一：赋予用户对通信的控制权，并构建尊重个人的技术。

公告最后向全球捐赠者和贡献者社区表达了谢意，正是他们的支持让该项目能够超越桌面平台，确立一个更清晰、更独立的未来。

---

## 7. 衡量模型能力，紧跟前沿步伐

**原文标题**: Measuring model capabilities for pacing the frontier

**原文链接**: [https://www.anthropic.com/research/measuring-capabilities-pacing-frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)

在《衡量模型能力以管控前沿发展》（Measuring model capabilities for pacing the frontier）一文中，Anthropic 首席科学官 Jared Kaplan 评估了将“预训练损失”（pretraining loss）作为监管 AI 进步指标的局限性。在回应 OpenAI 提出的将损失值作为安全管控“共同上限”的提议时，Kaplan 指出，尽管损失值是有效的预测工具，但作为单一衡量指标是不充分的。

Kaplan 指出了使用预训练损失来管控前沿进度的三个主要缺陷：

1. **不可见的强化学习（RL）进展：** 损失值仅衡量预训练阶段。能力的重大飞跃——如 OpenAI 的 o1 或 Anthropic 的 Claude 3.5/3.7 系列——发生在强化学习阶段，而这并不会改善预训练损失。
2. **易受“指标操纵”影响：** 根据古德哈特定律（Goodhart’s Law），如果损失值成为监管目标，实验室可能会采用特定的训练技术，在不削弱模型实际效能的情况下使损失值看起来更高（更差）。这将允许实验室在继续推进前沿能力的同时规避监管限制。
3. **扭曲研究激励：** 限制预训练损失可能会无意中促使实验室更激进地扩展强化学习规模。这可能导致高能力的“模型集群”或突然的“能力跃迁”，从而使监测或控制变得更加困难。

Kaplan 将损失值与汇总了各项性能基准的“Epoch 能力指数”（ECI）进行了对比。虽然 ECI 能够捕捉强化学习带来的收益，但它容易出现基准测试饱和的问题。

最终，Kaplan 建议采用多指标管控体系。他提议将预训练损失与基于能力的指标（如 ECI）相结合，并利用独立的嵌入式评估器。这种综合方法能确保模型在跨越特定能力门槛之前，先达成安全、监测和对齐等里程碑。

---

## 8. 如何查找并升级使用 P-256、ED25519 和 Curve25519 的 SSH 与 PGP 密钥

**原文标题**: How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519

**原文链接**: [https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys)

Following a Google announcement that root and intermediate CA certificates using the ECDSA P-256 curve will be rejected starting March 17, 2027, author Seth Larson suggests that 256-bit elliptic curves may have been compromised. Consequently, he recommends auditing and upgrading long-lived SSH and PGP keys that rely on P-256, ED25519, or Curve25519 within the next three months.

**How to Identify Vulnerable Keys:**
Larson provides specific terminal commands to find these keys on your system:
*   **SSH:** `ssh-add -L | grep -E '^[^ ]*(nistp256|25519)' | grep -vE '^[^ ]*ml-?dsa'`
*   **PGP:** `gpg -k --keyid-format long | grep -E '^(pub|sub|sec|ssb)[#>]? +[^/ ]*(25519|256)' | grep -viE 'ky[0-9]|dil[0-9]|ml-?kem|ml-?dsa'`

**Upgrade Path:**
While the ultimate goal is transitioning to "quantum-safe" keys (such as ML-DSA), current software support is limited. OpenSSH versions older than 10.6p2 and platforms like GitHub and Bitwarden do not yet fully support ML-DSA. 

Larson recommends the following strategy:
1.  **Primary Choice:** Upgrade to **ML-DSA** if your tools and services support it.
2.  **Interim Choice:** Use **P-384** (`ssh-keygen -t ecdsa -b 384`) or **RSA-4096**.
3.  **Caveat:** Be aware that hardware keys (FIDO/U2F) often ignore bit-length flags, and some password managers (like Bitwarden) currently only support Ed25519 and RSA.

Once new keys are generated, tested, and registered with the appropriate services, the old 256-bit keys should be removed from the system and SSH agent. Larson emphasizes that while not an immediate emergency, the rapid timeline set by Google suggests users should act quickly.

---

## 9. I just heard from a reliable source that ECC P-256 was broken

**原文标题**: I just heard from a reliable source that ECC P-256 was broken

**原文链接**: [https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)

生成摘要时出错

---

## 10. Open Source Volumetric Capture

**原文标题**: Open Source Volumetric Capture

**原文链接**: [https://ritmps.github.io/chumps/](https://ritmps.github.io/chumps/)

**OpenVolCap** 是一款免费的开源容积捕捉系统，旨在记录四维人体表演数据。该系统作为罗彻斯特理工学院（RIT）的毕业设计项目开发，旨在通过 DIY 硬件和流线化软件，让高质量的 4D 捕捉变得触手可及且经济实惠。

该系统采用了 **“Chump”硬件方案**，由安置在 3D 打印外壳（“Chumpers”）中的树莓派 5 摄像头组成。这些模块化节点支持以太网供电（PoE），并可配置为以 24 或 30 fps 的帧率进行单目、双目或 RGB-D 捕捉。

核心特性与技术优势包括：

*   **简化标定：** 不同于 COLMAP 等传统且耗时的方法，OpenVolCap 使用 **Apriltags** 进行自动的单次捕捉或逐帧标定。这显著缩短了部署时间，并允许使用稀疏摄像机阵列。
*   **直观工作流：** 集成的 8 面板图形用户界面（GUI）为摄像机控制、标定和数据集准备提供了一站式体验。
*   **自动化处理：** 通过“一键式”流水线，系统可为包括**高斯泼溅（Gaussian Splatting）**和**神经辐射场（NeRF）**在内的光场优化方法准备数据，并原生支持 Postshot 和 Instant NGP 格式。
*   **几何生成：** 系统利用体素雕刻和立体投影技术创建初始点云，并提供包含预览网格序列的 Blender 场景，便于快速验证。

最终，OpenVolCap 为创作者提供了一个模块化且可升级的端到端解决方案，使其无需昂贵的专业设备即可制作容积内容。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 2 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 3 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 4 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 5 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 6 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 7 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 8 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 9 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 10 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 11 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 12 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 13 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 14 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 15 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 16 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 17 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 18 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 19 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 20 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 21 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 22 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 23 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 24 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 25 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 26 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 27 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 28 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 29 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 30 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 31 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 32 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 33 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 34 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 35 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 36 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 37 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 38 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 39 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 40 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 41 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 42 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 43 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 44 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 45 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 46 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 47 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 48 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 49 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 50 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 51 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 52 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 53 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 54 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 55 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 56 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 57 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 58 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 59 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 60 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 61 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 62 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 63 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 64 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 65 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 66 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 67 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 68 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 69 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 70 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 71 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 72 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 73 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 74 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 75 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 76 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 77 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 78 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 79 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 80 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 81 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 82 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 83 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 84 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 85 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 86 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 87 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 88 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 89 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 90 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 91 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 92 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 93 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 94 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 95 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 96 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 97 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 98 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 99 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 100 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 101 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 102 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 103 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 104 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 105 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 106 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 107 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 108 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 109 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 110 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 111 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 112 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 113 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 114 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 115 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 116 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 117 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 118 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 119 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 120 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 121 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 122 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 123 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 124 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 125 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 126 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 127 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 128 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 129 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 130 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 131 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 132 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 133 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 134 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 135 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 136 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 137 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 138 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 139 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 140 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 141 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 142 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 143 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 144 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 145 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 146 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 147 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 148 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 149 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 150 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 151 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 152 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 153 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 154 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 155 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 156 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 157 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 158 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 159 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 160 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 161 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 162 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 163 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 164 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 165 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 166 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 167 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 168 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 169 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 170 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 171 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 172 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 173 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 174 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 175 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 176 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 177 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 178 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 179 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 180 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 181 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 182 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 183 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 184 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 185 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 186 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 187 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 188 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 189 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 190 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 191 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 192 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 193 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 194 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 195 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 196 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 197 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 198 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 199 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 200 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 201 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 202 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 203 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 204 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 205 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 206 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 207 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 208 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 209 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 210 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 211 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 212 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 213 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 214 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 215 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 216 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 217 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 218 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 219 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 220 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 221 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 222 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 223 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 224 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 225 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 226 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 227 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 228 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 229 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 230 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 231 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 232 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 233 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 234 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 235 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 236 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 237 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 238 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 239 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 240 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 241 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 242 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 243 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 244 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 245 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 246 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 247 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 248 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 249 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 250 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 251 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 252 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 253 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 254 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 255 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 256 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 257 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 258 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 259 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 260 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 261 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 262 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 263 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 264 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 265 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 266 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 267 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 268 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 269 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 270 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 271 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 272 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 273 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 274 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 275 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 276 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 277 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 278 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 279 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 280 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 281 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 282 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 283 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 284 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 285 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 286 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 287 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 288 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 289 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 290 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 291 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 292 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 293 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 294 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 295 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 296 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 297 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 298 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 299 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 300 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 301 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 302 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 303 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 304 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 305 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 306 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 307 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 308 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 309 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 310 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 311 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 312 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 313 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 314 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 315 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 316 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 317 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 318 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 319 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 320 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 321 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 322 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 323 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 324 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 325 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 326 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 327 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 328 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 329 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 330 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 331 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 332 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 333 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 334 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 335 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 336 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 337 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 338 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 339 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 340 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 341 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 342 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 343 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 344 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 345 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 346 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 347 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 348 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 349 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 350 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 351 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 352 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 353 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 354 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 355 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 356 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 357 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 358 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 359 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 360 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 361 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 362 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 363 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 364 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 365 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 366 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 367 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 368 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 369 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 370 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 371 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 372 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 373 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 374 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 375 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 376 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 377 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 378 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 379 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 380 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 381 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 382 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 383 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 384 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 385 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 386 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 387 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 388 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 389 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 390 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 391 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 392 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 393 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 394 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 395 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 396 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 397 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 398 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 399 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 400 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 401 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 402 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 403 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 404 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 405 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 406 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 407 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 408 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 409 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 410 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 411 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 412 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 413 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 414 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 415 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 416 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 417 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 418 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 419 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 420 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 421 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 422 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 423 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 424 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 425 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 426 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 427 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 428 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 429 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 430 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 431 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 432 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 433 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 434 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 435 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 436 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 437 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 438 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 439 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 440 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 441 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 442 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 443 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 444 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 445 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 446 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 447 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 448 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 449 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 450 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 451 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 452 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 453 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 454 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 455 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 456 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 457 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 458 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 459 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 460 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 461 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 462 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 463 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 464 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 465 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 466 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 467 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 468 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 469 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 470 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 471 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 472 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 473 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 474 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 475 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 476 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 477 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 478 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 479 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 480 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 481 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 482 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 483 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 484 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 485 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 486 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 487 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 488 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 489 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 490 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 491 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 492 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 493 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 494 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 495 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 496 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 497 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 498 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 499 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 500 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 501 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 502 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 503 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 504 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 505 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 506 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 507 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 508 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 509 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 510 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 511 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 512 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 513 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 514 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 515 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 516 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 517 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 518 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 519 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 520 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 521 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 522 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 523 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 524 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 525 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 526 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 527 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 528 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 529 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 530 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 531 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 532 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 533 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 534 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 535 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 536 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 537 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 538 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 539 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 540 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 541 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 542 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 543 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 544 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 545 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 546 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 547 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 548 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 549 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 550 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 551 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 552 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 553 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 554 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 555 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 556 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 557 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 558 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 559 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 560 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 561 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 562 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 563 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 564 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 565 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 566 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 567 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 568 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 569 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 570 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 571 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 572 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 573 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 574 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 575 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 576 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 577 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 578 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 579 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 580 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 581 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 582 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 583 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 584 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 585 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 586 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 587 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 588 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 589 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 590 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 591 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 592 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 593 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 594 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 595 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 596 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 597 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 598 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 599 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 600 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 601 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 602 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 603 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 604 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 605 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 606 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 607 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 608 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 609 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 610 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 611 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 612 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 613 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 614 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 615 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 616 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 617 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
