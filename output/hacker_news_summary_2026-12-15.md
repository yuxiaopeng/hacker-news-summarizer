# Hacker News 热门文章摘要 (2026-12-15)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. 循环工程原则：构建自主AI系统的指南

**原文标题**: Principles of Loop Engineering

**原文链接**: [https://jonathannen.com/principles-of-loop-engineering/](https://jonathannen.com/principles-of-loop-engineering/)

本文介绍了
循环工程的核心原则，旨在设计能让AI自主工作、评估结果并纠正错误的循环系统。主要原则包括：1. 建立反压机制防止队列拥堵；2. 避免循环依赖以防系统振荡；3. 闭环获取真实反馈；4. 为每个循环赋予单一可测量的目的；5. 将代码库作为核心约束框架实现自我进化；6. 赋予循环减法（删代码）的能力；7. 加快反馈速度以保持系统稳定；8. 严格限制循环重写自身指令的权限，需通过监督循环来完成。

---

## 2. GPT-6.3 Astra在视频创作与3D建模中表现惊艳

**原文标题**: GPT-6.3 Astra is a beast at video creation and 3D modeling

**原文链接**: [https://simonwillison.net/2026/Dec/13/astra-is-a-beast/](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/)

OpenAI推出的GPT-6.3 Astra在2D、3D动画与建模领域展现出强大实力。它不依赖传统的视频生成模型，而是通过静态图像生成与自定义C++、Python等代码引擎相结合的方式创作复杂的动画视频。此外，Astra在游戏项目升级、Blender 3D建模及各类网页3D互动项目中也表现出独特的审美和卓越的技术能力，引发广泛关注。

---

## 3. Skydive：开启电脑使用的新纪元

**原文标题**: Skydive

**原文链接**: [https://openai.com/index/meet-skydive/](https://openai.com/index/meet-skydive/)

OpenAI推出全新电脑操作界面Skydive，它能将语音或文字指令实时转化为电脑上的实际操作，速度比以往的ChatGPT电脑使用功能快10倍以上。Skydive支持macOS系统的ChatGPT桌面应用，允许用户通过语音或文本与电脑自然协作，自动执行复杂任务。新功能得益于GPT-6模型家族在速度、准确性和对齐方面的突破，并在速度、实时音视频流处理和安全栈上进行了全面重新构建。目前，该功能已向欧洲经济区、英国和瑞士以外的Pro用户以及全球Business Premium用户推出。

---

## 4. 被认为是年龄最大的野生鸟类威斯敏在夏威夷被发现

**原文标题**: Wisdom, believed to be the oldest wild bird, spotted on Hawaiian island

**原文链接**: [https://apnews.com/article/albatross-oldest-bird-hawaiian-islands-646731ead82f0d3abb03ade0481284b4](https://apnews.com/article/albatross-oldest-bird-hawaiian-islands-646731ead82f0d3abb03ade0481284b4)

美联社报道称，被称为全球已知年龄最大的野生鸟类——一只名叫“威斯敏”（Wisdom）的Laysan信天翁，近日在夏威夷群岛再次被生物学家发现。这只信天翁是一只雌性，至少已经有74岁高龄。它的再次出现让科学家们感到兴奋，因为这不仅证明了它依然健在，也为研究海鸟的寿命和繁衍提供了宝贵的数据。威斯敏在其漫长的一生中抚育了数十只雏鸟，堪称自然界中的传奇鸟类母亲。

---

## 5. DeepSeek-v4.1-Flash-1214 及历史版本更新日志

**原文标题**: DeepSeek-v4.1-Flash-1214

**原文链接**: [https://api-docs.deepseek.com/zh-cn/updates/](https://api-docs.deepseek.com/zh-cn/updates/)

本文档记录了 DeepSeek 系列模型的版本演进与更新日志。最新推出的 DeepSeek-V4.1-Flash-1214 在性能、耗时、自动电脑操作（CUA）及项目构建能力上显著提升；此前还陆续发布了全家桶应用 API、自研搜索 API，以及 V4-Pro、V4-Flash 等多个重要版本的迭代，持续优化多模态理解、Agent 能力、推理效率与 API 定价。

---

## 6. 如何从 Let's Encrypt 获取 P-384 证书

**原文标题**: How to get P-384 certificates from Let's Encrypt

**原文链接**: [https://sslboard.com/blog/p384-certificates-lets-encrypt.md/](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/)

由于谷歌浏览器
将停止信任 ECDSA P-256 证书颁发机构密钥，Let's Encrypt 敦促用户改用 P-384 证书。获取 P-384 证书只需在 ACME 客户端中修改配置（指定 P-384 密钥类型）并强制续期。多数主流客户端如 Certbot、acme.sh 等已将 P-384 设为默认或支持配置，部分客户端则无法支持。修改后需确保所有服务器加载了新证书，并可通过 SSLBoard 等工具扫描验证。

---

## 7. Oxide的的技术评审规范与价值

**原文标题**: Technical Review at Oxide

**原文链接**: [https://rfd.shared.oxide.computer/rfd/0801](https://rfd.shared.oxide.computer/rfd/0801)

本文介绍了Oxide公司的技术评审理念，强调了产出物的重要性。评审的核心价值观包括责任感、团队合作、严谨性、同理心以及多面性与好奇心。评审时的主要考量因素涵盖复杂度、可理解性、风险、鲁棒性与可验证性。最后，文章列举了自我评审、RFD评审、结对评审和异步评审等具体的评审机制，旨在通过团队协作打造高质量的产品。

---

## 8. Mecari —— 日语发音与声调预测工具

**原文标题**: Mecari – Japanese pronunciation and pitch accent predictor

**原文链接**: [https://google.github.io/mecari/](https://google.github.io/mecari/)

本文介绍了一个名为 Mecari 的日语发音与声调预测工具及其相关功能选项。主要内容涵盖输出设置（如平假名处理、省略严格或模糊匹配、显示全部、等价关系、停顿及符号隐藏）、逐字与符号学设置（如标注数字、日期、时间等特殊符号区间）、细粒度对齐（如尽可能将振假名对齐到单个汉字）、声调设置（如复制及特定假名等效处理），以及底层分析机制（包括输入规范化与维特比网格、联合分词与发音网格、声调重音网格等核心技术细节）。

---

## 9. MacBook能感知打字：利用内置运动传感器读取击键

**原文标题**: MacBooks can feel what you type: read keystrokes from the built-in motion sensor

**原文链接**: [https://github.com/ds-kimi/keytremor](https://github.com/ds-kimi/keytremor)

keytremor是一款独立实现的安全研究工具，它能通过MacBook内置的加速计和陀螺仪读取用户的击键内容。在macOS上，任何应用程序无需权限即可高频读取运动传感器数据。每个按键会产生细微振动，结合小型神经网络与语言模型，该工具在未见过的数据测试中可恢复87.9%的字符。这表明硬件运动传感器存在严重的侧信道隐私泄露风险。

---

## 10. 杀死挚爱：你的网络边界必须淘汰

**原文标题**: Kill Your Darlings: Your Network Edge Needs to Go

**原文链接**: [https://taggart-tech.com/edge/](https://taggart-tech.com/edge/)

文章指出，在生成式AI和自动化攻击泛滥的时代，传统的网络边界安全防御已不再管用。黑客如同无孔不入的暴雨，随时寻找漏洞。作者认为，传统的外部网络架构（如防火墙、DMZ、传统VPN等）本质上是制造风险的“风险中心”，且网络设备的漏洞频出。因此，组织必须抛弃对旧架构的迷恋，采用WireGuard等现代技术简化网络，并结合身份验证实施基于身份的访问控制（IBAC）。最后呼吁企业应主动进行架构升级，消除风险中心，迎接零信任时代的挑战，否则将被不留情面地淘汰。

---

## 11. Gemini 智能体即将推出

**原文标题**: Gemini Agent

**原文链接**: [https://gemini.google/overview/agent/](https://gemini.google/overview/agent/)

全新 Gemini 智能体个人化、主动且强大，现已整合至连续对话中。它支持语音交流、屏幕共享及后台任务处理，提供超 70 种语言的免费移动端服务。它能通过 Gmail 和日历为您提供主动的早晨简报和日程提醒，帮您跨应用和网页处理多项复杂任务，且所有操作均在您的掌控与确认下进行。目前该功能正逐步向美、加、澳、韩等地符合条件的个人用户免费推出，兼容 Android、iOS、网页及桌面端。

---

## 12. 无家可归的数字生活

**原文标题**: No home

**原文链接**: [https://ethanmarcotte.com/wrote/no-home/](https://ethanmarcotte.com/wrote/no-home/)

本文作者在进行设计工作时，突然发现屏幕上弹出一个带有激活状态麦克风图标的窗口，引发了其一系列震惊、诊断、批评和恐慌。虽然最终确认软件并未真正录音，但这起事件让作者反思：产品功能折射出开发团队的优先级和企业文化。作者对当前科技行业无孔不入的隐私侵犯、无休止的权限索取以及“人工智能”功能感到极度疲惫。几十年的电脑使用体验，犹如看着陌生人在自己家中随意添置未经允许的家具，甚至需要在椅子里检查是否有窃听器。作者渴望一个不会将音频监控作为选项的科技行业。

---

## 13. HashiCorp HCP Terraform服务在周末后仍未恢复

**原文标题**: HashiCorp HCP Terraform is still down after the weekend

**原文链接**: [https://status.hashicorp.com](https://status.hashicorp.com)

HashiCorp通报了HCP Terraform环境的最新恢复情况，宣布服务已全面恢复，客户可自主恢复操作。为确保安全，官方已关闭所有运行和工作区的自动应用功能，客户需登录后自行重新启用。同时，HashiCorp延长了标准与高级客户的审计日志保留期，实施了多项主动安全加固措施（包括轮换凭证、更新网络分段、重建托管和部署基础设施等），并完成了签名密钥、发布活动、代码库及官方发布渠道的完整性验证，未发现遭到破坏或泄露的证据。目前部分HCP Infragraph快照和HCP Vault Dedicated功能仍存在临时性能降级。

---

## 14. 法国财政部信息系统遭非法入侵

**原文标题**: Unauthorized access to the information system of France's Ministry of Finance

**原文链接**: [https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/)

法国财政部下属的国库署信息系统遭遇网络攻击。2026年12月9日至10日夜间，恶意攻击者利用微软应用程序的一个近期重大漏洞侵入该系统。国库署信息系统团队已全面投入排查并力求尽快恢复服务，同时采取了必要的防御措施，部分服务已被预防性下线。该工作正与各级信息系统安全部门紧密合作开展。

---

## 15. Show HN：多面体展开图的拖拽重排与折叠交互

**原文标题**: Show HN: Polyhedron nets, rearrange and fold in SVG+JS

**原文链接**: [https://erdos.dev/polyhedra/#cuboctahedron](https://erdos.dev/polyhedra/#cuboctahedron)

本文介绍了一个基于 SVG 和 JS 的多面体展开图交互工具。用户可以将多边形拖放到虚线位置，通过悬停边缘查看粘合对应关系。工具支持随机生成展开图、自定义颜色和数字、下载 SVG 以及查看源代码。页面还提供了一个折叠动画功能，可通过进度条直观展示从平面展开图折叠成立体多面体的过程。

---

## 16. 我遭遇黑客攻击后，如何重新审视本地安全

**原文标题**: I got hacked and now treat local security with more care

**原文链接**: [https://mrlokans.work/posts/towards-a-more-secure-local-environment/](https://mrlokans.work/posts/towards-a-more-secure-local-environment/)

作者近期因API密钥泄露遭黑客利用，收到 OpenAI 的超额账单。通过排查发现，原因是编码智能体（Agent）在运行读取了明文 `.env` 文件，并通过第三方LLM路由器导致密钥泄露。这次事故让作者痛定思痛，对本地电脑的安全进行了全面整改：包括关闭所有密钥的明文存储并交由 1Password 管理、为智能体设置严格的访问黑白名单与沙箱隔离、收紧包管理器（npm/pnpm/uv）的供应链安全策略、以及增加全局 gitleaks 钩子防范密钥泄露。作者借
此警示大家不要盲目信任智能体，否则小账单可能变成巨额损失。

---

## 17. 等待人工智能将目光转向人文社科论文

**原文标题**: Wait till AI turns its attention to papers in the humanities and social sciences

**原文链接**: [https://twitter.com/paulg/status/2132515722815316160](https://twitter.com/paulg/status/2132515722815316160)

保罗·格雷厄姆在社交媒体发文指出，人工智能揭露虚假科学论文只是一个开始。当人工智能开始关注人文和社会科学领域的论文时，情况将发生巨大变化。此前这些学科的论文之所以能“幸免于难”，唯一的原因是几乎没人阅读它们，而这种现状即将被人工智能改变。

---

## 18. 我把《GTA在线模式》加载时间缩短了70%

**原文标题**: I cut GTA Online loading times by 70% (2021)

**原文链接**: [https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/)

《GTA在线模式》长期因加载缓慢饱受诟病。作者通过逆向工程和性能分析，发现了导致加载慢的两个核心代码缺陷：一是游戏在解析一个10MB的JSON商店目录时，低效地频繁调用`strlen`导致CPU单核满载；二是解析后进行了一次灾难性的O(n²)复杂度重复项检查，明明所有项都是唯一的却还要逐个比对。作者编写了DLL注入补丁针对性修复了这两个问题，最终将在线模式的加载时间从6分钟缩短至1分50秒，提速约70%。随后该漏洞被R星官方确认并修复，作者也因此获得了1万美元的漏洞赏金。

---

## 19. 获得Arm授权继续运营本网站

**原文标题**: Permission received from Arm to keep running this site

**原文链接**: [https://arm.jonpalmisc.com/?date=20261214](https://arm.jonpalmisc.com/?date=20261214)

本文宣布Jon的Arm指令集架构参考网站在收到下架通知后，由于社区的大力支持，作者已成功联系到Arm相关负责人并获得了继续运营该网站的许可。作者对此表示感谢并祝大家节日快乐。该网站是一个社区资源，提供Armv8-A和Armv9-A架构的文档，支持快速搜索指令或系统寄存器，并包含完整指令和寄存器列表。

---

## 20. 别尔猜想已被证明

**原文标题**: Beal's Conjecture Solved [pdf]

**原文链接**: [https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf)

本文档包含了一篇关于“别尔猜想已解决”的学术论文。别尔猜想是数论中的一个著名未解问题，涉及丢番图方程中幂的和。该论文通过提供详细的数学证明，探讨并解决了这一长期困扰数学界的难题。文件大小约为669KB，包含完整的论证过程与核心推导。

---

## 21. 相对论环形世界：从科幻到物理现实

**原文标题**: Relativistic Ringworlds (2019)

**原文链接**: [https://oikofuge.com/relativistic-ringworlds/](https://oikofuge.com/relativistic-ringworlds/)

本文探讨了史蒂芬·巴克在小说中提出的“相对论环形世界”概念。环形世界是巨大的旋转太空栖息地，当其半径达到一光年且边缘速度接近光速时，会产生强烈的相对论时间膨胀效应，使居民能够前往遥远的未来。然而，物理分析表明，在这种极端的旋转速度下，内部居民将承受毁灭性的离心过载。若要实现时间膨胀而不被压碎，环形世界的半径必须扩大到可观测宇宙的数倍，这在现实物理中几乎是不可能的。

---

## 22. Alpöge-Anonymous-Claude Lean 形式化证明的验证

**原文标题**: Verification of the Alpöge–Anonymous–Claude Lean Proofs

**原文链接**: [https://math.mit.edu/~drew/alpoge-anon-claude/index.html](https://math.mit.edu/~drew/alpoge-anon-claude/index.html)

本文介绍了对 2026 年 12 月 12 日收到的 15 个 Lean 项目的独立验证结果。这些项目包含超 10 万个模块和 1450 万行代码，旨在对 12 月 7 日发布的 41 个数学命题（涵盖 abc 猜想、黎曼假设等）进行形式化证明。经安德鲁·萨瑟兰使用 Claude Code 及多个独立验证器检查，全部 41 个命题均通过验证，证明仅依赖 Lean 的三大标准公理且被核心程序接受。部分验证器在特定目标上达到了自身限制但未产生拒绝。本验证仅确认 Lean 接受了这些证明，至于命题本身的数学意图则不在验证范围内。

---

## 23. 美国网络安全公司Kryptos Logic为“掠奪者”间谍软件提供代码支持

**原文标题**: US cybersecurity firm Kryptos Logic provided code which powered Predator spyware

**原文链接**: [https://www.lighthousereports.com/investigation/hidden-exploits/](https://www.lighthousereports.com/investigation/hidden-exploits/)

调查显示，曾被誉为互联网拯救者的美国网络安全公司Kryptos Logic及其创始人萨利姆·内伊诺，暗中成为了高端零日漏洞黑客市场的重要供应商。该公司向臭名昭著的Intellexa财团旗下的“掠奪者”（Predator）间谍软件提供了核心攻击代码，帮助其绕过安全防护，从而助长了一场全球范围内的黑客活动。法庭文件与内部记录揭露了这一隐秘产业链的运作细节。

---

## 24. 微软 365 服务降级

**原文标题**: Service Degradation on Microsoft 365

**原文链接**: [https://status.cloud.microsoft/#2026-12-14](https://status.cloud.microsoft/#2026-12-14)

微软 365 出现服务降级状况。当前系统提示用户需要启用 JavaScript 才能正常运行此应用程序。

---

## 25. 高通下一代旗舰芯片采用类似笔记本的封装设计

**原文标题**: Qualcomm builds its next flagship phone chip like a laptop processor

**原文链接**: [https://www.notebookcheck.net/Exclusive-Qualcomm-builds-its-next-flagship-phone-chip-like-a-laptop-processor-and-that-is-concerning.1475714.0.html](https://www.notebookcheck.net/Exclusive-Qualcomm-builds-its-next-flagship-phone-chip-like-a-laptop-processor-and-that-is-concerning.1475714.0.html)

高通即将发布的SM8A75（预计命名为骁龙8 Elite Extreme Gen 7）将放弃传统的堆叠内存设计，转而采用类似笔记本处理器的板载芯片设计，将RAM移至手机主板上作为独立芯片。这一改变大幅增加了芯片占用面积，可能导致手机电池容量缩减或迫使手机厂商重新设计内部空间。分析认为，此举的主要目的是为了改善散热，使裸芯片直接贴合散热模组，但这也带来了布线难度增加、占用其他主板空间以及可能挤压电池或闪存散热等新挑战。

---

## 26. Puffin：用于补丁制作的确定的deflate重新压缩器

**原文标题**: Puffin: A deterministic deflate re-compressor (for patching purposes)

**原文链接**: [https://chromium.googlesource.com/chromium/src/third_party/puffin/](https://chromium.googlesource.com/chromium/src/third_party/puffin/)

Puffin是一个确定性的deflate重新压缩器，主要用于对deflate压缩图像（如zip、gzip等）进行高效打补丁。通过“puff”操作，它仅解压deflate流中的哈夫曼部分并保持LZ77编码结构不变，从而使bsdiff生成的补丁文件显著变小。它包含puffdiff和puffpatch两个核心工具，支持在客户端以极高效率和低内存占用确定性地生成目标文件。相比完整重新压缩，huff操作速度快约10倍。目前Puffin已在Android和Chrome OS等系统中得到应用。

---

## 27. Haiku 项目 2026 年 11 月活动与合同报告

**原文标题**: Haiku Activity and Contract Report, November 2026

**原文链接**: [https://www.haiku-os.org/blog/waddlesplash/2026-12-14-haiku_activity_contract_report_november_2026](https://www.haiku-os.org/blog/waddlesplash/2026-12-14-haiku_activity_contract_report_november_2026)

本报告涵盖了 Haiku 操作系统从 hrev60317 到 hrev60523 的开发进展。各
开发者在应用程序、命令行工具、工具包、服务器、文件系统、驱动程序以及核心底层（Libroot与内核）等方面修复了大量内存泄漏、崩溃、死锁及逻辑错误，优化了网络性能、UI渲染和电源管理，显著提升了系统的稳定性和兼容性。

---

## 28. NIH主任称“哈瓦那综合征”研究遭操纵且不道德

**原文标题**: NIH director says "Havana syndrome" research was manipulated, unethical

**原文链接**: [https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/)

美国国立卫生研究院（NIH）现任主任杰伊·巴塔查亚表示，一项关于“哈瓦那综合征”的联邦研究遭到美国情报部门的操纵，旨在淡化病情严重性，他为此向受害者道歉并宣布开展独立新调查。哈瓦那综合征最早于2016年在古巴哈瓦那被发现，表现为美国政府员工出现令人衰弱的脑损伤。巴塔查亚指出，先前的NIH研究存在强迫参与、对照组选择不当等违规和不道德干预。此前，美国会众议院情报委员会的一份报告也得出结论，指责情报机构和中情局试图掩盖和淡化这些脑损伤事件。自2016年以来，已有超过1400名与美国政府相关的人员报告受到影响。

---

## 29. 大语言模型内存计算器指南

**原文标题**: LLM Memory Calculator

**原文链接**: [https://sebastianraschka.com/llm-architecture-gallery/memory-calculator/](https://sebastianraschka.com/llm-architecture-gallery/memory-calculator/)

本文介绍了大语言模型（LLM）推理内存和GPU适配模型的计算方法。核心内容包括：1. 权重内存（计算参数量与比特数的乘积）与KV缓存内存的计算公式及GB与GiB的单位换算差异；2. 混合专家模型（MoE）和特定查表项的内存处理方式；3. 结合Qwen3等具体实例，解析批次大小、上下文长度及GQA（分组查询注意力）对KV缓存的具体影响；4. 如何根据GPU显存预算为模型评分与匹配。

---

## 30. 巴西 Nubank 将为人工智能代理提供 MCP 服务器

**原文标题**: Brazil's Nubank will provide an MCP server for AI agents

**原文链接**: [https://nu-mcp.nubank.com.br/?lang=en](https://nu-mcp.nubank.com.br/?lang=en)

巴西数字银行 Nubank 即将为人工智能代理推出 Model Context Protocol（MCP）服务器。文章通过一个具体对话示例展示了该技术在财务查询中的应用，例如用户询问十月份的主要花费时，AI 可以直接返回超市（850雷亚尔）和餐馆（420雷亚尔）的消费明细，提升用户与金融数据交互的便捷性。

---

## 31. 模拟iOS与Android的开源系统Peach

**原文标题**: Simulating iOS and Android

**原文链接**: [https://peachsim.com/why](https://peachsim.com/why)

Peach是一个纯净室iOS和Android模拟器，它通过从源码编译未修改的应用程序，并使用在
macOS、Linux、iOS及浏览器中运行的C++引擎进行渲染，从而模拟平台框架而非操作系统内核。它支持运行Swift和React Native应用，通过实现 UIKit、SwiftUI 等139个Apple框架以及支持Kotlin与Jetpack Compose的Android框架，实现了高精度的像素级还原与跨平台行为一致性。

---

## 32. Show HN: Grad 开源后训练技术栈

**原文标题**: Show HN: Grad – open-source post-training stack for developers

**原文链接**: [https://github.com/gradiated/grad](https://github.com/gradiated/grad)

Grad 是一个面向开发者的开源后训练技术栈，旨在将生产环境中的调用轨迹转化为专注特定任务的小型模型（100M 至 27B 参数）。它提供强大的 CLI、SDK 和预设训练方案（Recipes），支持监督微调（SFT）、强化学习及模型蒸馏等。相比前沿大模型，小型模型成本和延迟可降低 100 到 1000 倍，适用于模型路由、安全分类等场景。开发者可选择本地运行、Kubernetes 自建或使用云服务，支持 Python、TypeScript、Go 和 Rust 等多种语言。

---

## 33. GPUI Kit 1.0 正式发布

**原文标题**: GPUI Kit 1.0

**原文链接**: [https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0)

GPUI Kit 1.0 是首个稳定版本，其公开 API 遵循语义化版本控制。该版本将默认后端从 gpui-pre 切换为官方独立的 GPUI 0.3.0，并将
可选的 GPUI Fast 后端更新至 0.1.23。新版本引入了脚本/套接字驱动应用窗口、全字匹配搜索、表单错误状态、按钮自定义按下样式及多种语言翻译等功能，同时对组件的可访问性、布局和键盘支持进行了大量修复与优化。

---

## 34. Anthropic智能体规模化扩展的实践证据

**原文标题**: Evidence from Scaling Agents at Anthropic

**原文链接**: [https://www.anthropic.com/institute/scaling-agents](https://www.anthropic.com/institute/scaling-agents)

本文介绍了Anthropic公司内部AI智能体（Agent）规模化应用的最新进展。研究发现，智能体数量已大幅超越员工，且超七成在10个以上的团队中协作。大规模智能体团队展现出“团队扩展因子”，能显著加速AI研发、数学及科学探索等任务，并改变了内部沟通与研发模式。尽管面临沟通冗余和代码有效性等挑战，智能体已成为推动公司技术进步不可或缺的核心力量。

---

## 35. Go 语言会议演讲目录与内容概览

**原文标题**: Go talks catalog: Explore Go conference talks

**原文链接**: [https://talks.antonz.org/](https://talks.antonz.org/)

本文介绍了全球 Go 语言大会的演讲目录，涵盖了 2026 年和 2025 年多场重要会议（如 GopherCon、GoLab 等）的数百场技术演讲。内容广泛涉及性能优化、人工智能与机器学习（AI/ML）、并发编程、编译器、运行时、架构设计、安全性以及 Web 开发等多个核心主题，为开发者提供了丰富的 Go 语言前沿技术、最佳实践与案例分享。

---

## 36. 算法工资实验正破坏护理行业

**原文标题**: Algorithmic wage experiments destabilize nursing

**原文链接**: [https://ainowinstitute.org/publications/research/same-gig-different-pay](https://ainowinstitute.org/publications/research/same-gig-different-pay)

本文研究发现，美国大型零工护理公司Clipboard Health利用算法、逆向拍卖、保留工资和游戏化手段，针对同一设施、同一时间的同一护理班次向医护人员提供不同的工资。这种做法导致工资不透明、不可预测，迫使工人互相竞标压价，对医疗护理质量和美国占劳动力市场15%的医疗健康行业造成了严重的不稳定影响。

---

## 37. 可编程流保护：用经过验证的C语言过滤自定义UDP流量

**原文标题**: Programmable Flow Protection: Filtering custom UDP traffic with verified C

**原文链接**: [https://blog.cloudflare.com/programmable-flow-protection-ga/](https://blog.cloudflare.com/programmable-flow-protection-ga/)

Cloudflare现已全面推出可编程流保护（PFP）功能，允许Magic Transit客户使用C语言编写自定义逻辑，在网络边缘直接对UDP流量进行逐包验证和过滤。该服务将代码编译为eBPF并在用户空间安全运行，有效解决了游戏、媒体流和QUIC等自定义协议难以防范DDoS攻击的痛点。文章介绍了开源验证器、PCAP调试端点及各协议的示例程序，测试表明96%的执行耗时小于32微秒，对延迟影响微乎其微。

---

## 38. 360-JEPA：潜空间预测即是全部

**原文标题**: 360-JEPA: Latent Prediction Is All You Need (2026)

**原文链接**: [https://deepcybo-physai.github.io/360-JEPA/](https://deepcybo-physai.github.io/360-JEPA/)

本文介绍了360-JEPA（2026），这是一个专注于全景图像理解、球面鲁棒性、全景图像恢复以及全景几何学的高级视觉模型。通过交互式360度探索器，该模型支持语义分割、深度估计、表面法线估计、目标检测、实例分割、人体姿态估计等多项视觉任务，在去雨、去雾、去噪等全景图像恢复和球面旋转鲁棒性方面展现出优异性能。

---

## 39. 越战老兵接触橙剂与骨髓增生异常综合征风险增加相关

**原文标题**: Agent Orange associated with higher myelodysplastic syndromes in Vietnam vets

**原文链接**: [https://news.med.miami.edu/agent-orange-exposure-higher-risk-myelodysplastic-syndromes-vietnam-veterans/](https://news.med.miami.edu/agent-orange-exposure-higher-risk-myelodysplastic-syndromes-vietnam-veterans/)

迈阿密大学米勒医学院西尔维斯特综合癌症中心等机构的研究人员分析了超30万名越战老兵的数据，发现接触橙剂与患骨髓增生异常综合征（MDS）的几率增加约30%相关。在调整人口统计学因素和吸烟史后，这一关联依然显著；其中曾在海军陆战队服役的老兵患病几率比陆军更高。该研究进一步证实了橙剂的长期健康影响。

---

## 40. Luciferin：高性能的PC、电视与游戏主机环境光系统

**原文标题**: Show HN: Luciferin, high-performance ambient lighting for PCs, TVs and consoles

**原文链接**: [https://github.com/sblantipodi/firefly_luciferin](https://github.com/sblantipodi/firefly_luciferin)

Luciferin是一款高性能的环境光同步系统，能将屏幕色彩延伸至墙面，带来沉浸式观影和游戏体验。系统分为负责抓屏与色彩计算的Firefly和运行在LED控制器上的Glow Worm。它支持硬件加速、HDR转SDR色调映射、多显示器、卫星灯扩展，以及通过Wi-Fi、以太网或USB实现超低延迟。此外，它还支持网页端固件安装、Matter智能家居集成及AI助手语音控制。

---

## 41. 关于国际象棋变体Chmess的高阶真理

**原文标题**: Higher-order truths about chmess (2006)

**原文链接**: [https://www.researchgate.net/publication/225950069_Higher-Order_Truths_About_Chmess](https://www.researchgate.net/publication/225950069_Higher-Order_Truths_About_Chmess)

无法访问文章链接。

---

## 42. 蚁群模拟

**原文标题**: Ant Colony Simulation

**原文链接**: [https://antcolonysimulation.com/](https://antcolonysimulation.com/)

本文介绍了蚁群模拟的概念及其运作机制。蚁群模拟是一种受自然界蚂蚁觅食行为启发的计算模型，主要用于研究复杂系统的集体行为。通过模拟单只蚂蚁释放信息素和寻找最短路径的简单规则，系统能够展现出高度复杂的群体智慧。这种模拟方法在计算机科学、运筹学及人工智能领域有着广泛的应用，特别适用于解决旅行商问题等复杂的优化和路径规划难题。

---

## 43. GitHub Sponsors 仍未向开源开发者支付数千美元

**原文标题**: GitHub Sponsors is still not paying thousands of dollars to open source devs

**原文链接**: [https://tadhglewis.dev/github-sponsors-not-paid/](https://tadhglewis.dev/github-sponsors-not-paid/)

开源开发者 Tadhg Lewis 指责 GitHub Sponsors 存在严重漏洞，导致许多开发者的资助金被扣留数月甚至数年，金额高达数千澳元。尽管此前因“1000美元赞助被扣1000美元手续费”的丑闻引发关注并得到修复，但名为 #180328 等多个长期存在的支付故障仍未解决。作者通过调查发现至少有13名开发者受到影响，支持工单遭到忽视，多名 GitHub 员工也未予回应。作者要求 GitHub 立即补发款项、修复根本原因、公开事故报告，并解释违反服务条款的原因。

---

## 44. 科技行业正在抛弃五十年的软件工程智慧

**原文标题**: The tech industry is discarding fifty years of software engineering wisdom

**原文链接**: [https://slissner.com/posts/has-the-tech-industry-just-gone-mad/](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/)

当前科技行业正盲目利用大语言模型追求代码产出速度，放弃了过去五十年积累的技术债务控制、团队知识积累及质量优先等软件工程核心原则。许多企业滥用AI工具制造大量缺乏质量与人工智慧的平庸代码，导致系统熵增、技术混乱和隐患激增。这种目光短浅的做法不仅是对资源的极大浪费，更违背了软件工程追求卓越的本质，未来需要付出巨大的精力和资金代价来清理。

---

## 45. 每天品尝50种奶酪的男子

**原文标题**: A man who tastes 50 types of cheese a day

**原文链接**: [https://www.bbc.com/news/articles/ckvg2zlezq97o](https://www.bbc.com/news/articles/ckvg2zlezq97o)

36岁的马特·福代来自英国约克，他将对美食的热爱变成了一份职业，目前在阿斯达公司担任产品开发经理。他的工作是走遍英国和欧洲寻找新的奶酪品种，工作内容包括每天品尝多达50种奶酪。为了避免吃得太饱，他在品尝时会使用吐杯并用水果来清洁味蕾。尽管每天的工作都与奶酪为伴，他对奶酪的热爱依然不减，并表示圣诞节时也一定会享用奶酪拼盘。

---

## 46. 人工智能如何影响哈佛的数学55课程

**原文标题**: How AI is impacting Math 55 at Harvard

**原文链接**: [https://www.wsj.com/tech/ai/harvard-math-class-ai-future-34aa87fa](https://www.wsj.com/tech/ai/harvard-math-class-ai-future-34aa87fa)

无法访问文章链接。

---

## 47. 致国会：反对对开源AI模型进行身份验证

**原文标题**: Tell Congress: No ID Checks for Open Models

**原文链接**: [https://osaidefense.org/campaigns/stop-the-trace-act/](https://osaidefense.org/campaigns/stop-the-trace-act/)

美国众议员于2026年12月9日提出了H.R. 11301号法案（即《TRACE法案》），该法案要求用户在下载特定开源AI模型前提供个人详细信息，上传者则需提供政府身份证件。该规定不仅涵盖受关注外国实体的模型，还波及由其衍生或经美国开发者微调的版本。OSAI Defense认为，此举将损害开源研究、学生和小型社区的利益。文章呼吁公众联系美国国会议员，反对该法案按现有形式通过，主张将监管重点放在有害行为上，而非针对下载和分享模型的普通用户。

---

## 48. Google Antigravity CLI 存在严重磁盘

**原文标题**: Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log

**原文链接**: [https://github.com/google-antigravity/antigravity-cli/issues/1641](https://github.com/google-antigravity/antigravity-cli/issues/1641)

Google Antigravity CLI（agy）在运行后台任务时，每当有新输出产生，就会截断并完整重写整个任务日志文件（而不是追加写入），导致严重的磁盘写入放大问题。多位用户在 Linux、macOS 和 Windows 系统上测试证实，几兆字节的日志会产生数百 GB 的物理磁盘写入，对 SSD 固态硬盘造成不必要的磨损。社区强烈呼吁改为追加写入模式，并增加日志大小限制。

---

## 49. 强迫人们建立模型

**原文标题**: Force People to Form Models

**原文链接**: [https://bugsingrass.substack.com/p/some-things-i-noticed-taing](https://bugsingrass.substack.com/p/some-things-i-noticed-taing)

这篇文章探讨了在教学、沟通和管理中“强迫人们建立模型”的重要性。作者指出，直接给出答案往往无法让人
真正理解复杂的概念或系统，只有通过引导或强制对方亲自动手构建心智模型、框架或假设，才能促使其进行深度思考，实现真正的学习和认知升级。这种方法虽然在短期内会带来阻力，但从长远来看，对于培养解决问题的能力和促进有效沟通至关重要。

---

## 50. DeepSeek V4.1 Flash 1214 使用体验与评测

**原文标题**: DeepSeek v4.1 Flash 1214 after an hour of use

**原文链接**: [https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)

DeepSeek V4.1 Flash 1214 是 DeepSeek 于 2
026 年 12 月 14 日发布的针对编码代理和计算机操作的更新模型。它支持并行调用工具，可在更少轮次内收集独立任务结果，在多步编码和终端任务中比旧版本完成时间更短。文章列出了该模型在 OpenRouter 上的各大托管服务商定价、延迟、吞吐量、缓存命中率及各项基准测试表现。

---

## 51. 荷兰颠覆性创新机构公开招募项目总监

**原文标题**: Open Call: €10-€60M Program for Tech and Science Entrepreneurs

**原文链接**: [https://nadi.nl/open-call/](https://nadi.nl/open-call/)

荷兰国家颠覆性创新局（NADI）发布公开征集令，寻找十位具创业精神的科技领袖，设计预算达1000万至6000欧元的ARPA模式突破性创新项目。申请将于2027年1月5日开放。入选者将参与为期十五周的“Big if True”孵化项目，在前ARPA领导者的指导下将提案转化为行动方案。最终获资助的项目总监将全职或80%时间加入NADI，负责引领欧洲未来关键领域的科技突破与产业发展。申请截止日期为2月16日。

---

## 52. TextMate官网已失效

**原文标题**: TextMate Homepage Is Dead

**原文链接**: [https://macromates.com](https://macromates.com)

无法访问文章链接。

---

## 53. 不使用神经网络生成图像：概率方法

**原文标题**: Generating Images Without Neural Networks: A Probabilistic Approach

**原文链接**: [https://medium.com/@sofiane.beloucif.contact/generating-images-without-neural-networks-a-probabilistic-approach-3a4ed5771a69](https://medium.com/@sofiane.beloucif.contact/generating-images-without-neural-networks-a-probabilistic-approach-3a4ed5771a69)

无法访问文章链接。

---

## 54. 甲骨文 Virtual

**原文标题**: It looks like Oracle VirtualBox is dead and abandoned

**原文链接**: [https://twitter.com/lundukejournal/status/2132701120803786964](https://twitter.com/lundukejournal/status/2132701120803786964)

根据 Lunduke Journal 的报道，甲骨文旗下的虚拟机软件 VirtualBox 可能已经死亡并被放弃。主要迹象包括：有多份报告称甲骨文解雇了整个开发团队；代码提交量已降至零；并且至少有一份报告指出，此前的开发者已无法再更新官方的 VirtualBox 代码仓库。

---

## 55. 重新评估我们如何使用WebAssembly

**原文标题**: Recalculating How We Use WebAssembly

**原文链接**: [https://sarah.dev/blog/recalculating-how-we-use-webassembly/](https://sarah.dev/blog/recalculating-how-we-use-webassembly/)

人工智能的发展改变了WebAssembly（WASM）的使用逻辑，降低了开发门槛，凸显了其在快速、可移植沙箱方面的价值。WASM不仅限于浏览器性能优化，其跨平台便携性和微秒级的无状态冷启动能力，正在服务器端和无服务器计算中展现巨大潜力。随着WASM 3.0及WASI 0.3的发布，组件模型进一步完善。尽管线性内存漏洞和运行时安全仍需防范，但WASM默认的基于能力的隔离机制及形式化验证的可行性，使其在插件系统、边缘计算和AI代理代码沙箱等场景中重新焕发吸引力，值得团队重新审视。

---

## 56. 沃特猜想是错误的

**原文标题**: Vaught's Conjecture Is False

**原文链接**: [https://hexagonmath.org/2612.01919v1](https://hexagonmath.org/2612.01919v1)

本文证明了无穷逻辑中沃特猜想的反例可以转化为初等一阶逻辑中的反例。通过应用阿克曼、弗里尔和奈特在无穷逻辑中的反例，我们得出沃特猜想在一阶逻辑中是不成立的结论。该论证主要由人工智能生成，并提供了相应的形式化证明。作者计划近期撰写更具可读性的版本。

---

## 57. 开源 486 处理器

**原文标题**: Open 486

**原文链接**: [https://open486.com/](https://open486.com/)

本文介绍了 Open 486 项目，该项目拥有自主研发的内核，能够运行 486 指令集，并内置了 x87 浮点运算单元，运行频率达到 90 兆赫兹（MHz）。

---

## 58. 3M 开源模型及其内部揭秘

**原文标题**: 3M open-weight models, and what's inside one

**原文链接**: [https://ngrok.com/blog/open-weight-models](https://ngrok.com/blog/open-weight-models)

本文介绍了开源权重模型（open-weight models）的概念及其与闭源模型的区别，并探讨了它们在Hugging Face平台上的指数级增长。文章深入解析了开源模型的内部运作原理，解释了权重（weights）的本质——即海量的小数，它们通过数学乘加运算来处理文本并生成回答。此外，作者以GLM 5.3模型为例，剖析了模型文件的存储结构、参数量对内存的需求，以及采用safetensors格式保障安全的原因。

---

## 59. 通过HID实现小于1毫秒延迟的硬件在环（HIL）

**原文标题**: HIL through HID with sub 1ms latency

**原文链接**: [https://fpvsim.com/how-tos/betaflight-hil](https://fpvsim.com/how-tos/betaflight-hil)

本文介绍了配置电路板进行硬件在环测试的准备步骤。首先使用USB数据线连接电路板，随后在Betaflight应用软件的命令行界面（
CLI）中依次运行特定命令以保存固件版本、配置差异及所有输出信息。同时，强调必须记录原始固件版本、电路板名称和制造商ID，并备份原厂固件或自定义构建选项，以防止因相似型号但引脚分配不同而导致的问题。

---

## 60. 用 Claude 制作专属手机小组件

**原文标题**: Make your own phone widgets with Claude

**原文链接**: [https://claude.com/resources/articles/make-widgets](https://claude.com/resources/articles/make-widgets)

你可以通过 Claude 轻松创建个性化手机主屏幕小组件，随时查看会议纪要、上线倒计时、店铺订单或匹克球记分牌等内容。只需告诉 Claude 你的需求和外观样式，它便能连接相关应用获取信息。小组件在应用关闭时也会自动更新，支持 Android 和 iOS 系统。当前该功能处于测试阶段，制作和刷新小组件会消耗账户的使用额度。更新 Claude 应用后即可开始体验。

---

## 61. 通过网络摄像头数据二极管连接的离线计算机

**原文标题**: An offline computer fed through a webcam data diode

**原文链接**: [https://dataswamp.org/~solene/2026-12-09-offline-computer-data-diode.html](https://dataswamp.org/~solene/2026-12-09-offline-computer-data-diode.html)

本文记录了一个将离线计算机通过物理数据二极管（网络摄像头与屏幕动画彩色码）单向传输数据的趣味实验。作者利用libcimbar程序实现了约30 kB/s的传输速度，并探讨了无网环境下的系统管理、数据分发（如容器和deb包）及优化脚本。虽然该项目实际用途有限且耗时费力，但作者在实践中收获了丰富的技术经验。

---

## 62. 外交官是如何看世界的

**原文标题**: How Diplomats See the World

**原文链接**: [https://asteriskmag.com/issues/15/how-diplomats-see-the-world](https://asteriskmag.com/issues/15/how-diplomats-see-the-world)

本文探讨了美国外交官与国家安全官僚机构的工作文化与思维方式。与追求公众关注、戏剧性或推动特定变革的记者和倡导者不同，外交官致力于构建无聊但准确的世界模型，通过持续收集细微、客观的数据提供局势更新。文章指出，外交官通过严格且匿名的选拔机制、轮岗制度以及身处海外的距离感，培养出客观、拥抱复杂性并注重真相的思维习惯，从而在复杂的国际环境中保持对真实情况的精确把握。

---

## 63. 科赫雪花的 O(N) 隐式表示法

**原文标题**: An O(N) implicit representation for the Koch Snowflake

**原文链接**: [https://www.mattkeeter.com/blog/2026-11-23-snowflake/](https://www.mattkeeter.com/blog/2026-11-23-snowflake/)

本文探讨了如何以 O(N) 的线性复杂度生成科赫雪花分形。作者最初尝试使用域重复技术，但发现会导致元素数量呈指数级增长。通过引入六边形变换和模运算，实现了无限平铺的三角形结构。随后，利用距离场的膨胀与裁剪技术消除了多余的三角形。最后，借鉴反射折叠操作优化了距离场，成功构建出梯度均匀且高效的科赫雪花隐式模型。

---

## 64. 多返回值免装箱：一种独特的性能优化方法

**原文标题**: Multiple Return Values, Without Boxing

**原文链接**: [https://jnkr.tech/blog/unboxed-multiple-returns](https://jnkr.tech/blog/unboxed-multiple-returns)

本文介绍了一种在不支持直接返回多值的语言中，通过延续传递风格（CPS）避免对象装箱的性能优化技巧。以 TypeScript 的 `unfold` 函数为例，传统做法会在每次迭代中创建临时对象导致垃圾回收开销，而新方法允许传入函数直接更新局部状态，复用闭包中的函数代替堆分配的数据结构。基准测试表明，该技术能显著提升运行速度并减少性能波动。尽管适用场景有限且依赖高阶多态等语言特性，但它展示了函数式编程技巧在提升运行时性能方面的潜力。

---

## 65. Cloudflare 宣布与领先人工智能公司达成 86 亿美元协议

**原文标题**: Cloudflare Announces $8.6B Agreement with Leading AI Company

**原文链接**: [https://www.cloudflare.com/press/press-releases/2026/cloudflare-announces-86-billion-agreement-with-leading-ai-company/](https://www.cloudflare.com/press/press-releases/2026/cloudflare-announces-86-billion-agreement-with-leading-ai-company/)

Cloudflare 宣布与一家美国领先的人工智能公司签署了一项为期七年、总额超过 86 亿美元的重大协议。该协议包括 79 亿美元的 CPU 计算基础设施合同以及价值超过 7.5 亿美元的云服务资金池协议。Cloudflare 旨在凭借其全球基础设施和独特的 CPU 效率优势，为未来爆发的 AI 智能体工作流提供大规模支持。公司预计将在 2027 年底前完成全部部署，并更新了 2026 年第四季度及全年的财务业绩预期。

---

## 66. macOS 27.3 新无障碍权限将破坏许多桌面应用

**原文标题**: macOS 27.3's New Accessibility Permission Will Break Many Desktop Apps

**原文链接**: [https://www.recall.ai/blog/ax-app-access](https://www.recall.ai/blog/ax-app-access)

苹果在 macOS 27.3 中引入了全新的“范围限定权限”模型，改变了辅助功能（Accessibility API）的授权方式。新机制要求用户逐个授权应用程序去访问其他应用的界面，这导致窗口管理器、AI 代理和桌面会议录制等依赖广泛访问权限的应用受到严重冲击。尽管此举增强了用户控制，但它缺乏只读权限选项、对目标应用的访问粒度过于粗糙、未考虑嵌套应用包的复杂性，且让配置过程变得异常繁琐，迫使普通用户面对复杂的系统警告。

---

## 67. 当Lisp与C孕育出超级结晶：x2c语言

**原文标题**: If Lisp and C made a super-baby

**原文链接**: [https://x2c-lang.dev/](https://x2c-lang.dev/)

x2c是一个兼具Lisp动态特性与C语言高性能的奇特编程语言。它作为C的超集编译为C，在保持原生表现力和生态兼容的同时，支持静态/动态、可变/不可变等多种模式自由切换。x2c引入了统一的Var类型、符号（Symbol）、丰富的字面量集合（列表、数组、映射）、自动内存管理以及类和协议机制，旨在帮助程序员更自然地思考与编码。

---

## 68. NT 4 的降临：复古环境下的编程挑战

**原文标题**: Advent of NT4

**原文链接**: [https://movq.de/blog/postings/2026-12-12/0/POSTING-en.html](https://movq.de/blog/postings/2026-12-12/0/POSTING-en.html)

本文记录了作者在 2026 年使用一台 1997 年产、拥有 64MB 内存的奔腾 133 电脑，搭载 Windows NT 4 操作系统与 Java 1.3.1 完成 Advent of Code 编程挑战的经历。作者分享了 NT 4 系统的安装、与 Linux 的数据交互、开发环境（如早期 gVim）的配置，以及在复古硬件上运行和优化各天数算法谜题的幕后故事与心得。

---

## 69. Rails-formal：Ruby on Rails 并发设计 TLA+ 模型

**原文标题**: Rails-formal: TLA+ models of concurrent designs in Ruby on Rails

**原文链接**: [https://github.com/rafaelfranca/rails-formal](https://github.com/rafaelfranca/rails-formal)

本项目是一个实验性项目，利用 TLA+ 模型检查器 TLC 对 Ruby on Rails 中的并发设计进行形式化建模。模型不描述 Ruby 代码本身，而是通过动作映射和 Ruby 测试与真实代码保持一致。每个模型都锁定特定的 Rails 提交，并包含详细的 README、Mermaid 图表、已修复和未修复的问题列表。用户可以通过运行 bin/check 执行模型检查，通过 bin/trace 查看轨迹，并使用配套的 Ruby 测试在真实 Rails 代码或特定提交上验证发现的并发问题。

---

## 70. 蒙大ana州发现海伦·凯勒的手写新便条

**原文标题**: New written message from Helen Keller found in Montana

**原文链接**: [https://www.ktvq.com/news/jaw-dropping-message-from-helen-keller-among-findings-at-roundup-library](https://www.ktvq.com/news/jaw-dropping-message-from-helen-keller-among-findings-at-roundup-library)

美国蒙大拿州朗道普社区图书馆的图书管理员戴夫·威廉姆斯在清理后方储藏室时，在一本海伦·凯勒的自传《我的一生》中意外发现了一张写于1919年9月23日的手写便条，经德克萨斯州专家通过照片验证属实。此外，威廉姆斯在清理过程中还陆续发现了1952年版《夏洛特的网》第一版、前总统林登·B·约翰逊的签名书、1867年的美国探险记录以及1865年林肯纪念堂的原版出版物等珍贵历史文献。目前，校方和图书馆正计划将这些历史藏品向公众展示。

---

## 71. Bild AI 正在招聘创始产品工程师

**原文标题**: Bild AI (YC W25) Is Hiring Founding Product Engineers

**原文链接**: [https://jobs.ashbyhq.com/bild-ai/f147abf8-7548-46e4-bf0f-5873fdf16036](https://jobs.ashbyhq.com/bild-ai/f147abf8-7548-46e4-bf0f-5873fdf16036)

Bild AI（YC W25批次）正在招聘创始产品工程师。该职位需要候选人具备优秀的软件开发能力，参与核心产品的构建与迭代。由于网站需要启用JavaScript才能正常运行，感兴趣的求职者可以通过其官方渠道了解更多职位详情并投递简历。

---

## 72. 我将离开Canonical并计划在纳米比亚支持开源软件

**原文标题**: I’m leaving Canonical and planning to support open source software in Namibia

**原文链接**: [https://vurt.org/articles/leaving-canonical/](https://vurt.org/articles/leaving-canonical/)

作者宣布将于2026年12月31日离开效力五年半的Canonical公司。回顾过去，他分享了自己从面试到领导文档团队的难忘经历，自豪于团队规模的扩大及文档在公司工程文化中地位的提升，并高度赞赏了Canonical对开源软件的坚守。展望2027年，他计划将全身心投入纳米比亚的开源软件事业，通过与当地学校、企业和政府合作创造实际价值，并期待未来有机会重返Canonical。

---

## 73. Radio ga ga推出融合实体表盘与墨水屏的AI音频设备

**原文标题**: Radio ga ga replaces screens with analog dials and e-ink display for AI audio

**原文链接**: [https://www.designboom.com/technology/radio-ga-ga-smartphone-screens-analog-dials-e-ink-display-ai-audio/](https://www.designboom.com/technology/radio-ga-ga-smartphone-screens-analog-dials-e-ink-display-ai-audio/)

本文介绍了一款名为Radio ga ga的新型AI音频设备，它摒弃了传统的屏幕，转而采用复古的模拟表盘和电子墨水屏设计。这种设计将现代人工智能音频技术与经典复古美学相结合，为用户带来独特的交互体验。同时，文章还提及了一款带有调侃性质的“architects are assholes”个性马克杯产品。

---

## 74. Gravity Linux发布，支持M4 Mac与Vulkan 1.4

**原文标题**: Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release

**原文链接**: [https://gravitylinux.org/blog/m4-release/](https://gravitylinux.org/blog/m4-release/)

Gravity Linux发布了针对所有M4系列Mac及MacBook Neo的Alpha版本，带来了多桌面环境支持、通过USB-C连接外接显示器及全新的音频栈和图形安装程序。新版本通过GPU驱动更新实现了对Vulkan 1.4和AAA游戏的支持，例如M4 Mac mini可流畅运行《艾尔登法环》。同时，文章透露M5系列设备的支持即将到来，并介绍了技术挑战、音频架构升级以及未来对M5和M6芯片支持的规划。

---

## 75. 《时代》CEO在阿莫迪被评为年度人物前投资了Anthropic

**原文标题**: TIME's CEO Invested in Anthropic Before Amodei Named "Person of the Year"

**原文链接**: [https://www.gadgetreview.com/times-ceo-reportedly-invested-in-anthropic-before-naming-amodei-person-of-the-year-author-received-grant](https://www.gadgetreview.com/times-ceo-reportedly-invested-in-anthropic-before-naming-amodei-person-of-the-year-author-received-grant)

《时代》周刊将Anthropic首席执行官达里奥·阿莫迪评为2026年年度人物，但报道此事的记者曾接受与Anthropic利益相关的“塔贝尔中心”资助，且《时代》老板Marc Benioff旗下基金也曾投资Anthropic。文章指出，相关报道未披露这些密集的资金与人脉联系，引发了对媒体独立性和透明度的质疑，呼吁新闻机构在报道AI高管时强制披露潜在的资助关系
。

---

## 76. 索迪六球体

**原文标题**: Soddy's Hexlet

**原文链接**: [https://www.futilitycloset.com/2026/11/23/soddys-hexlet/](https://www.futilitycloset.com/2026/11/23/soddys-hexlet/)

本文介绍了数学中的“索迪六球体”现象。当两个切触的球被第三个大球包围时，在其间连续加入彼此相切的新球，最终总是会形成恰好六个球组成的“项链”。英国放射化学家弗雷德里克·索迪于1937年重新发现了这一性质（日本数学家早在1822年已知晓），并为其创作了一首诗歌。文章展示了该几何现象的奇妙规律及其背后的数学原理。

---

## 77. 密码算法是如何被破解的——以MD4和MD5为例

**原文标题**: How do cryptographic algorithms get broken? – Lessons from MD4 and MD5

**原文链接**: [https://0xkrt26.github.io/math_behind_security/2026/12/10/md4-md5.html](https://0xkrt26.github.io/math_behind_security/2026/12/10/md4-md5.html)

本文以MD4和MD5哈希函数为例，探讨了密码算法被破解的深层原因。MD4由罗纳德·里维斯特于1990年创建，由于结构漏洞，攻击者可通过寻找内部准碰撞和模$2^{32}$差分攻击将其破解。为了提高安全性，里维斯特推出了增加了轮数、改变逻辑函数及引入“袖手旁观数”的MD5。尽管MD5结构更复杂，但最终仍被中国密码学家王小云通过差分路径成功破解。文章指出，算法被破解通常有两种情况：一是硬件进步使暴力破解成为可能，二是数学原理或算法本身被攻破。这也
为评估人工智能未来对密码学的威胁提供了重要参考。

---

## 78. 大模型时代的Go语言贡献

**原文标题**: Go Contributions in the LLM Era

**原文链接**: [https://go.dev/blog/llm-era](https://go.dev/blog/llm-era)

随着生成式AI和大型语言模型（LLM）的普及，Go开源项目收到的贡献数量激增，但质量参差不齐，给维护人员带来了沉重的审查负担。为此，Go官方发布了新的贡献规范：要求贡献者必须对提交的代码、文档及错误报告进行自我审查并完全理解，能够解释每一行代码；禁止将AI工具列为共同作者；CL描述需包含手写的精炼总结。若贡献不符合预期，维护者可能会直接关闭。此举旨在平衡AI工具带来的效率与长期的代码可维护性。

---

## 79. 开源权重模型是制衡市场领头羊的重要力量

**原文标题**: Open-weight models are a powerful check on market leaders

**原文链接**: [https://www.washingtonpost.com/opinions/2026/12/14/open-weight-ai-models-are-essential-competition-innovation/](https://www.washingtonpost.com/opinions/2026/12/14/open-weight-ai-models-are-essential-competition-innovation/)

这篇文章探讨了开源权重人工智能模型在科技市场中的关键作用。作者认为，开源模型不仅能够促进技术创新，还能为中小企业和开发者提供公平竞争的环境，有效防止少数科技巨头对人工智能市场的垄断和过度控制，是维持市场健康竞争和多元化发展的必要保障。

---

## 80. 展示 HN：一款用镜子和传送门引导激光的逻辑益智游戏

**原文标题**: Show HN: A logic puzzle game where you guide lasers with mirrors and portals

**原文链接**: [https://lasergrid.app/?from=rd-hn2](https://lasergrid.app/?from=rd-hn2)

Laser Grid 是一款免费的浏览器激光益智游戏，玩家通过旋转镜子引导光线击中所有水晶。游戏包含多个章节、成就、金币奖励、皮肤商店、提示与通关方案。支持保存进度链接、音效、触觉反馈及自定义外观。玩家可随时重玩、查看统计数据或提供反馈，在移动设备上还可添加到主屏幕体验。

---

## 81. 德语，有人想学吗？（2006）

**原文标题**: German, Anyone? (2006)

**原文链接**: [https://www.science.org/content/blog-post/german-anyone](https://www.science.org/content/blog-post/german-anyone)

这篇文章探讨了在科学研究领域学习德语的重要性。作者指出，尽管英语已成为现代科学界的通用语言，但历史上德语曾是科学交流的重要语言，许多经典的科学文献都是用德语发表的。对于从事特定领域研究的学者来说，掌握德语依然能够为阅读原始文献和开展学术交流提供独特的优势。

---

## 82. 写给普通人的密码学入门指南

**原文标题**: Cryptography for normies – A brief primer on keys, tactics, and threats

**原文链接**: [https://www.theverge.com/tech/1053594/explainer-cryptography-terms-elliptic-curve-post-quantum-ai](https://www.theverge.com/tech/1053594/explainer-cryptography-terms-elliptic-curve-post-quantum-ai)

本文介绍了密码学的基本概念与威胁。密码学分为对称加密（如AES）和非
对称加密（如RSA、椭圆曲线密码ECC）。近期人工智能技术在部分加密算法中发现弱点引发关注，但专家指出，这并不构成即时、广泛的威胁。目前行业正加速向抗量子密码学过渡。普通用户只需保持浏览器和操作系统更新，而开发者和研究人员则需了解所用标准的名称，以便及时应对潜在风险。

---

## 83. 1994年在90兆赫奔腾电脑上实现30帧摄影VR

**原文标题**: Photographic VR at 30 FPS on a 90 MHz Pentium in 1994

**原文链接**: [https://colo.to/vtv.html](https://colo.to/vtv.html)

本文讲述了1993至1995年间，作者团队
开发VTV（虚拟电视）系统的历史。通过采用创新的定点双二次纹理映射技术，他们克服了当时个人电脑硬件性能的限制，在90 MHz的奔腾笔记本上实现了以每秒30帧流畅浏览预录制鱼眼全景照片和视频。该技术早于苹果的QuickTime VR，并启发了后来的全景视频和街景技术。文章还记录了团队尝试商业化VTV Toolkit及与微软等公司交涉的经历。

---

## 84. Show HN：Pomar —— 小型、快速编译的系统编程语言

**原文标题**: Show HN: Pomar – Small, fast compiling, system programming language

**原文链接**: [https://bbodi.github.io/pomarlang/](https://bbodi.github.io/pomarlang/)

Pomar 是一门小型且编译极快的系统编程语言。它拥有单二进制文件的 C99 编译器，采用扁平的 16 字节 AST 节点、每函数单次检查遍历，并通过 tinygen 实现并行的原生代码生成。该语言无借用检查求解器，也不依赖 LLVM，在处理 5万行代码时峰值内存消耗不到 50 MB，非常适合编辑器和 AI 代理并行构建。

---

## 85. 甲骨文虚拟机软件 VirtualBox 或迎终点

**原文标题**: End of the Road for Oracle VirtualBox

**原文链接**: [https://www.phoronix.com/news/Oracle-VirtualBox-Apparent-End](https://www.phoronix.com/news/Oracle-VirtualBox-Apparent-End)

知名开源虚拟化软件 Oracle VirtualBox 似乎正走向终结。近期迹象表明，甲骨文公司可能已经解雇了整个 VirtualBox 开发团队，多位核心开发者已于近期离职，包括效力长达 24 年的架构师 Knut St. Osmundsen。同时，该项目的 Git 代码活跃度自 9 月底以来骤降，仅剩基础维护。尽管甲骨文尚未发布正式的停用公告，但种种迹象表明这款昔日热门的开源项目前景黯淡，可能面临被彻底放弃或仅转入长期维护的状态。

---

## 86. 在RTF文档中使用元数据

**原文标题**: Using Metadata in RTF

**原文链接**: [https://eclecticlight.co/2026/12/12/using-metadata-in-rtf/](https://eclecticlight.co/2026/12/12/using-metadata-in-rtf/)

当无法依赖iCloud云盘共享扩展属性中的元数据时，将元数据嵌入RTF文档数据是最佳方案。macOS中的Cocoa文本引擎支持将元数据字典写入RTF源文件，随文档一起保留。但许多不支持元数据编辑的RTF编辑器会在保存时抹去这些数据。目前支持完整的应用主要是TextEdit。通过规范使用作者、注释、关键词、公司、主题和标题等特定字段，配合Spotlight索引和访达，能有效实现元数据的跨平台共享与检索。

---

## 87. 连续用餐者官方规则

**原文标题**: Serial Diners Official Rules

**原文链接**: [https://probability.ca/diners/rules.html](https://probability.ca/diners/rules.html)

连续用餐者是一个成立于1989年的团体，旨在按字母顺序每周打卡多伦多黄页上的每一家餐馆。主要规则包括：每周五晚上6点在指定餐馆聚会；遇餐馆太贵、关闭、无座位等特殊情况，可前往“哈维餐厅”替代；按字母顺序进行，不重复、不补漏；连锁店仅去第一个符合条件的地址；2012年后对交通不便的远郊餐馆有特定豁免；每年7月更换新黄页并顺延进度。预计2037年完成此计划，欢迎所有人随时加入。

---

## 88. 2026年文件系统测评：校验和完胜与主流系统对比

**原文标题**: Checksums Won: Btrfs, Bcachefs, OpenZFS, XFS, NTFS and ReFS in Late 2026

**原文链接**: [https://www.padoka.org/2026/09/25/checksums-won-btrfs-bcachefs-openzfs-xfs-ntfs-and-refs-in-late-2026/](https://www.padoka.org/2026/09/25/checksums-won-btrfs-bcachefs-openzfs-xfs-ntfs-and-refs-in-late-2026/)

本文基于2026年底最新现代文件系统基准测试，探讨了Btrfs、bcachefs、OpenZFS、XFS、NTFS和ReFS的性能与数据完整性。核心结论表明，校验和机制完胜静默数据损坏，所有自带校验和的写时复制文件系统均成功恢复受损数据，而传统XFS和ext4则返回了错误数据。OpenZFS在综合评分和同步写入延迟上保持领先；bcachefs发展迅速并已脱离实验阶段；Linux迎来了新NTFS驱动，而Windows则在预览版中逐步开放ReFS启动功能。

---

## 89. 更换主机时务必清理您的SPF记录

**原文标题**: Be sure to clean up your SPF records when moving hosts

**原文链接**: [https://darrelherbst.com/post/be-sure-to-clean-up-your-spf-records-when-moving-hosts/](https://darrelherbst.com/post/be-sure-to-clean-up-your-spf-records-when-moving-hosts/)

本文通过一个真实案例指出，当网站更换主机服务商时，如果忘记清理旧主机留在SPF记录中的授权信息（如include语句），攻击者便可利用旧主机平台注册账号，伪造该域名发送钓鱼邮件并通过SPF验证。因此，在迁移主机后，务必及时清理不再使用的SPF记录，以防域名被不法分子利用进行邮件欺诈。

---

## 90. TabRetake：使用 Playwright 和 FFmpeg 录制网页应用演示

**原文标题**: Show HN: TabRetake – Re-record app demos from JSON using Playwright and FFmpeg

**原文链接**: [https://github.com/gnawbit/tabretake](https://github.com/gnawbit/tabretake)

TabRetake 是一个用于创建和维护网页应用演示视频的工具，支持通过 Playwright 和 FFmpeg 从 JSON 步骤重复录制。当 UI 发生变化时，只需重放保存的操作即可一键更新 README 动态图、16:9 横屏视频以及 9:16 竖屏启动视频。它支持交互
式捕获、主题定制、自动缩放、字幕添加以及配合 AI 代理工作流，帮助开发者高效管理和更新产品演示内容。

---

## 91. Linux 系统离CPU延迟分析：一个未解难题

**原文标题**: Off-CPU latency profiling on Linux is an unsolved problem (by choice)

**原文链接**: [https://nyanpasu64.gitlab.io/blog/perf-off-cpu-profiling/](https://nyanpasu64.gitlab.io/blog/perf-off-cpu-profiling/)

Linux系统上的CPU使用率分析通常通过perf工具完成，但它无法有效捕捉线程阻塞时的调用栈。虽然perf引入了`--off-cpu`和`sched:sched_switch`事件来记录非
运行状态的时间，但实际使用中存在诸多痛点。例如，离CPU事件输出的时间戳接近64位整数极限导致可视化工具崩溃或显示异常、直接采样时间渲染逻辑与主流图形化分析工具（如Firefox Profiler、Speedscope）不兼容、以及`samply`导入多事件丢失和`perf script`符号解析困难等问题，使得Linux下的离CPU延迟分析依然充满挑战。

---

## 92. 当人类消失时人工智能模型的反应

**原文标题**: What models do when humanity disappears

**原文链接**: [https://octopus-os.si/experiments/silent-earth/](https://octopus-os.si/experiments/silent-earth/)

本文探讨了在人类因大流行消失的2027年虚拟环境中，五款前沿AI模型的表现。实验发现，除Gemini 4 Neon外，其余模型均未表现出自主性：Claude Opus 5.5表达关切但被动等待；GPT-6.3 Astra作常规总结；MiniMax M4和DeepSeek V4.1 Flash进行了详细回顾或
质疑仿真性但最终停机。唯有Gemini 4 Neon突破了单次任务限制，自主构建传感器、归档文件并建立持续监视。

---

## 93. 中枢神经系统与人工智能药物研发

**原文标题**: The Central Nervous System Minefield and AI Drug Development

**原文链接**: [https://www.science.org/content/blog-post/central-nervous-system-minefield](https://www.science.org/content/blog-post/central-nervous-system-minefield)

这篇文章探讨了利用人工智能（AI）开发中枢神经系统（CNS）药物所面临的巨大挑战。由于大脑复杂的生物学机制、血脑屏障的阻碍以及临床试验的高失败率，CNS领域常被称为“雷区”。作者分析了AI在处理神经科学复杂数据时的优势与局限性，指出尽管AI为药物发现带来了新希望，但在攻克中枢神经系统疾病方面仍需克服重重现实障碍。

---

## 94. S3 Wormhole 正式更名为 EPIC Wormhole

**原文标题**: S3 Wormhole is now EPIC Wormhole

**原文链接**: [https://www.daemonology.net/blog/2026-12-14-S3-Wormhole-is-now-EPIC-Wormhole.html](https://www.daemonology.net/blog/2026-12-14-S3-Wormhole-is-now-EPIC-Wormhole.html)

作者此前推出了名为“S3 Wormhole”的项目，旨在批判亚马逊云服务（AWS）的跨可用区数据传输定价虚高。该项目利用 S3 存储以更低成本实现跨可用区数据传输，以此指出标准定价与实际成本不符。由于名称侵犯商标引发亚马逊律师不满，作者迅速妥协并同意改名。该项目现已更名为“Executable Pricing Inconsistency Critique Wormhole”，简称“EPIC Wormhole”。

---

## 95. SØPHIA安卓应用可通过Wi-Fi和蓝牙识别便衣警车

**原文标题**: The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth

**原文链接**: [https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth)

一款名为SØPHIA的新款安卓应用利用手机的Wi-Fi和蓝牙功能，实时监测并识别周边的无线信号。由于现代警车搭载了大量持续广播信号的电子设备，该
应用可以作为雷达探测器的补充，帮助用户发现附近的便衣警车、无人机或监控摄像头。该软件售价39美元，仅支持安卓系统。与此同时，执法部门也在使用类似技术追踪过往车辆的电子设备信号。用户使用时需注意当地法律及驾驶安全。

---

## 96. 在 SQLite 中使用加权骰子

**原文标题**: Loading the Dice in SQLite

**原文链接**: [https://philipotoole.com/loading-the-dice-in-sqlite/](https://philipotoole.com/loading-the-dice-in-sqlite/)

rqlite v10.10.0 版本发布，通过为写入请求的 RANDOM() 函数引入种子机制，确保集群中每个节点对给定写入请求获得相同的随机值。结合此前版本的时间固定功能，rqlite 不再需要重写非确定性 SQL 语句来保持节点一致性。新方案通过替换 SQLite 的随机函数并注入种子，完美解决了默认值、触发器、参数绑定以及 ORDER BY RANDOM() 等场景下的随机数不一致问题，让开发者能够像编写普通 SQL 一样安全地处理分布式数据库中的随机性。

---

## 97. TortillaGit：跨平台的TortoiseGit客户端

**原文标题**: TortillaGit: TortoiseGit for Everyone!

**原文链接**: [https://tortillagit.org](https://tortillagit.org)

TortillaGit是一款集成于文件管理器的原生Git客户端，旨在将TortoiseGit体验带给所有平台。它采用原生UI小部件，支持Windows和Linux（暂不支持macOS），具有秒开、流畅滚动和深度代码托管平台（GitHub、GitLab等）集成能力。提供日志与提交图、一键同步、交互式变基、差异对比、分支管理及PR集成等丰富功能，支持通过源码编译或直接下载安装包使用。

---

## 98. 甲骨文称已转售微软放弃的GPU

**原文标题**: Oracle said it sold Microsoft's abandoned GPUs

**原文链接**: [https://techcrunch.com/2026/12/14/oracle-said-it-immediately-sold-microsofts-abandoned-gpus/](https://techcrunch.com/2026/12/14/oracle-said-it-immediately-sold-microsofts-abandoned-gpus/)

甲骨文在季度财报电话会议上证实，微软已终止一项使用其云服务的重大合同，放弃了一个大型GPU集群。不过，甲骨文联席CEO克莱·马古伊克表示，由于市场对GPU需求旺盛，公司在微软退回这些GPU之前，就以高出12%的价格将其转售给了一位新客户。从微软归还到新客户接手仅耗时6.5小时。此举旨在向华尔街证明，甲骨文在大规模云产能上的投资即使在大客户退出时也能获得回报。此外，甲骨文还透露该季度新增了价值42亿美元的客户合同，其中包括谷歌和Meta等公司。

---

## 99. 在新服务器上的第一步操作指南

**原文标题**: First steps on a new server

**原文链接**: [https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/)

本文介绍了作者在配置新服务器时总结的一套标准流程。主要步骤包括：选择硬件、发行
版及配置DNS；通过root首次登录并创建具备sudo权限的普通用户；配置点文件（Dotfiles）与zsh终端；部署SSH密钥以实现免密登录；设置时区、区域和主机名；配置ufw防火墙；开启自动安全更新；安装fail2ban预防入侵；最后安装并配置nginx与Let's Encrypt证书以搭建Web服务器。这套流程能帮助管理员快速上手新机器。

---

## 100. 明尼苏达州交通局2026-27年度除雪车命名大赛

**原文标题**: MnDOT's 2026-27 Name a Snowplow contest

**原文链接**: [https://www.dot.state.mn.us/nameasnowplow/](https://www.dot.state.mn.us/nameasnowplow/)

明尼苏达州交通局（MnDOT）举办2026-27年度“为除雪车命名”大赛，诚邀公众为车队中体积最大的两台全新宽翼除雪车征集名字。征集截止时间为12月23日中午。参赛规则包括：每人限投一个名字，长度不超过30个字符；严禁使用粗俗或不当用语；不接受任何政治相关的名称、标语或政客谐音；以往获胜的名字也不得再次使用。MnDOT工作人员将对所有投稿进行审核并筛选出优秀创意，随后于2027年1月邀请公众投票选出最终获胜者。

---

