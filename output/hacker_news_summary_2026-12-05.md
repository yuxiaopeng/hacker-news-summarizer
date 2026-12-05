# Hacker News 热门文章摘要 (2026-12-05)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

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

## 11. C64 3D first person game written in assembly by an LLM

**原文标题**: C64 3D first person game written in assembly by an LLM

**原文链接**: [https://github.com/needlestack/lest-c64](https://github.com/needlestack/lest-c64)

生成摘要时出错

---

## 12. Intellectual Debt After Generative AI

**原文标题**: Intellectual Debt After Generative AI

**原文链接**: [https://www.noemamag.com/intellectual-debt-after-generative-ai/](https://www.noemamag.com/intellectual-debt-after-generative-ai/)

生成摘要时出错

---

## 13. The spectrum between coding and vibe coding

**原文标题**: The spectrum between coding and vibe coding

**原文链接**: [https://dmitryfrank.com/articles/ai_for_coding_in_2026](https://dmitryfrank.com/articles/ai_for_coding_in_2026)

生成摘要时出错

---

## 14. An OS with no threads: The Actor Model

**原文标题**: An OS with no threads: The Actor Model

**原文链接**: [https://www.timdbg.com/posts/dbgos-actor-model/](https://www.timdbg.com/posts/dbgos-actor-model/)

生成摘要时出错

---

## 15. Got PQC?

**原文标题**: Got PQC?

**原文链接**: [https://www.gotpqc.com](https://www.gotpqc.com)

生成摘要时出错

---

## 16. Show HN: Weavon, 99.93% Pandoc in 9.3 MB of Rust, 15-50x faster, PDF without TeX

**原文标题**: Show HN: Weavon, 99.93% Pandoc in 9.3 MB of Rust, 15-50x faster, PDF without TeX

**原文链接**: [https://github.com/weavon/weavon](https://github.com/weavon/weavon)

生成摘要时出错

---

## 17. Wax: A User-Friendly Syntax for WebAssembly

**原文标题**: Wax: A User-Friendly Syntax for WebAssembly

**原文链接**: [https://tarides.com/blog/2026-11-26-wax/](https://tarides.com/blog/2026-11-26-wax/)

生成摘要时出错

---

## 18. Darling: Steam, WebKit and the Road to Mac OS 9

**原文标题**: Darling: Steam, WebKit and the Road to Mac OS 9

**原文链接**: [https://blog.darlinghq.org/2026/12/03/steam-webkit-and-the-road-to-mac-os-9/](https://blog.darlinghq.org/2026/12/03/steam-webkit-and-the-road-to-mac-os-9/)

生成摘要时出错

---

## 19. Rust (game) is being rewritten in C#

**原文标题**: Rust (game) is being rewritten in C#

**原文链接**: [https://rust.facepunch.com/news/skin-deep#RustEngine](https://rust.facepunch.com/news/skin-deep#RustEngine)

生成摘要时出错

---

## 20. I pen plotted secp256k1 (Bitcoin's elliptic curve)

**原文标题**: I pen plotted secp256k1 (Bitcoin's elliptic curve)

**原文链接**: [https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve)

生成摘要时出错

---

## 21. Minimax M4 Benchmarks on Artificial Analysis

**原文标题**: Minimax M4 Benchmarks on Artificial Analysis

**原文链接**: [https://artificialanalysis.ai/models/minimax-m4](https://artificialanalysis.ai/models/minimax-m4)

生成摘要时出错

---

## 22. Post-Quantum GitHub SSH

**原文标题**: Post-Quantum GitHub SSH

**原文链接**: [https://bauer.codes/post/2026/12/post-quantum-github-ssh/](https://bauer.codes/post/2026/12/post-quantum-github-ssh/)

生成摘要时出错

---

## 23. How I almost found the eMudhra d=4 Private Key

**原文标题**: How I almost found the eMudhra d=4 Private Key

**原文链接**: [https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html)

生成摘要时出错

---

## 24. Acute Effects of Fasting on Cognitive Performance: A Systematic Review

**原文标题**: Acute Effects of Fasting on Cognitive Performance: A Systematic Review

**原文链接**: [https://psycnet.apa.org/fulltext/2026-76741-001.html](https://psycnet.apa.org/fulltext/2026-76741-001.html)

生成摘要时出错

---

## 25. Avoiding embarrassment is getting expensive

**原文标题**: Avoiding embarrassment is getting expensive

**原文链接**: [https://tornikeo.com/avoiding-embarrassment/](https://tornikeo.com/avoiding-embarrassment/)

生成摘要时出错

---

## 26. HN Jobs Trends

**原文标题**: HN Jobs Trends

**原文链接**: [https://hnjobs.mathieularose.com/](https://hnjobs.mathieularose.com/)

生成摘要时出错

---

## 27. US banks are sharing Social Security numbers with advertising giants Reddit, X

**原文标题**: US banks are sharing Social Security numbers with advertising giants Reddit, X

**原文链接**: [https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/)

生成摘要时出错

---

## 28. Icewind Dale

**原文标题**: Icewind Dale

**原文链接**: [https://www.filfre.net/2026/12/icewind-dale/](https://www.filfre.net/2026/12/icewind-dale/)

生成摘要时出错

---

## 29. Show HN: AI tools that run in browser via WebGPU with no uploads

**原文标题**: Show HN: AI tools that run in browser via WebGPU with no uploads

**原文链接**: [https://offlaneai.com/](https://offlaneai.com/)

生成摘要时出错

---

## 30. Nvidia Delays Quarterly Report Due to Material Weaknesses in Internal Controls

**原文标题**: Nvidia Delays Quarterly Report Due to Material Weaknesses in Internal Controls

**原文链接**: [https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645)

生成摘要时出错

---

## 31. Hafenbaron – an economic simulation in the style of 'Ports of Call'

**原文标题**: Hafenbaron – an economic simulation in the style of 'Ports of Call'

**原文链接**: [https://amiga-news.de/en/news/AN-2026-12-00023-EN.html](https://amiga-news.de/en/news/AN-2026-12-00023-EN.html)

生成摘要时出错

---

## 32. Who is accountable for the acts of AI systems?

**原文标题**: Who is accountable for the acts of AI systems?

**原文链接**: [https://www.harvardmagazine.com/ai/ai-legal-responsibility](https://www.harvardmagazine.com/ai/ai-legal-responsibility)

生成摘要时出错

---

## 33. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill)

**原文标题**: Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill)

**原文链接**: [https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/)

生成摘要时出错

---

## 34. Examining a vintage RAM chip, I find a counterfeit with a different die (2017)

**原文标题**: Examining a vintage RAM chip, I find a counterfeit with a different die (2017)

**原文链接**: [https://www.righto.com/2017/08/inside-fake-ram-chip-i-found-something.html](https://www.righto.com/2017/08/inside-fake-ram-chip-i-found-something.html)

生成摘要时出错

---

## 35. Show HN: Plastic disk force chain simulator

**原文标题**: Show HN: Plastic disk force chain simulator

**原文链接**: [https://forcechains.jkool.dev/](https://forcechains.jkool.dev/)

生成摘要时出错

---

## 36. Where does the Fourier transform come from?

**原文标题**: Where does the Fourier transform come from?

**原文链接**: [https://fasterik.net/blog/where-does-the-fourier-transform-come-from/](https://fasterik.net/blog/where-does-the-fourier-transform-come-from/)

生成摘要时出错

---

## 37. Fears over OpenAI missing revenue targets prompt tech sell-off

**原文标题**: Fears over OpenAI missing revenue targets prompt tech sell-off

**原文链接**: [https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off)

生成摘要时出错

---

## 38. Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090

**原文标题**: Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090

**原文链接**: [https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090)

生成摘要时出错

---

## 39. Nvidia finds 'material weakness' in controls over financial reporting

**原文标题**: Nvidia finds 'material weakness' in controls over financial reporting

**原文链接**: [https://www.ft.com/content/5b6c122b-1b13-4d06-8f4e-b43705b68803](https://www.ft.com/content/5b6c122b-1b13-4d06-8f4e-b43705b68803)

生成摘要时出错

---

## 40. Transferring human thoughts into Qwen

**原文标题**: Transferring human thoughts into Qwen

**原文链接**: [https://ruxytrace.com/research/thought-transfer/](https://ruxytrace.com/research/thought-transfer/)

生成摘要时出错

---

## 41. Post-quantum key exchange in Tailscale v1.106

**原文标题**: Post-quantum key exchange in Tailscale v1.106

**原文链接**: [https://tailscale.com/blog/pqc-key-exchange](https://tailscale.com/blog/pqc-key-exchange)

生成摘要时出错

---

## 42. Plain Text Accounting

**原文标题**: Plain Text Accounting

**原文链接**: [https://plaintextaccounting.org/](https://plaintextaccounting.org/)

生成摘要时出错

---

## 43. Memtest86+ v9.10 adds NUMA support for multi-socket servers

**原文标题**: Memtest86+ v9.10 adds NUMA support for multi-socket servers

**原文链接**: [https://github.com/memtest86plus/memtest86plus/releases/tag/v9.10](https://github.com/memtest86plus/memtest86plus/releases/tag/v9.10)

生成摘要时出错

---

## 44. Keeping HTTPS Connections Safe in Chrome

**原文标题**: Keeping HTTPS Connections Safe in Chrome

**原文链接**: [https://blog.google/security/keeping-https-connections-safe-in-chrome/](https://blog.google/security/keeping-https-connections-safe-in-chrome/)

生成摘要时出错

---

## 45. I quit big tech to build with AI

**原文标题**: I quit big tech to build with AI

**原文链接**: [https://drawsolve.com/blog/building-with-ai](https://drawsolve.com/blog/building-with-ai)

生成摘要时出错

---

## 46. Audit of 100 Show HN apps: 36% have /llms.txt, only 23% enforce DMARC

**原文标题**: Audit of 100 Show HN apps: 36% have /llms.txt, only 23% enforce DMARC

**原文链接**: [https://zcoldwater.github.io/launch-audit-reports/indie-launch-benchmark-2026/](https://zcoldwater.github.io/launch-audit-reports/indie-launch-benchmark-2026/)

生成摘要时出错

---

## 47. Qwen4-35B-A3B

**原文标题**: Qwen4-35B-A3B

**原文链接**: [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

生成摘要时出错

---

## 48. Am I a developer or just a good Googler? (2013)

**原文标题**: Am I a developer or just a good Googler? (2013)

**原文链接**: [https://www.hanselman.com/blog/am-i-really-a-developer-or-just-a-good-googler](https://www.hanselman.com/blog/am-i-really-a-developer-or-just-a-good-googler)

生成摘要时出错

---

## 49. AI may not be a bubble. But the way we're financing it might be

**原文标题**: AI may not be a bubble. But the way we're financing it might be

**原文链接**: [https://finance.yahoo.com/technology/ai/articles/ai-may-not-bubble-way-052200550.html](https://finance.yahoo.com/technology/ai/articles/ai-may-not-bubble-way-052200550.html)

生成摘要时出错

---

## 50. Prelude 9B open European model

**原文标题**: Prelude 9B open European model

**原文链接**: [https://openeurollm.eu/blog/prelude-announcement](https://openeurollm.eu/blog/prelude-announcement)

生成摘要时出错

---

## 51. Show HN: My little VHS digitization project that turned into a family archive

**原文标题**: Show HN: My little VHS digitization project that turned into a family archive

**原文链接**: [https://tapesplit.org](https://tapesplit.org)

生成摘要时出错

---

## 52. Nvidia Board Probing Huang, Ex-Sales Leader Puri for Violations

**原文标题**: Nvidia Board Probing Huang, Ex-Sales Leader Puri for Violations

**原文链接**: [https://www.bloomberg.com/news/articles/2026-12-04/nvidia-board-probing-huang-ex-sales-leader-puri-for-violations](https://www.bloomberg.com/news/articles/2026-12-04/nvidia-board-probing-huang-ex-sales-leader-puri-for-violations)

生成摘要时出错

---

## 53. Show HN: Pushq – MIT-licensed, self-hostable alternative to BullMQ, GCP Task

**原文标题**: Show HN: Pushq – MIT-licensed, self-hostable alternative to BullMQ, GCP Task

**原文链接**: [https://pushqueue.dev/](https://pushqueue.dev/)

生成摘要时出错

---

## 54. Nvidia NT-10Q

**原文标题**: Nvidia NT-10Q

**原文链接**: [https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)

生成摘要时出错

---

## 55. How far behind are open-weight models?

**原文标题**: How far behind are open-weight models?

**原文链接**: [https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html)

生成摘要时出错

---

## 56. Launching S3 Wormhole

**原文标题**: Launching S3 Wormhole

**原文链接**: [https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html)

生成摘要时出错

---

## 57. Bitcoin drops below $50k on fears AI will crack its encryption

**原文标题**: Bitcoin drops below $50k on fears AI will crack its encryption

**原文链接**: [https://www.cnbc.com/2026/12/04/bitcoin-price-today-quantum-fears.html](https://www.cnbc.com/2026/12/04/bitcoin-price-today-quantum-fears.html)

生成摘要时出错

---

## 58. OpenAI Tells Researchers to Steer Clear of Cryptography-Breaking Math

**原文标题**: OpenAI Tells Researchers to Steer Clear of Cryptography-Breaking Math

**原文链接**: [https://archive.ph/NgmHY#selection-853.0-853.69](https://archive.ph/NgmHY#selection-853.0-853.69)

生成摘要时出错

---

## 59. NSA advises immediate transition to post-quantum cryptography

**原文标题**: NSA advises immediate transition to post-quantum cryptography

**原文链接**: [https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

生成摘要时出错

---

## 60. Rex is now available to everyone

**原文标题**: Rex is now available to everyone

**原文链接**: [https://www.superlogical.com/updates/rex-available-to-everyone](https://www.superlogical.com/updates/rex-available-to-everyone)

生成摘要时出错

---

## 61. Man hooks up his 1994 Jeep Cherokee to ChatGPT

**原文标题**: Man hooks up his 1994 Jeep Cherokee to ChatGPT

**原文链接**: [https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding](https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding)

生成摘要时出错

---

## 62. How to hard-fork to save most funds in a quantum emergency (2024)

**原文标题**: How to hard-fork to save most funds in a quantum emergency (2024)

**原文链接**: [https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901)

生成摘要时出错

---

## 63. Honeypots that hack the hacking agent back

**原文标题**: Honeypots that hack the hacking agent back

**原文链接**: [https://github.com/NebuSec/ArtexPot](https://github.com/NebuSec/ArtexPot)

生成摘要时出错

---

## 64. Fingerprinting Chess Players by Their Move Timings

**原文标题**: Fingerprinting Chess Players by Their Move Timings

**原文链接**: [https://healeycodes.com/fingerprinting-chess-players-by-their-move-timings](https://healeycodes.com/fingerprinting-chess-players-by-their-move-timings)

生成摘要时出错

---

## 65. Cloudflare will be fully post-quantum in 2027

**原文标题**: Cloudflare will be fully post-quantum in 2027

**原文链接**: [https://blog.cloudflare.com/project-quantum-leap/](https://blog.cloudflare.com/project-quantum-leap/)

生成摘要时出错

---

## 66. Show HN: ArchLang – floor plans as code, compiled to SVG/DXF/PDF

**原文标题**: Show HN: ArchLang – floor plans as code, compiled to SVG/DXF/PDF

**原文链接**: [https://playground.archlang.uk/](https://playground.archlang.uk/)

生成摘要时出错

---

## 67. Steller's sea cow: First historical extinction of a marine mammal at human hands

**原文标题**: Steller's sea cow: First historical extinction of a marine mammal at human hands

**原文链接**: [https://www.nhm.ac.uk/discover/stellers-sea-cow-first-historical-extinction-of-marine-mammal-at-human-hands.html](https://www.nhm.ac.uk/discover/stellers-sea-cow-first-historical-extinction-of-marine-mammal-at-human-hands.html)

生成摘要时出错

---

## 68. Renewables Hit Record 65.4% Share of Germany's Power Generation

**原文标题**: Renewables Hit Record 65.4% Share of Germany's Power Generation

**原文链接**: [https://oilprice.com/Latest-Energy-News/World-News/Renewables-Hit-Record-654-Share-of-Germanys-Power-Generation.html](https://oilprice.com/Latest-Energy-News/World-News/Renewables-Hit-Record-654-Share-of-Germanys-Power-Generation.html)

生成摘要时出错

---

## 69. Richest 0.01% of Americans now hold more than in 1929

**原文标题**: Richest 0.01% of Americans now hold more than in 1929

**原文链接**: [https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j)

生成摘要时出错

---

## 70. Flux 3.1 Image

**原文标题**: Flux 3.1 Image

**原文链接**: [https://bfl.ai/blog/flux-3-1](https://bfl.ai/blog/flux-3-1)

生成摘要时出错

---

## 71. Jensen Huang Reportedly Had a Q-Level Nuclear Security Clearance

**原文标题**: Jensen Huang Reportedly Had a Q-Level Nuclear Security Clearance

**原文链接**: [https://futurism.com/artificial-intelligence/jensen-huang-nuclear-security-clearance-spy](https://futurism.com/artificial-intelligence/jensen-huang-nuclear-security-clearance-spy)

生成摘要时出错

---

## 72. All software sucks (2007)

**原文标题**: All software sucks (2007)

**原文链接**: [https://harmful.cat-v.org/software/](https://harmful.cat-v.org/software/)

生成摘要时出错

---

## 73. Jiga (YC W21) Is Hiring Staff Product Manager to Make Manufacturing Great Again

**原文标题**: Jiga (YC W21) Is Hiring Staff Product Manager to Make Manufacturing Great Again

**原文链接**: [https://jiga.io/about-us/](https://jiga.io/about-us/)

生成摘要时出错

---

## 74. Jensen Huang’s defiant approach during appearance before Senate committee

**原文标题**: Jensen Huang’s defiant approach during appearance before Senate committee

**原文链接**: [https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031)

生成摘要时出错

---

## 75. Show HN: misa77 – Up to 3x faster decompression than zstd, with better ratios

**原文标题**: Show HN: misa77 – Up to 3x faster decompression than zstd, with better ratios

**原文链接**: [https://github.com/welcome-to-the-sunny-side/misa77/tree/main](https://github.com/welcome-to-the-sunny-side/misa77/tree/main)

生成摘要时出错

---

## 76. MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model

**原文标题**: MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model

**原文链接**: [https://github.com/MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4)

生成摘要时出错

---

## 77. Google, Mozilla kicking out P-256 in wake of mystery cryptographic algo weakness

**原文标题**: Google, Mozilla kicking out P-256 in wake of mystery cryptographic algo weakness

**原文链接**: [https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707)

生成摘要时出错

---

## 78. This Lady Is Hitting Every Shop in NYC (2024)

**原文标题**: This Lady Is Hitting Every Shop in NYC (2024)

**原文链接**: [https://annekadet.substack.com/p/locavore](https://annekadet.substack.com/p/locavore)

生成摘要时出错

---

## 79. macOS 27.3: New "Accessibility" Permission Warning

**原文标题**: macOS 27.3: New "Accessibility" Permission Warning

**原文链接**: [https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/)

生成摘要时出错

---

## 80. For the First Time, Physicists Have Observed Light Reflecting Backward in Time

**原文标题**: For the First Time, Physicists Have Observed Light Reflecting Backward in Time

**原文链接**: [https://www.sciencealert.com/for-the-first-time-physicists-have-observed-light-reflecting-backward-in-time](https://www.sciencealert.com/for-the-first-time-physicists-have-observed-light-reflecting-backward-in-time)

生成摘要时出错

---

## 81. Show HN: Nixorium – NixOS fleet management, in daily use in my school's labs

**原文标题**: Show HN: Nixorium – NixOS fleet management, in daily use in my school's labs

**原文链接**: [https://github.com/giovantenne/nixorium](https://github.com/giovantenne/nixorium)

生成摘要时出错

---

## 82. Mistral Crash Dynamics, aka Crashtral

**原文标题**: Mistral Crash Dynamics, aka Crashtral

**原文链接**: [https://mistral.ai/news/mistral-crash-dynamics/](https://mistral.ai/news/mistral-crash-dynamics/)

生成摘要时出错

---

## 83. US economy unexpectedly loses jobs in November with unemployment rate at 4%

**原文标题**: US economy unexpectedly loses jobs in November with unemployment rate at 4%

**原文链接**: [https://www.reuters.com/world/us/us-economy-unexpectedly-shed-jobs-november-unemployment-rate-falls-40-2026-12-04/](https://www.reuters.com/world/us/us-economy-unexpectedly-shed-jobs-november-unemployment-rate-falls-40-2026-12-04/)

生成摘要时出错

---

## 84. Laravel for COBOL

**原文标题**: Laravel for COBOL

**原文链接**: [https://github.com/pihedy/laravel-cobol](https://github.com/pihedy/laravel-cobol)

生成摘要时出错

---

## 85. OpenAI solved a problem in computer science and didn't even notice

**原文标题**: OpenAI solved a problem in computer science and didn't even notice

**原文链接**: [https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/)

生成摘要时出错

---

## 86. Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

**原文标题**: Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

**原文链接**: [https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)

生成摘要时出错

---

## 87. OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble"

**原文标题**: OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble"

**原文链接**: [https://futurism.com/artificial-intelligence/openai-financial-trouble](https://futurism.com/artificial-intelligence/openai-financial-trouble)

生成摘要时出错

---

## 88. Show HN: Are we post-quantum? Check your site's TLS

**原文标题**: Show HN: Are we post-quantum? Check your site's TLS

**原文链接**: [https://arewepostquantum.com/](https://arewepostquantum.com/)

生成摘要时出错

---

## 89. Show HN: Simulating a 1975 dungeon board game to fix its class balance

**原文标题**: Show HN: Simulating a 1975 dungeon board game to fix its class balance

**原文链接**: [https://github.com/someben/dungeon-bang](https://github.com/someben/dungeon-bang)

生成摘要时出错

---

## 90. Personal Finance in Claude

**原文标题**: Personal Finance in Claude

**原文链接**: [https://claude.com/resources/articles/introducing-personal-finance-in-claude](https://claude.com/resources/articles/introducing-personal-finance-in-claude)

生成摘要时出错

---

## 91. A 30ft Wall of Trash Looms in the Mojave Desert. Why Won't Anyone Clean It Up?

**原文标题**: A 30ft Wall of Trash Looms in the Mojave Desert. Why Won't Anyone Clean It Up?

**原文链接**: [https://www.propublica.org/article/illegal-dumping-adobe-mountain-three-sisters-california-enforcement](https://www.propublica.org/article/illegal-dumping-adobe-mountain-three-sisters-california-enforcement)

生成摘要时出错

---

## 92. What to Make of the NSA Advisory

**原文标题**: What to Make of the NSA Advisory

**原文链接**: [https://words.filippo.io/nsa-advisory/](https://words.filippo.io/nsa-advisory/)

生成摘要时出错

---

## 93. NixOS 26.11

**原文标题**: NixOS 26.11

**原文链接**: [https://nixos.org/blog/announcements/2026/nixos-2611/](https://nixos.org/blog/announcements/2026/nixos-2611/)

生成摘要时出错

---

## 94. Why is "Will Jesus Christ return" a Polymarket bet?

**原文标题**: Why is "Will Jesus Christ return" a Polymarket bet?

**原文链接**: [https://www.hughparry.com/blog/why-is-jesus-returns-a-polymarket-bet/](https://www.hughparry.com/blog/why-is-jesus-returns-a-polymarket-bet/)

生成摘要时出错

---

## 95. Agent harnesses need their eBPF

**原文标题**: Agent harnesses need their eBPF

**原文链接**: [https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/)

生成摘要时出错

---

## 96. What Could Object Pascal Look Like in 2030?

**原文标题**: What Could Object Pascal Look Like in 2030?

**原文链接**: [https://blogs.remobjects.com/2026/12/02/a-vision-for-pascal-2030-at-ekon/](https://blogs.remobjects.com/2026/12/02/a-vision-for-pascal-2030-at-ekon/)

生成摘要时出错

---

## 97. The bitter lesson ate your AI factory

**原文标题**: The bitter lesson ate your AI factory

**原文链接**: [https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/)

生成摘要时出错

---

## 98. The post-quantum right answers for December 2026

**原文标题**: The post-quantum right answers for December 2026

**原文链接**: [https://www.latacora.com/blog/post-quantum-right-answers-december-2026/](https://www.latacora.com/blog/post-quantum-right-answers-december-2026/)

生成摘要时出错

---

## 99. We moved 1.7 TB off pgvector to our own Rust search engine

**原文标题**: We moved 1.7 TB off pgvector to our own Rust search engine

**原文链接**: [https://circleback.ai/blog/moving-meeting-search-off-postgres-and-pgvector](https://circleback.ai/blog/moving-meeting-search-off-postgres-and-pgvector)

生成摘要时出错

---

## 100. The E-ink Computing Challenge

**原文标题**: The E-ink Computing Challenge

**原文链接**: [https://riddle.press/the-e-ink-computing-challenge/](https://riddle.press/the-e-ink-computing-challenge/)

生成摘要时出错

---

