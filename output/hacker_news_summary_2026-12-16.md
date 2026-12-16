# Hacker News 热门文章摘要 (2026-12-16)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. 安娜档案的终结

**原文标题**: The end of Anna's Archive

**原文链接**: [https://annas-archive.gl/](https://annas-archive.gl/)

由于执法行动，安娜档案（Anna's Archive）团队失去了服务器访问权限，无法继续运营，这很可能是该项目的终结。大部分数据已被志愿者和部分公司备份，团队将利用剩余资金探索长期保存方案。目前无法退还捐赠，若未来恢复运营将尽力兑现会员权益。团队呼吁公众认准官方PGP公钥，切勿轻信冒名顶替者。感谢多年来的支持，志愿者团队正致力于确保人类遗产的保存努力不会付诸东流。

---

## 2. 拥有你的手机计划

**原文标题**: Own Your Phone Initiative

**原文链接**: [https://www.ownyourphone.org/](https://www.ownyourphone.org/)

该计划提出在所有硬件上实现无条件引导加载程序（Bootloader）的解锁与使用自定义密钥重新锁定功能，全程无需制造商授权，且不会导致保修失效。

---

## 3. Gemini Live 1 与 Gemini Live Duplex 1 发布

**原文标题**: Gemini Live 1 and Gemini Live Duplex 1

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

谷歌今日发布 Gemini Live 1 与 Gemini Live Duplex 1，开创自然实时音视频对话新前沿。Gemini Live Duplex 1 是首个全双工模型，能同时看、听、说，支持自然协作与主动倾听；Gemini Live 1 则针对全球生产级语音代理升级，支持超70种语言及2000多种声音，多语言任务完成度显著提升。两款模型现已登陆 Google AI Studio 与 Gemini 应用。

---

## 4. iOS中点击“不允许”仍可访问相机漏洞解析

**原文标题**: Tapping Don't Allow did not stop an app from accessing camera in iOS

**原文链接**: [https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/)

本文介绍了一个iOS系统中的安全漏洞，该漏洞允许被拒绝相机权限的沙盒应用绕过限制。概念验证（PoC）应用通过获取并使用苹果“测量”应用（Measure）的相机源令牌（sourceToken），欺骗相机守护进程借用“测量”应用的权限来接收实时相机画面，且整个过程中不触发绿色相机指示灯。苹果已在iOS 27.2及多个版本的更新中修复了此问题，通过在令牌查找时增加发送应用的审计令牌验证机制，确保只有所有者应用才能访问其相机源。

---

## 5. Redis 确认遭黑客攻击：26个数据库备份被窃

**原文标题**: Redis confirms breach: 8.4 MB of backups from 26 customer databases taken

**原文链接**: [https://redis.io/blog/security-incident-redis-development-systems-122026/](https://redis.io/blog/security-incident-redis-development-systems-122026/)

Redis 官方确认遭遇安全事件，攻击者利用受损的 GitHub 令牌在内部及公共仓库中运行恶意工作流，泄露了部分凭据。事件导致来自第三方服务的 26 个入门级 Redis 数据库、共计 8.4 MB 的备份数据被盗。官方已撤销相关令牌、隔离受影响系统并禁用 GitHub Actions。目前暂无证据表明官方软件包或 Docker 镜像遭到篡改，官方已向受影响客户发出直接通知并更新了签名密钥。

---

## 6. Xorg-Server 26.1.0 发布

**原文标题**: Xorg-Server 26.1.0

**原文链接**: [https://lists.x.org/archives/xorg-announce/2026-December/003775.html](https://lists.x.org/archives/xorg-announce/2026-December/003775.html)

Alan Coopersmith 宣布发布 X.Org Xservers 26.1.0，这是自五年前上一个主要版本以来的首次重大更新。该版本包含所有非 Xwayland 服务器，包括 Xorg、Xephyr、Xnest、Xvfb、Xwin 及 Xquartz。建议构建时配合 libpciaccess 0.19 或更高版本。新版本修复了多项漏洞，改进了 Xquartz 的无根窗口渲染、辅助功能支持及 macOS 兼容性，并引入了类型安全的溢出检查器等内容。

---

## 7. 人工智能削弱了数十年的有效问题解决研究

**原文标题**: AI undermines decades of research on effective problem solving

**原文链接**: [https://www.fast.ai/posts/2026-12-09-problem-finding/](https://www.fast.ai/posts/2026-12-09-problem-finding/)

本文指出当前人工智能的发展轨迹与数十年的有效问题解决研究相矛盾。解决难题最难的部分并非求解，而是发现和构建正确的问题。艺术、分子生物学和工业设计领域的研究表明，人类通过探索不断演化问题与解决方案。然而，当前AI行业过度聚焦于自动化，采用预设约束直接输出解决方案，忽视了人机协作和“问题发现”的重要性。作者呼吁AI应转向增强人类能力、支持协作的多元发展路径。

---

## 8. Muse Ember 1.1 发布

**原文标题**: Muse Ember 1.1

**原文链接**: [https://dev.meta.ai/models/muse-ember](https://dev.meta.ai/models/muse-ember)

Muse Ember 1.1 是 Meta 推出的最小、最具成本效益的多模态模型，专为高容量智能体工作流打造。它支持文本、图像、音频和视频原生处理，擅长多步骤自动化、代码编写及文档提取。该模型可与 Muse Wonder 和 Muse Spark 搭配使用，满足不同任务复杂度需求。测试显示其在速度、准确性和Token效率上表现优异，适用于企业级内容处理及高吞吐量智能体工作负载。

---

## 9. Alpöge–Anon–Claude 之外的更多定理验证

**原文标题**: Further theorems beyond the 41 dropped by Alpöge–Anon–Claude

**原文链接**: [https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html)

本文介绍了由安德鲁·萨瑟兰使用 Claude Code 对 Alpöge-Anonymous-Claude Lean 证明中未发布的更多定理进行的验证工作。仓库
的 README 列出了 62 个未公开发表的定理，其中 60 个通过了基于 Mathlib 的独立编译、桥接验证以及包括 Lean 默认内核、paranoid 内核和 nanoda 在内的多重严格检查。所有 480 项检查均顺利通过，涵盖了动力学高度差、椭圆挠率多项式界、渐近费马猜想及布奇乘法可定义性等多个重要数学领域的结果。

---

## 10. 美光与苹果扩大合作，生产美国制造内存

**原文标题**: Micron and Apple expand partnership with American-made memory

**原文链接**: [https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)

美光科技与苹果公司宣布达成一系列战略协议，进一步扩大长期合作。双方将合作开发集成至苹果自主研发的5G蜂窝调制解调器中的内存解决方案。该合作涉及约85亿美元的直接财务承诺，用于采购美光位于弗吉尼亚州马纳萨斯工厂的内存产品。这些产品将采用美光1α制程技术制造，预计2028年开始生产并持续到2030年以后。美光将投资超10亿美元扩展马纳萨斯工厂产能，以支持苹果在美国构建端到端半导体供应链的目标。

---

## 11. Opensky：开源的 OpenAI Skydive 替代方案

**原文标题**: Opensky – Open-source alternative to OpenAI Skydive

**原文链接**: [https://github.com/saadkamal/opensky](https://github.com/saadkamal/opensky)

Opensky 是一款免费的开源 AI 桌面智能体，支持 macOS、Windows 和 Linux。用户可通过语音或文本控制电脑打开应用、点击按钮及滚动窗口。它支持 ChatGPT、Gemini Live、Ollama 及本地 Whisper 等多种模型，允许用户选择本地或云端处理屏幕与音频。该工具提供丰富的个性化设置、快捷键及多语言支持，具备高效的响应速度与隐私保护能力，是理想的桌面自动化替代方案。

---

## 12. Gemini Titanium：谷歌推出前沿网络安全模型

**原文标题**: Gemini Titanium

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)

谷歌发布了全新前沿网络安全模型 Gemini Titanium，专为网络防御设计，具备顶尖性能。该模型通过全新的 Fairwind Beacon 层向经批准的合作伙伴提供，涵盖漏洞发现、利用验证、渗透测试、漏洞修补、恶意软件逆向工程、安全运营辅助以及AI红队测试等七大核心防御能力。在多项基准测试中
表现卓越，能有效帮助企业和安全研究人员应对日益复杂的自动化网络攻击，提升关键系统与全球用户的安全性。

---

## 13. 在故纸堆中寻找莎士比亚

**原文标题**: Finding Shakespeare in a Haystack

**原文链接**: [https://resobscura.substack.com/p/finding-shakespeare-in-a-haystack](https://resobscura.substack.com/p/finding-shakespeare-in-a-haystack)

这篇文章探讨了历史学家和研究人员如何在浩瀚如烟海的早期印刷文献和档案中，搜寻与威廉·莎士比亚及其生卒年代相关的蛛丝马迹。作者通过分析现代数字化检索工具与传统文献学研究方法的结合，展示了学者们如何从海量历史资料的“稻草堆”里，发掘出关于莎士比亚生活、创作及社会影响的珍贵历史细节。

---

## 14. 全美保险公司遭到持续人工智能攻击

**原文标题**: Allstate has been attacked almost continuously by AI tools

**原文链接**: [https://www.allstate.com/serviceupdate](https://www.allstate.com/serviceupdate)

全美保险公司（Allstate）董事长兼首席执行官汤姆·威尔逊发表声明称，公司在过去几周内几乎持续遭到旨在入侵或瘫痪技术系统的人工智能工具攻击。公司已积极进行防御并升级网络安全，但这导致了部分支持客户服务的操作系统出现滚动中断。为应对影响，公司启动了运营备份计划，免除滞纳金并恢复了过期保单，承诺赔偿受影响客户的损失。未来公司预计网络安全威胁将持续增加，并将继续采取强力防御措施。

---

## 15. ClickHouse：添加 KDB 表引擎和 kdb 表函数

**原文标题**: ClickHouse: Add the `KDB` table engine and the `kdb` table function

**原文链接**: [https://github.com/ClickHouse/ClickHouse/pull/140426](https://github.com/ClickHouse/ClickHouse/pull/140426)

该更新为 ClickHouse 引入了 KDB 表引擎和 kdb 表函数，允许直接读写 kdb+ 和 KDB-X 在磁盘上保存的各类原生表（如展开表、分区表及序列化表等），无需依赖 kdb+ 库或第三方代码。特性支持多种文件格式、日期及数值分区、通过属性和 ORDER BY 实现高效排序查询、PREWHERE 优化以及通过 INSERT 进行数据写入。该功能当前处于实验阶段（通过 enable_kdb 控制），路径需符合安全规范。

---

## 16. iOS系统数据占用过高？教你揪出元凶

**原文标题**: What's using all my System Data on iOS?

**原文链接**: [https://sebastian.io/blog/tracking-ios-storage-system-data](https://sebastian.io/blog/tracking-ios-storage-system-data)

长久以来，iPhone的“系统数据”经常无故暴增，让人束手无策。本文分享了一种通过安装苹果开发者日志配置文件来排查存储占用情况的方法。借助磁盘空间诊断工具和相关命令行，用户可以精确查看每个文件甚至系统数据内部的容量消耗。作者通过此方法发现，某应用（如谷歌相册）的缓存文件因带有特殊权限无法被内核删除，导致数十GB空间被占。常规方法无法清除时，目前唯有通过备份、恢复出厂设置再还原数据来彻底解决。

---

## 17. SDR32：一款现代的RTL-SDR替代方案

**原文标题**: SDR32 – A Modern RTL-SDR Alternative

**原文链接**: [https://hackaday.io/project/207324-sdr32-a-modern-rtl-sdr-alternative](https://hackaday.io/project/207324-sdr32-a-modern-rtl-sdr-alternative)

SDR32是一款低成本、开源的软件定义无线电（SDR）接收器项目，旨在替代老旧的RTL-SDR。它采用沁恒CH32V467/CH32V407 RISC-V单片机，核心硬件包括10位双通道ADC、DVB-S2 IQ调谐器及Si5351时钟发生器。通过将MCU的DVP数字视频端口改装为高速并行端口，并利用内部PSRAM进行采样缓冲，实现了1 MHz至4 GHz的宽频率覆盖和高达20 MHz的USB高速带宽，同时配套开发了Synapse上位机软件以兼容主流SDR生态。

---

## 18. 风雨无阻：我如何成为一名邮递员

**原文标题**: Neither snow nor rain nor heat nor gloom of night: becoming a mail carrier

**原文链接**: [https://a.wholelottanothing.org/neither-snow-nor-rain-nor-heat-nor-gloom-of-night-becoming-a-mail-carrier/](https://a.wholelottanothing.org/neither-snow-nor-rain-nor-heat-nor-gloom-of-night-becoming-a-mail-carrier/)

本文讲述了作者为治愈无聊申请成为乡村邮递员的经历。文章记录了作者经历的严格且犹如军事化管理的培训、高安全级别的培训中心、复杂的考核与扫描仪操作，以及跟岗资深邮递员的见闻。作者感叹美国邮政系统庞大的规模与历史，体会到邮递工作的繁重、高效以及对细节的极致要求。这次全新的尝试不仅让作者领略到邮政系统不为人知的一面，也满足了他探索新领域的求知欲。

---

## 19. Statular (YC S23) 正在招聘创始工程师

**原文标题**: Statular (YC S23) Is Hiring a Founding Engineer

**原文链接**: [https://www.workatastartup.com/jobs/130698](https://www.workatastartup.com/jobs/130698)

Statular 是 Y Combinator (YC S23) 孵化的创业公司，现正诚邀优秀人才加入，担任创始软件工程师。这是一个核心的技术岗位，适合渴望在充满创新氛围的早期初创企业中承担重任、共同打造核心产品的开发者。

---

## 20. PGPony：手机上的真实 PGP 加密工具

**原文标题**: PGPony: Real PGP encryption, in your pocket

**原文链接**: [https://pgpony.app/](https://pgpony.app/)

PGPony 是一款适用于 iPhone、Android 和桌面的开源 OpenPGP 加密应用。它支持硬件安全密钥（如 YubiKey 5、Token2）实现私钥不出设备，可在卡片上直接生成密钥，支持现代 OpenPGP v6 及经典 v4 标准。软件具备无账户、无追踪、零广告、全面开源的特点，提供邮件密钥目录（WKD）查询、二维码交换、生物识别锁定、系统分享扩展等功能，并能与 GnuPG 完全兼容，保障用户的端到端通信隐私与安全。

---

## 21. OpenCode – 性能降级

**原文标题**: OpenCode – Degraded Performance

**原文链接**: [https://opencode.ai/status/](https://opencode.ai/status/)

由于上游模型供应商出现故障，导致部分请求失败。其中，免费推理模型 subq-savant-1.4-free 的错误率正在上升。该问题于 UTC 时间 23:08 开始，已持续 18 分钟。

---

## 22. Redis如何通过单线程事件循环保持高性能

**原文标题**: How Redis Stays Fast with a Single-Threaded Event Loop

**原文链接**: [https://sushantdhiman.dev/blog/redis-decode-2/](https://sushantdhiman.dev/blog/redis-decode-2/)

本文是Redis源码解析系列的第二篇，深入探讨了Redis的事件循环机制。文章首先分析了多线程处理海量连接时面临的C10k问题及硬件资源浪费，引出事件循环的核心思想：通过单线程非阻塞地管理多个客户端连接与文件描述符。接着，详细解析了Redis中文件事件与时间事件的底层结构及C语言实现，阐释了如何通过注册、处理和删除事件，实现单线程高效处理并发请求。

---

## 23. 将 Unix 动态链接器与 C 库解耦

**原文标题**: Decoupling the Unix Dynamic Linker from the C Library

**原文链接**: [https://arxiv.org/abs/2612.23815](https://arxiv.org/abs/2612.23815)

在类 Unix 系统中，动态链接器与 C 库紧密耦合，导致开发者自定义加载器时必须连同替换整个 libc，阻碍了加载器的创新。本文证明了加载器与 libc 可以分离，并定义了一个小型公共接口。在此接口下，加载器负责加载、链接和线程局部存储，其余交由 libc 处理。研究人员重构了 glibc、musl 和 FreeBSD libc 以适配该接口，并编写了一个兼容这三个 C 库的新加载器，成功实现了加载时全程序分析等增强控制流保护的功能，且无需修改 libc。这种分离让任何开发者都能在自己的程序中探索和实现加载器创新。

---

## 24. 优倍快推出 UniFi Remote 与硬件 KVM

**原文标题**: Ubiquiti Introduces UniFi Remote and Hardware KVM

**原文链接**: [https://blog.ui.com/article/introducing-unifi-remote](https://blog.ui.com/article/introducing-unifi-remote)

优倍快（Ubiquiti）近日推出 UniFi Remote 与全新硬件 KVM，重新定义了远程访问体验。该平台将屏幕共享、远程桌面和硬件 KVM 功能无缝整合为一个免许可的统一平台。内置于 Site Manager 中，它将 UniFi 的应用范围从客户端设备的可观测性进一步扩展到了直接管理。

---

## 25. 谷歌将支付10亿美元与美国联邦贸易委员会达成和解

**原文标题**: Google to pay $1B, let schools opt out of AI mode in FTC settlement

**原文链接**: [https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/)

根据路透社报道，谷歌与美国联邦贸易委员会（FTC）达成一项和解协议，同意支付10亿美元罚款，并允许学校选择退出其人工智能模式。这一和解旨在解决关于隐私和监管方面的争议，具体涉及谷歌在教育领域及相关产品中对人工智能技术的应用与数据处理方式。

---

## 26. WebGL 2 浏览器实时渲染体积云

**原文标题**: Volumetric clouds in WebGL 2, rendered in real time in the browser

**原文链接**: [https://cloud-lab-lovis.vercel.app](https://cloud-lab-lovis.vercel.app)

本文介绍了如何在浏览器中使用 WebGL 2 技术，实现实时渲染逼真的体积云效果。文章探讨了相关的图形学渲染方法与性能优化策略，展示了现代网页端高质量三维图形渲染的潜力。

---

## 27. LoomNano：三个可从头训练的微型Transformer模型

**原文标题**: LoomNano: Three tiny transformers you can train from scratch

**原文链接**: [https://github.com/kaicianflone/LoomNano](https://github.com/kaicianflone/LoomNano)

LoomNano是一套包含三个微型开源Transformer模型的项目，采用Llama架构并支持本地运行、训练和拆解。最小的模型（9.8万参数）可在浏览器中离线处理数字排序与加减法；另外两个模型通过《福尔摩斯》等经典故事学习字符级文本预测。该项目旨在为推理引擎调试、量化研究、硬件开发以及教学提供完全透明的“白盒”模型，所有代码与权重均在Apache 2.0协议下开源。

---

## 28. Show HN：一个可以倒水进去的地形图

**原文标题**: Show HN: A relief map you can pour water on

**原文链接**: [https://tactile.earth/cloudburst/](https://tactile.earth/cloudburst/)

本文介绍了一个名为“Show HN: A relief map you can pour water on”的创意项目。作者制作了一个实体地形模型或互动地图，用户可以直接向其表面倒水，以直观地观察水流走向、汇聚情况以及地形对水文的影响。这种设计融合了地理可视化与互动体验，为学习和探索地理及水文知识提供了一种生动有趣的方式。

---

## 29. 写给我研究生编程语言课学生的临别寄语

**原文标题**: Some final thoughts for the students in my grad programming languages class

**原文链接**: [https://decomposition.al/blog/2026/12/15/some-final-thoughts-for-the-students-in-my-grad-pl-class/](https://decomposition.al/blog/2026/12/15/some-final-thoughts-for-the-students-in-my-grad-pl-class/)

本文是作者在加州大学圣克鲁斯分校教授研究生编程语言课程（CSE210A）结束后，写给学生的总结与寄语。作者回顾了本学期的教学收获，强调了编程语言（PL）思维的重要性，即通过严谨的数学技术和抽象来理解复杂的软件行为。文章探讨了在大型语言模型（LLM）普及的时代为什么要学习PL，指出PL不仅是实用的工具，更是对抗科技寡头垄断、保持独立思考的重要手段。最后，作者寄语学生要重视人际关系的培养，并以平易近人的态度鼓励大家将这段学习视为探索的起点。

---

## 30. Zap：通过遗忘保持稳定的上下文大小

**原文标题**: Zap Maintaining stable context size through forgetting

**原文链接**: [https://timkellogg.me/blog/2026/12/10/zap](https://timkellogg.me/blog/2026/12/10/zap)

本文介绍了一种名为Zap的方法，通过允许AI智能体自主删除内存中的特定令牌来管理上下文大小，避免了常规上下文语言模型因频繁失效导致的性能下降。作者通过直接操作KV缓存实现快速删除，并训练了一个LoRA模型来教导智能体如何结合使用文件读取、推理和Zap工具。该技术使智能体能够在本地持续运行数月，实现长期的记忆压缩和高效的回忆，从而减少对复杂外部记忆系统的依赖。

---

## 31. 吃意大利面的视觉文化

**原文标题**: The visual culture of eating spaghetti

**原文链接**: [https://www.europeana.eu/en/stories/the-visual-culture-of-eating-spaghetti](https://www.europeana.eu/en/stories/the-visual-culture-of-eating-spaghetti)

这篇文章探讨了意大利面在视觉艺术和流行文化中的呈现方式。通过欧洲文化遗产（Europeana）的丰富藏品，文章展示了几个世纪以来绘画、摄影、明信片和电影中人们享用意大利面的生动场景。它分析了这种标志性美食如何成为一种超越味觉的文化符号，展现了不同时代人们在吃面时的社交互动、滑稽姿态以及对这种意大利国民美食的独特审美体验。

---

## 32. 密苏里州长因网络威胁升级宣布进入紧急状态

**原文标题**: Missouri governor declares state of emergency over escalating cyber threats

**原文链接**: [https://governor.mo.gov/press-releases/archive/governor-kehoe-signs-executive-order-declaring-state-emergency-further](https://governor.mo.gov/press-releases/archive/governor-kehoe-signs-executive-order-declaring-state-emergency-further)

2026年12月15日，密苏里州长迈克·基霍签署第26-23号行政命令，宣布全州进入紧急状态。此举旨在应对日益严峻的人工智能驱动的网络安全威胁，并授权州网络安全办公室评估和采取一切必要措施，保护关键基础设施免受攻击。尽管目前州政府系统未发生数据泄露，但该命令要求各州机构全力配合防御工作。此外，密苏里州劳工部门此前检测到失业保险系统存在可疑活动，目前正与网络安全部门合作实施安全升级。该行政命令即日起生效，将于2027年3月31日到期。

---

## 33. Ladybird 2026.51.0 (alpha) 浏览器发布

**原文标题**: Ladybird 2026.51.0 (alpha) released with browser extension support

**原文链接**: [https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.51.0](https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.51.0)

Ladybird 2026.51.0 (alpha) 版本正式发布，主要新增了对浏览器扩展（支持 .xpi 和 .zip 文件、Manifest V2/V3）、Service Workers 默认开启以及 HTTPS 的 DNS 支持。同时，新版本在网页兼容性、性能优化、系统稳定性、用户界面、无障碍访问和安全性等方面进行了大量修复与改进，进一步提升了浏览器的整体体验。

---

## 34. 新款深度求索闪电版击败竞争对手

**原文标题**: New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark

**原文链接**: [https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)

新款深度求索模型 DeepSeek V4.1 Flash 1214 在 Requesty 编码基准测试中表现亮眼，成功解决 129 个任务中的 113 个，准确率达 87.6%，与 Claude Sonnet 5.5 和 GPT-6 Astra 并列第四。该版本在极难任务上提升显著，每个解决任务的成本仅需 0.13 美元，远低于排名靠前的其他模型，展现出极高的性价比。

---

## 35. 维基数字：英语维基百科中的所有数字

**原文标题**: Wiki-numbers: Every number in English Wikipedia

**原文链接**: [https://wiki-numbers.grahn.dev/#numbers=whole&where=prose,list,table,infobox,caption,other&what=year,other&how=bare,dashpair,isodate,slash,colon,glued,hyphenchain,ordinal,decade,percent,degree,prime,currency,negative](https://wiki-numbers.grahn.dev/#numbers=whole&where=prose,list,table,infobox,caption,other&what=year,other&how=bare,dashpair,isodate,slash,colon,glued,hyphenchain,ordinal,decade,percent,degree,prime,currency,negative)

这篇文章介绍了“Wiki-numbers”项目，该项目通过可视化和统计分析了英语维基百科中出现的所有数字。用户可以通过该交互式网页，探索正文、列表、表格等不同位置中各类数字（如年份、百分比、负数、货币等）的分布情况与使用规律，全面展示了数字在维基百科知识体系中的应用特征。

---

## 36. 每月799美元！水箱内置两张RTX 4090，既能洗澡又能跑AI

**原文标题**: $799-a-month water heater uses two RTX 4090s to heat your shower and run AI

**原文链接**: [https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)

科技公司Superheat推出了一款名为Superheat I2C的新型热水器原型。该设备内置两张RTX 4090显卡、Ryzen 9 9950X3D处理器、128GB内存及6.5TB存储空间。它利用显卡运行AI或挖矿产生的热量来加热50加仑水箱中的水，温度最高可达60摄氏度。用户不仅可以本地运行AI模型，还能通过Superheat的平台出租算力来补贴费用。该热水器月租金为799美元，需支付4000美元可退还预订押金，官方预计出租算力每月最多可抵扣600美元。

---

## 37. 动态怪异机器编程：利用推理模型驱动堆内存破坏漏洞利用

**原文标题**: Dynamic Weird Machine Programming

**原文链接**: [https://openai.com/index/dynamic-weird-machine-programming/](https://openai.com/index/dynamic-weird-machine-programming/)

本文介绍了“动态怪异机器编程”这一新型漏洞利用技术，即通过人工智能模型在目标运行时动态定制攻击载荷和利用策略。在针对NGINX HTTP/2漏洞的测试中，GPT-6 Cyber在传统漏洞利用连续失败的复杂动态堆环境下，每次试验均成功实现了代码执行。该技术表明AI能够根据实时目标状态自主调整，使以往被认为难以利用的漏洞变得高度可靠。安全团队需重新审视漏洞可利用性评估并优先推进修复。

---

## 38. 加州警方追捕行动查获价值超2亿美元被盗英伟达芯片

**原文标题**: California police chase uncovers more than $200M worth of stolen Nvidia chips

**原文链接**: [https://apnews.com/article/nvidia-chips-stolen-025341a3f23c2fabbbe411d2d311cc8b](https://apnews.com/article/nvidia-chips-stolen-025341a3f23c2fabbbe411d2d311cc8b)

根据美联社报道，美国加利福尼亚州的一场警察追捕行动中，意外查获了价值超过2亿美元的被盗英伟达（Nvidia）芯片。这起案件暴动了针对高端人工智能硬件的大规模盗窃行为，凸显了当前市场对高性能计算芯片的高度关注和安全隐患。

---

## 39. 网络朋友

**原文标题**: Internet Friends

**原文链接**: [https://xkcd.com/3338/](https://xkcd.com/3338/)

本文是知名网络漫画xkcd的一期页面信息，主题为“网络朋友”。页面包含了漫画的导航栏、永久链接、图片地址、作者推荐的其他漫画列表、关于技术与科学的其他链接，以及一段带有幽默和讽刺色彩的网页浏览建议（如建议使用过时的浏览器、开启飞行模式的变体“船模式”等）。作品采用知识共享署名-非商业性使用许可协议。

---

## 40. Windscribe 宣布将总部迁出加拿大

**原文标题**: Windscribe Is Leaving Canada

**原文链接**: [https://windscribe.com/blog/windscribe-is-leaving-canada/](https://windscribe.com/blog/windscribe-is-leaving-canada/)

由于加拿大政府通过了 C-22 法案（合法访问法案），赋予政府强制 VPN 厂商保存长达 6 个月用户元数据且必须保密的权力，Windscribe 决定将总部迁出加拿大以坚守零日志的隐私承诺。尽管该法案部分条款暂未立即生效，但为防止隐私保护被削弱，公司已完成新址调研与筹备。此次搬迁不会影响现有服务和用户体验，Windscribe 仍将继续为全球用户提供高品质的隐私保护。

---

## 41. 数学的神话：黄金比例

**原文标题**: Myths of Maths: The Golden Ratio

**原文链接**: [https://plus.maths.org/myths-maths-golden-ratio](https://plus.maths.org/myths-maths-golden-ratio)

这篇文章探讨了关于“黄金比例”的种种数学迷思与夸大宣传。作者指出，虽然黄金比例在艺术、建筑和自然界中常被赋予神秘的美学和科学价值，但许多流传的说法其实缺乏坚实的科学依据，属于数学上的神话与过度解读。文章旨在用理性的数学视角剥开迷雾，还原黄金比例的真实面貌。

---

## 42. 研究人员公开 iOS 零日漏洞因苹果无回应

**原文标题**: Researcher releases iOS zero-day after no response from Apple

**原文链接**: [https://github.com/lostfnm/hotd0g](https://github.com/lostfnm/hotd0g)

研究人员 hotd0g 公开了一个针对 iOS 15.0 到 27.3 (RC) 的沙箱逃逸零日漏洞。该漏洞源于 `siriactionsd` 服务中的书签解析方法遗漏了访问权限检查，允许攻击者绕过限制。结合 `PhotosFileProvider` 的路径遍历漏洞，攻击者能够读取和写入其他应用程序的容器、媒体及库文件。研究人员表示，该漏洞于 2026 年 7 月 24 日上报，但苹果在长达五个月内未作处理且移除了修复预期，因此被迫公开。

---

## 43. 椭圆曲线离散对数算法在L[1/2]时间内求解

**原文标题**: Elliptic Curve Discrete Logarithms in L[1/2] Time

**原文链接**: [https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026)

本文研究了在显式给定的有限域上求解椭圆曲线离散对数问题的方法。文章提出了两个主要定理：定理1.1给出了在某个绝对常数下的最坏情况时间复杂度；定理1.2给出了具体的渐近时间界限。该算法通过在数字向量球面上求椭圆网权重和，并将其化为格高斯和来实现。研究涵盖素数字段与扩展域（包括特征二和三）。本预印本主要由人工智能生成，作者为张凯奕与OpenAI Codex，代码与论文遵循开源协议，欢迎独立审查。

---

## 44. 知名评测机构Rtings发现电视厂商利用固件作弊

**原文标题**: Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]

**原文链接**: [https://www.youtube.com/watch?v=1Lka-hNXP74](https://www.youtube.com/watch?v=1Lka-hNXP74)

知名评测机构Rtings近期发现部分电视固件中提及了他们的名称，并被用于在性能测试中进行作弊。这一发现引发了业界对电视厂商测试数据真实性的广泛关注与讨论。

---

## 45. 要想用好AI，你必须学会唱反调

**原文标题**: You have to be disagreeable to use AI well

**原文链接**: [https://www.seangoedecke.com/you-have-to-be-disagreeable-to-use-ai-well/](https://www.seangoedecke.com/you-have-to-be-disagreeable-to-use-ai-well/)

本文指出，使用人工智能就像使用《指环王》中的真知晶球一样，需要强大的意志力。大语言模型虽然知识渊博，但绝不能盲目信任。为了高效利用AI，使用者必须具备足够的自我意识和“底气”，在面对看似聪明的建议时敢于不断质疑、甚至拒绝绝大部分反馈。AI使用本质上是信任与不信任的结合：既要借助其强大的力量完成任务，又必须坚守自己的价值判断与目标，绝不能向其盲从，否则终将被其主导。

---

## 46. 纳皮尔的骨头：彻底革新计算的对数天才

**原文标题**: Napier's bones: The logarithmic genius who revolutionised calculations

**原文链接**: [https://www.nms.ac.uk/discover-catalogue/napiers-bones-the-logarithmic-genius-who-revolutionised-calculations](https://www.nms.ac.uk/discover-catalogue/napiers-bones-the-logarithmic-genius-who-revolutionised-calculations)

1614年，苏格兰数学家约翰·纳皮尔发明了对数，简化了复杂的数学计算，极大加速了科学发现。他一生致力于解决繁琐的算术难题，不仅发明了对数，还创造了用于乘除法运算的“纳皮尔算筹”（骨头），并引入了小数点及二进制概念。对数的问世对航海、军事测绘及天文学产生了深远影响，并催生了计算尺和对数表的发展。其思想不仅启发了查尔斯·巴贝奇的差分机设计，也对现代计算机、科学测量及各类计算工具产生了深远影响，至今仍在使用。

---

## 47. 西部数据TrackFlex实现常规与叠瓦容量自由切换

**原文标题**: WD TrackFlex switches between conventional and shingled capacity levels

**原文链接**: [https://www.blocksandfiles.com/disk/2026/12/08/wd-trackflex-switches-between-conventional-and-shingled-capacity-levels/5315256](https://www.blocksandfiles.com/disk/2026/12/08/wd-trackflex-switches-between-conventional-and-shingled-capacity-levels/5315256)

西部数据推出TrackFlex软件切换技术，允许硬盘在传统磁记录（CMR）与叠瓦磁记录（UltraSMR）容量级别之间自由切换。该技术可将硬盘容量提升25%，且无需增加功耗或机架空间。用户可通过标准命令动态调整硬盘模式，降低每太字节成本，简化库存管理。该功能不适用于旧硬盘，将首先应用于现有ePMR平台，并延续至HAMR技术。客户样品预计于2026年12月下旬开始提供，2027年中期实现全面量产。

---

## 48. openpilot 1.0 发布

**原文标题**: openpilot 1.0

**原文链接**: [https://blog.comma.ai/openpilot1.0/](https://blog.comma.ai/openpilot1.0/)

openpilot 1.0 通过学习人类驾驶行为实现端到端自动驾驶，无需人工编写规则。它支持多达26个品牌的335款车型，安装简便。系统配备基于视觉的驾驶员监控与全天候睡眠检测功能，确保行车安全。作为开源项目，其研究与代码完全公开，在基准测试中性能领先。

---

## 49. 数论新成果与人工智能证明

**原文标题**: New Number Theory Results

**原文链接**: [https://johncarlosbaez.wordpress.com/2026/12/13/new-number-theory-results/](https://johncarlosbaez.wordpress.com/2026/12/13/new-number-theory-results/)

文章介绍了OpenAI在数论领域的一系列惊人成果，包括宣称利用“算术张量几何”新理论证明了山施纽尔猜想、扩展黎曼猜想、abc猜想及黎曼zeta函数特定值的超越性等，并且这些证明已通过Lean验证。同时，文章探讨了指数环中关于山施纽尔猜想的相关结论，记录了数学界对AI新进展的困惑与讨论，包括对Lean系统可能存在漏洞的担忧，以及AI在推动数学研究新方法方面的潜力。

---

## 50. Pwned Rewind：数据泄露历史回顾

**原文标题**: Pwned Rewind: Your Data Breach History in Review

**原文链接**: [https://www.troyhunt.com/introducing-pwned-rewind-your-data-breach-history-in-review/](https://www.troyhunt.com/introducing-pwned-rewind-your-data-breach-history-in-review/)

本文介绍了“Pwned Rewind”这一全新功能，它是知名安全网站 Have I Been Pwned 推出的数据泄露年度回顾工具。该功能旨在帮助用户全面回顾自己过去一年甚至更久的数据泄露历史、涉及的账户数量及具体泄露事件，从而提高个人网络安全意识，及时采取密码修改等防护措施。

---

## 51. Linux 内核 kTLS 漏洞可致任意用户提权

**原文标题**: Dirty Wrap: any user becomes root through kTLS

**原文链接**: [https://agus.red/DirtyWrap](https://agus.red/DirtyWrap)

Linux 内核 TLS（kTLS）模块存在一个被称为“Dirty Wrap”的高危漏洞（CVE-2026-145930），影响从2018年起的所有 Linux 内核版本。该漏洞源于内核在处理 `splice()` 和 `send()` 系统调用时游标（cursor）管理不当。攻击者无需特权，即可利用此漏洞修改仅具读权限的文件的内存缓存（例如覆写 `/bin/su` 的代码），在不到一秒的时间内实现极高可靠性的本地提权，逃逸默认 Docker 容器，且 SELinux 和 AppArmor 均无法阻止。目前官方已发布修复补丁。

---

## 52. 用玩具无人机绘制客厅三维地图

**原文标题**: Mapping my living room with a toy drone

**原文链接**: [https://marlinski.org/2026/12/13/bumblebee-toy-drones-3d-mapping.html](https://marlinski.org/2026/12/13/bumblebee-toy-drones-3d-mapping.html)

本文记录了作者利用两台廉价WiFi玩具无人机，在无校准、无激光雷达的条件下，通过自研代码桥接、M5Stack微控制器转发视频，结合VGGT深度学习模型、TSDF表面融合算法以及DINOv2特征识别进行闭环优化，最终成功从低清抖动的视频中重建出客厅三维网格地图的全过程。

---

## 53. AI攻击工具让企业的技术债务集中爆发

**原文标题**: AI attack tools are making margin calls on tech debt

**原文链接**: [https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/)

近期，基于人工智能的自动化网络攻击平台（如ARTEX及各类衍生工具）激增，导致美国企业和政府机构频发数据泄露与网络故障。这些工具利用大语言模型，通过自然语言指令快速扫描并串联低级配置错误、漏洞和泄露凭证，显著降低了攻击门槛，使小型黑客团队也能大规模发动高强度攻击。专家指出，这反映出企业长期忽视的“技术债务”问题正面临清算。面对AI驱动的快速且密集的攻击，企业不仅缩短了安全更新的窗口期，防御和应急资源也严重不足。专家建议企业减少非必要的互联网暴露面，降低对单一环节的依赖，积极
防范AI带来的网络安全新威胁。

---

## 54. 报告称朝鲜涉足2026年全球83%加密货币盗窃

**原文标题**: North Korea behind 83% of global crypto theft in 2026, report says

**原文链接**: [https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/)

根据相关报道，2026年朝鲜黑客活动猖獗，涉及了全球高达83%的加密货币盗窃案件。这一数据凸显了朝鲜网络攻击组织在针对全球加密货币交易所及数字资产进行非法窃取方面的持续威胁，引发了国际社会对数字资产安全的高度关注。

---

## 55. 我们呼吁国会保护开源和开放权重人工智能

**原文标题**: We call upon Congress to protect open source and open-weight A.I.

**原文链接**: [https://openintelligence.foundation/protect-open-models/](https://openintelligence.foundation/protect-open-models/)

本文是一封致美国国会的公开信与请愿书。签署者指出，近期一系列AI相关立法及拟议的《TRACE法案》对科研自由、竞争力和宪法第一修正案赋予的言论及获取知识的自由构成了严重威胁。信件强调AI模型权重属于表达形式，开源AI对消费者、学生、科研人员和中小企业至关重要。呼吁国会拒绝强制身份登记的法案，保护开源创新、言论自由与知识的自由流动。

---

## 56. 我找到了管理课堂手机的方法

**原文标题**: I figured out how to handle cell phones in my classroom

**原文链接**: [https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved)

作者分享了自己在课堂上成功管理学生手机使用的有效方法。通过制定明确的规则、改变课堂互动方式以及引导学生自主克制，作者解决了手机分散学生注意力的问题，从而提升了教学质量和课堂参与度。这一方法既尊重了学生，又维持了良好的课堂纪律。

---

## 57. 使用大语言模型实现极速无损压缩

**原文标题**: Way faster lossless compression with LLMs

**原文链接**: [https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/)

本文介绍了 Voyage AI 推出的使用大语言模型（LLM）进行无损数据压缩的新方法。该技术通过结合大模型的预测能力与先进的算术编码算法，在保持完全无损的前提下，大幅提升了压缩速度和压缩比，为大规模数据传输和存储提供了更高效的解决方案。

---

## 58. 人工智能曾经很便宜，直到我们无法离开它

**原文标题**: AI was cheap until we couldn't work without it

**原文链接**: [https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/)

本文探讨了人工智能服务从早期免费或低价普及到如今限制收紧、成本飙升的现象。随着AI深度嵌入个人工作与企业日常，用户对它的依赖度不断加深。然而，各大AI厂商近期纷纷修改使用规则，引入共享配额和计算限制，导致同样的订阅费用能完成的工作量大幅减少。透明度的缺失使得用户难以准确评估每次订阅究竟能换取多少实际生产力，而超额使用的高昂代价更凸显了AI从“尝鲜工具”转变为“生存刚需”后带来的隐形成本。

---

## 59. 好莱坞著名金牌龙套演员艾尔·梁逝世，享年74岁

**原文标题**: Al Leong, 'Most Killed Man in Hollywood,' Dies at 74

**原文链接**: [https://www.usatoday.com/story/entertainment/movies/2026/12/12/al-leong-lethal-weapon-death/93209494007/](https://www.usatoday.com/story/entertainment/movies/2026/12/12/al-leong-lethal-weapon-death/93209494007/)

被誉为“好莱坞被杀死次数最多的人”的著名演员兼特技人艾尔·梁（Al Leong）于2026年12月12日去世，享年74岁。他曾在《致命武器》《虎胆龙威》等多部经典动作电影中出演反派并贡献了众多标志性的银幕“死亡”场景，深受影迷喜爱。

---

## 60. 封锁所有隧道是打击了错误的人

**原文标题**: Blocking every tunnel blocks the wrong people

**原文链接**: [https://ngrok.com/blog/suspend-the-abuser](https://ngrok.com/blog/suspend-the-abuser)

文章反驳了某些安全服务商试图通过在DNS层面全面封锁ngrok和Cloudflare Tunnel等隧道服务的做法。作者以ngrok为例，指出攻击者确实会滥用隧道，但通过“一刀切”封锁整个合法开发者工具并不合理。ngrok经过多年演进，通过强制绑定账号、限制匿名HTML访问、签署二进制文件、过滤可抛弃邮箱、提供固定开发域名以及优化TCP地址复用等一系列组合拳，成功实现了对恶意用户的精准溯源和封号。事实证明，打击滥用的关键在于“能否对违规账号进行追责并封禁”，而不是将所有安全隧道一棒子打死。

---

## 61. 计算二的幂的模逆元

**原文标题**: Computing an inverse modulo a power of two

**原文链接**: [https://www.jeremykun.com/2026/12/15/computing-an-inverse-modulo-a-power-of-two/](https://www.jeremykun.com/2026/12/15/computing-an-inverse-modulo-a-power-of-two/)

本文探讨了如何高效计算一个奇数模二的幂的乘法逆元。与使用余数除法的扩展欧几里得算法不同，该算法无需除法运算，而是利用了类似数值分析中牛顿-拉弗森方法的公式。通过数学归纳法证明了该算法的正确性，其核心原理源于数学家库尔特·亨瑟尔提出的“亨瑟尔引理”（Hensel's lemma），用于将模素数（或素数的幂）的根“提升”到更高幂次。该方法在符号计算、密码学及高效模运算中有着广泛应用。

---

## 62. 使用体积光线步进渲染实时梦幻云景

**原文标题**: Real-time dreamy Cloudscapes with Volumetric Raymarching

**原文链接**: [https://blog.maximeheckel.com/posts/real-time-cloudscapes-with-volumetric-raymarching/](https://blog.maximeheckel.com/posts/real-time-cloudscapes-with-volumetric-raymarching/)

本文介绍了如何利用体积光线步进（Volumetric Raymarching）技术在实时渲染中生成梦幻般的3D云景。文章探讨了体积渲染与传统表面光线步进的区别，说明了如何通过反转符号距离场（SDF）来表示体积密度，并结合分形布朗运动（FBM）与噪声函数塑造出有机且自然的云朵形状。最后，文章指出添加光照和阴影是提升云层真实感的核心步骤，为三维图形开发提供了宝贵的实践指南。

---

## 63. Anthropic与OpenAI的SDK让我的Go程序暴增75MB

**原文标题**: The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB

**原文链接**: [https://jo3-l.dev/posts/chonky-sdk/](https://jo3-l.dev/posts/chonky-sdk/)

作者开发了一个使用大模型API的Go项目，发现编译后的二进制文件超过100MB，其中75MB来自Anthropic和OpenAI的SDK。深入分析表明，原因有二：一是项目中使用了Go标准库的`html/template`，触发了运行时反射，导致Go链接器保守地禁用了全局死代码消除（DCE）；二是这两个SDK大量使用自动生成的代码，并在`init`函数中注册联合类型，导致未使用的代码也被强制加载。尽管存在Go链接器自身的局限性，但作为头部AI企业，其SDK臃肿的问题仍亟待改善。作者最终通过直接发送HTTP请求解决了该问题。

---

## 64. Show HN：Undertone – 使用近超声波的离线加密消息应用

**原文标题**: Show HN: Undertone – Offline encrypted messaging using near-ultrasonic sound

**原文链接**: [https://sparkyniner.github.io/undertone/](https://sparkyniner.github.io/undertone/)

Undertone 是一款利用近超声波声音在附近手机之间传输公开帖子的离线加密消息应用。在无需Wi-Fi或移动数据的情况下，手机可通过麦克风以声音形式交换、签名并转发帖子。应用支持多种传输速度、频段调节（包括超声波和可听声音）、防干扰检测、范围测试以及私密文本压缩。用户可管理设备存储、设置显示名称、建立信任关系、屏蔽用户或重置设备身份与数据。

---

## 65. ZRuby：一个用 Zig 语言实现的 Ruby 解释器

**原文标题**: ZRuby: A Ruby Implementation in Zig

**原文链接**: [https://github.com/tenderlove/zruby](https://github.com/tenderlove/zruby)

ZRuby 是一个使用 Zig 语言编写的 Ruby 实现，底层采用 Prism 解析器和 MMTk 垃圾回收器。其内部对象关系与 CRuby 类似，但编译器采用了优化设计，旨在为大型 Ruby 应用提供高性能。项目通过取舍部分语言特性以换取速度，目前已支持 Ruby 4.1 的核心子集、绿色线程、Ractors 并行及静态类型注解，未来计划通过 AOT 编译和预测性 JIT 进一步提升性能。

---

## 66. Media Search：安卓端离线语义搜索应用

**原文标题**: Show HN: Media Search – Offline semantic search for Android (EmbeddingGemma 2)

**原文链接**: [https://github.com/sohamw03/media-search](https://github.com/sohamw03/media-search)

Media Search 是一款运行在安卓设备上的独立语义搜索应用，支持完全离线对本地媒体库建立索引。用户可通过自然语言文本、语音、相似照片/文档或相机拍摄进行多模态搜索，覆盖照片、视频、音频及各类常见文档。应用基于 EmbeddingGemma 2 模型和 LiteRT-LM 在本地完成嵌入计算，具备后台断点续传索引、文件夹管理、GPU加速及 Material 3 现代化界面，开源且采用 Apache 2.0 许可证。

---

## 67. Gemini Decision 2：全新前沿决策模型发布

**原文标题**: Gemini Decision 2

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

Google DeepMind正式发布Gemini Decision 2，这是一款在人工智能分析决策指数中处于领先地位的全新决策模型。它支持原生文本、图像、音频、视频和PDF，运行速度比前代更快，准确率更高，且无需输出标记费用。该模型输入价格为每1M标记0.10美元，广泛适用于长文本评估、图像视频判断、多步骤推理及智能体路由等场景，现已在Google AI Studio和Gemini企业版中推出。

---

## 68. 拥有2 Gbps光纤为何YouTube还会卡顿？

**原文标题**: Why Is YouTube Buffering on My 2 Gbps Fiber?

**原文链接**: [https://cabrinha.engineering/writing/why-is-youtube-buffering/](https://cabrinha.engineering/writing/why-is-youtube-buffering/)

本文探讨了为什么在使用高达 2 Gbps 的超高速光纤网络时，观看 YouTube 视频仍然会出现缓冲卡顿现象。文章可能分析了网络瓶颈、ISP 路由、YouTube 服务器限流、DNS 解析以及本地设备性能等多方面原因，并探讨了如何排查和解决这一反常的技术问题。

---

## 69. 加拿大政府数字中断应急指南

**原文标题**: Canadian Government's Digital disruption checklist

**原文链接**: [https://www.cyber.gc.ca/en/guidance/digital-disruption-checklist](https://www.cyber.gc.ca/en/guidance/digital-disruption-checklist)

本文提供了应对数字技术中断的实用清单，帮助家庭做好准备。核心内容包括：保护电子设备（使用强密码、启用多因素认证和定期备份）；做好财务准备（准备现金和打印重要账单）；制定家庭计划（约定联络人和集合地点）；保留纸质关键记录；防范诈骗和虚假信息；测试应急准备能力；并在中断结束后检查账户安全和反馈诈骗。建议家庭储备至少72小时的应急物资，增强社区韧性。

---

## 70. 通过Arm推进模型硬件标准

**原文标题**: Advancing the Model Hardware Standard with Arm

**原文链接**: [https://www.anthropic.com/news/model-hardware-standard-arm](https://www.anthropic.com/news/model-hardware-standard-arm)

Anthropic、HHMI Janelia与计算平台公司Arm合作，将模型硬件标准（MHS）推广至传感器和机器人等更广泛的设备。MHS允许AI代理通过单一接口安全操作物理设备。Arm协助构建了该标准的网络功能，使其能支持大规模设备集群及内存和电力受限的边缘设备。目前，英飞凌、恩智浦、优傲机器人、AWS和甲骨文等硬件与云服务商正将MHS集成到其产品中。未来，该标准将开源，以便所有硬件构建者将设备连接至AI代理。

---

## 71. 多伦多批准实施为期一年的数据中心暂停令

**原文标题**: Toronto approves one-year data centre moratorium

**原文链接**: [https://dcnnmagazine.com/news/toronto-approves-one-year-data-centre-moratorium/](https://dcnnmagazine.com/news/toronto-approves-one-year-data-centre-moratorium/)

多伦多市已正式批准一项为期一年的数据中心建设暂停令。与此同时，ION Video公司成功获得了在美国本土开展数据中心测试项目的机会。该禁令将对当地数据中心的规划与发展产生阶段性影响。

---

## 72. 单一指令集计算机（OISC）

**原文标题**: A one-instruction set computer (OISC)

**原文链接**: [https://en.wikipedia.org/wiki/One-instruction_set_computer](https://en.wikipedia.org/wiki/One-instruction_set_computer)

单一指令集计算机（OISC）是一种仅使用一条指令的抽象机器，无需机器语言操作码。在拥有无限资源和精心选择单条指令的前提下，它具备与传统多指令计算机相同的通用计算能力。OISC主要分为位操作机器、传输触发架构和基于算术的图灵完备机器三大类。最常见的实现形式包括基于减法并进行条件跳转的指令（如 subleq 和 subneg）。尽管指令极其单一，OISC 仍可通过代码组合实现复杂的算术、逻辑和分支操作，甚至能够运行操作系统与编译器。

---

## 73. Health100 个人健康记录隐私政策与安全须知

**原文标题**: Privacy and Security Notice: Health100 Personal Health Records Privacy Policy

**原文链接**: [https://www.health100.com/phr_privacy_policy](https://www.health100.com/phr_privacy_policy)

本文是 Health100 平台的个人健康记录隐私政策与安全须知。Health100 致力于重塑医疗保健服务，在为用户提供健康管理和记录服务的同时，高度重视并保护用户的个人隐私与数据安全，确保用户的健康信息在采集、存储及使用过程中的保密性与合规性。

---

## 74. 飞行FPV穿越机指南

**原文标题**: Path to Flying FPV Quads

**原文链接**: [https://spaq.in/blog/pov-fpv-path](https://spaq.in/blog/pov-fpv-path)

这篇文章为想要学习和精通第一人称视角（FPV）穿越机飞行的爱好者提供了一条清晰的学习路径。文章主要涵盖了从选择合适的模拟器进行零风险练习、购买或组装第一台入门级穿越机、了解基础飞行原理与安全规范，到逐步掌握高级特技飞行技巧的完整过程，帮助新手少走弯路，快速享受FPV飞行的乐趣。

---

## 75. Sprites 2 新特性与迁移指南

**原文标题**: Sprites 2

**原文链接**: [https://docs.fly.io/sprites/sprites-2/overview](https://docs.fly.io/sprites/sprites-2/overview)

Sprites 2 是在全新基础设施上重建的版本，带来每服务 URL、内部网络、检查点 Fork、自定义容器镜像及更严格的出口策略等新特性。本文介绍了 Sprites 2 与旧版的区别、组织开启升级的方法、API 调用规范、使用限制及计费规则。目前仅支持美国弗吉尼亚（iad）区域，组织管理员可在 Fly.io 仪表盘中开启升级或创建独立组织。

---

## 76. Fibmalloc：全新的快速通用内存分配器

**原文标题**: Fibmalloc, the new fastest general-purpose memory allocator

**原文链接**: [https://github.com/rfgplk/fibmalloc](https://github.com/rfgplk/fibmalloc)

Fibmalloc是一个基于斐波那契数列的低延迟、独立且仅包含头文件的C++23内存分配器，专为游戏引擎、服务器和计算工作线程设计。它对小对象采用固定步长运行机制，对页面级分配采用斐波那契伙伴分配器。其主要特点包括：支持每个工作线程的竞技场、跨线程释放的收件箱与位图溢出、写入预填充窗口、保护页及带外元数据、堆检查以及libc符号直接替换。Fibmalloc提供极佳的预测内存需求性能，支持amd64、i386、ARMv7和AArch64等架构。

---

## 77. Lyria 4：将音乐生成演变为共同创作

**原文标题**: Lyria 4: Evolving music generation into co-production

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)

谷歌发布全新音乐模型Lyria 4，旨在像录音室搭档一样与音乐人合作。它具备深厚的音乐理解力，能在生成前规划结构化歌曲大纲。用户可使用自己的音频录音（如哼唱或乐器音轨）作为起点，实现局部段落重写、分轨替换和风格转换，并支持多语言歌词翻译及长达五分钟的高品质音频创作。该模型现已逐步在Google Flow Music、Gemini API、Google AI Studio及Gemini应用中推出，并通过SynthID技术确保生成内容的透明度与版权合规。

---

## 78. 医院关停通过分流患者降低了死亡率

**原文标题**: Hospital closures cut patient mortality by shifting patients to better hospitals

**原文链接**: [https://www.aeaweb.org/articles?id=10.1257/aer.20231366](https://www.aeaweb.org/articles?id=10.1257/aer.20231366)

本文评估了常用医院质量指标的有效性，研究了医院关停将大量患者重新分配到不同质量医院的因果效应。基于二十多年来超过3000万联邦医疗保险患者的数据，研究发现，医院质量指标对死亡率和再入院率因果影响的高估幅度小于10%，但对住院费用和住院天数影响的高估幅度接近40%。总体而言，医院关停通过将患者分流至更高质量的医院，平均降低了患者的死亡率，但该效应在不同情况下存在较大差异。

---

## 79. 神奇的Shell历史记录工具：Atuin

**原文标题**: The 'magical' Shell history: Atuin

**原文链接**: [https://swissmakers.ch/en/shell-history-atuin/](https://swissmakers.ch/en/shell-history-atuin/)

Atuin是一款强大的开源Shell历史记录工具，它用SQLite数据库替换了传统的Shell历史文件，记录命令、目录、执行时间、返回码等丰富上下文。支持zsh、bash、fish等多种Shell，提供模糊搜索、终端用户界面（TUI）、统计分析及端到端加密的多机同步功能，能显著提升Linux终端操作效率。

---

## 80. 波士顿郊外猫头鹰袭击事件持续

**原文标题**: Owl attacks persist outside Boston, despite capture of top suspect

**原文链接**: [https://www.nytimes.com/2026/12/10/us/owl-attacks-brookline-massachusetts.html](https://www.nytimes.com/2026/12/10/us/owl-attacks-brookline-massachusetts.html)

尽管头号“嫌疑犯”猫头鹰已被捕，但美国马萨诸塞州布鲁克兰地区的猫头鹰袭人事件依然持续发生。当地居民和游客出行时仍面临被猫头鹰攻击的风险，相关部门和专家正在密切关注并试图找出持续袭击的原因。

---

## 81. 鲁特尼克在美韩峰会前曾要求获得三星15%股份

**原文标题**: Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit

**原文链接**: [https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b)

无法访问文章链接。

---

## 82. DeepSeek 模型版本更新与 API 演进日志

**原文标题**: DeepSeek-v4.1-Flash-1214

**原文链接**: [https://api-docs.deepseek.com/zh-cn/updates/](https://api-docs.deepseek.com/zh-cn/updates/)

本文记录了 DeepSeek 系列模型（如 DeepSeek-V4.1-Flash-1214 及历代版本）的更新日志与 API 演进。重点介绍了新模型在性能、自动电脑操作（Computer Use）、并行工具调用及多模态能力上的显著提升，开放了全家桶应用 API（含联网搜索、文件输入、阅读链接等功能），并调整了相关定价与接口策略。

---

## 83. 人工智能模型能进行创造性思考吗？科学家用假宇宙寻找答案

**原文标题**: Can AI models think creatively? Scientists fed them fake universes to find out

**原文链接**: [https://www.simonsfoundation.org/news/can-ai-models-think-creatively-scientists-fed-them-fake-universes-to-find-out/](https://www.simonsfoundation.org/news/can-ai-models-think-creatively-scientists-fed-them-fake-universes-to-find-out/)

为了测试人工智能大语言模型是否具备基于新观测提出创新物理理论的创造性思考能力，科学家团队设计了一项实验。他们向16个大模型输入了22个物理定律截然不同的模拟世界，让模型通过实验找出这些规律。结果显示，顶级模型在面对简单引力时表现优秀，但在处理暗物质、额外维度或膨胀宇宙等复杂世界时普遍遭遇困难。不过，新一代模型展现出了显著进步，能够更好地设计信息丰富的实验并修正假设。这项研究旨在未来帮助天体物理学家规划实验并分析海量宇宙观测数据。

---

## 84. AMDA：在AMD GPU上无需ROCm直接运行CUDA二进制文件

**原文标题**: Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)

**原文链接**: [https://github.com/cleett/amda](https://github.com/cleett/amda)

AMDA是一个纯Rust编写的GPU运行时与编译器，允许在AMD GPU上直接运行未经修改的NVIDIA CUDA二进制文件，彻底摆脱了对ROCm、nvcc及外部Crate的依赖。它通过LD_LIBRARY_PATH注入兼容层，直接与Linux内核（/dev/kfd等）交互。核心优势包括：无需重新编译CUDA程序、内置原生JIT速度、多项性能表现优于官方ROCm栈，并通过了多款AMD Instinct GPU（如MI300X）的实机验证，支持大语言模型高效运行。

---

## 85. Show HN：LocalGPT——连接本地大模型服务器的移动端应用

**原文标题**: Show HN: LocalGPT – a ChatGPT-style iOS/Android app for your own LLM server

**原文链接**: [https://github.com/yazinsai/localgpt](https://github.com/yazinsai/localgpt)

LocalGPT 是一款适用于 iOS 和 Android 的类 ChatGPT 应用，允许用户在自己的硬件设备上运行大模型，并通过手机进行对话。它支持 Ollama、LM Studio 等兼容 OpenAI 的服务器。用户只需在电脑上运行网关并扫描二维码即可完成配对。该应用支持语音交互、文件处理、对话搜索、隐私私密聊天等功能，并可通过可选服务实现网页搜索和图像生成。项目开源，采用 MIT 协议。

---

## 86. 为什么科学家无法重现斯特拉迪瓦里小提琴的声音

**原文标题**: Why scientists can't recreate the sound of Stradivarius violins

**原文链接**: [https://www.openculture.com/2026/12/why-scientists-cant-recreate-the-sound-of-stradivarius-violins-the-mystery-of-their-inimitable-sound.html](https://www.openculture.com/2026/12/why-scientists-cant-recreate-the-sound-of-stradivarius-violins-the-mystery-of-their-inimitable-sound.html)

本文探讨了科学家为何至今无法完美复制斯特拉迪瓦里小提琴独特音色的原因。尽管研究人员长期从形状、材料、物理和化学成分等多维度进行分析，但斯特拉迪瓦里所处的特殊时空环境无法被复制。其音色秘密源于多重不可控因素的结合：包括取材自欧洲小冰期时期生长缓慢的高山云杉，以及当年为了防止虫灾而对木材进行化学处理的偶然工艺。这些独特的历史与自然条件，造就了无可替代的乐器之声。

---

## 87. 被认为是年龄最大的野生鸟类威斯姆在夏威夷被发现

**原文标题**: Wisdom, believed to be the oldest wild bird, spotted on Hawaiian island

**原文链接**: [https://apnews.com/article/albatross-oldest-bird-hawaiian-islands-646731ead82f0d3abb03ade0481284b4](https://apnews.com/article/albatross-oldest-bird-hawaiian-islands-646731ead82f0d3abb03ade0481284b4)

美联社报道称，被称为世界上年龄最大的已知野生鸟类——一只名叫“威斯姆”（Wisdom）Laysan信天翁，近日在夏威夷群岛再次被观测到。这只雌性信天翁属于黑脚信天翁的近亲，至少已有70多岁高龄。它的再次出现让生物学家和野生动物保护人员感到惊喜，对研究海鸟寿命具有重要价值。

---

## 88. 《沙丘2》34年后：即时战略游戏的基石

**原文标题**: Dune II 34 Years Later the Foundation of RTS (LGR) [video]

**原文链接**: [https://www.youtube.com/watch?v=LIFDTUnAqcY](https://www.youtube.com/watch?v=LIFDTUnAqcY)

本文是一篇关于经典即时战略游戏《沙丘2》的回顾与介绍。视频探讨了该游戏在推出34年后的深远影响，分析了它如何确立并奠定了现代即时战略游戏（RTS）的核心玩法与基础框架，成为游戏史上的里程碑之作。

---

## 89. 大模型时代的Go语言贡献

**原文标题**: Go Contributions in the LLM Era

**原文链接**: [https://go.dev/blog/llm-era](https://go.dev/blog/llm-era)

随着生成式AI和大型语言模型（LLM）的普及，Go开源项目面临着贡献激增但维护者工作量不堪重负的问题。为保证软件质量、可维护性及代码简洁性，Go团队强调人工审查与责任担当的重要性。新政策规定：贡献者必须在提交前对代码和文档进行自我审查并完全理解；AI工具不得列为共同作者；Bug报告与修改需说明实际影响；CL描述需包含手写的精炼总结。若贡献不符合要求，维护者可能会直接关闭。该政策旨在遏制低质量的AI生成内容，维护开源社区的契约与活力。

---

## 90. DeepSeek Flash 在人工智能分析编码智能体指数上提升 12 分

**原文标题**: New DeepSeek Flash gains 12 points on the Artificial Analysis Coding Agent Index

**原文链接**: [https://twitter.com/ArtificialAnlys/status/2133008110524805444](https://twitter.com/ArtificialAnlys/status/2133008110524805444)

根据 Artificial Analysis 的数据，DeepSeek V4.1 Flash 1214 在人工智能分析编码智能体指数（Artificial Analysis Coding Agent Index）上上涨 12 分，达到 49 分，与 Kimi K3.1 Pro 并列成为顶尖的开源权重模型。该模型总参数量为 552B（激活 16B），相比 Kimi 成本优势明显，每项任务仅需 0.43 美元。其分数的显著增长主要由 Terminal-Bench 4.1 的表现驱动，准确率从 28% 提升至 54%。

---

## 91. Skydive：让AI以超越思维的速度操控电脑

**原文标题**: Skydive

**原文链接**: [https://openai.com/index/meet-skydive/](https://openai.com/index/meet-skydive/)

OpenAI推出全新电脑操作界面Skydive，支持通过语音或文字将想法实时转化为电脑上的实际操作，速度比现有ChatGPT电脑使用功能快10倍以上。Skydive基于GPT-6模型，能够直接观看桌面实时视频流、操控应用并与用户进行音视频协作。该功能目前已向macOS端ChatGPT Pro及Business Premium用户推出，具备实时安全防护与隐私保护机制，旨在开启人机协作新时代。

---

## 92. 苹果延长与美光合作在美国生产内存

**原文标题**: Apple extends long-running partnership with Micron to fabricate RAM in the US

**原文链接**: [https://appleinsider.com/articles/26/12/16/apple-extends-long-running-partnership-with-micron-to-fabricate-ram-in-the-us](https://appleinsider.com/articles/26/12/16/apple-extends-long-running-partnership-with-micron-to-fabricate-ram-in-the-us)

苹果公司宣布延长与美光科技（Micron）的长期合作伙伴关系，计划在美国本土制造RAM（随机存取存储器）。这一举措不仅深化了双方在硬件供应链上的合作，也顺应了近年来科技巨头将关键芯片制造环节迁回美国本土的趋势，有助于增强苹果供应链的安全性和韧性。

---

## 93. GPT-6.3 Astra在视频创作与3D建模中表现惊艳

**原文标题**: GPT-6.3 Astra is a beast at video creation and 3D modeling

**原文链接**: [https://simonwillison.net/2026/Dec/13/astra-is-a-beast/](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/)

OpenAI发布的GPT-6.3 Astra在2D、3D动画和建模方面展现出强大能力。它能结合静态图像生成模型与自定义C++、Python代码直接编写复杂动画引擎，高效产出高质量视频。同时，Astra在游戏项目升级、Blender三维建模及复杂场景渲染中也表现出色，引发广泛关注。

---

## 94. 美军士兵否认利用机密信息押注马杜罗行动获利

**原文标题**: US soldier denies using secret information to win bet on Maduro operation

**原文链接**: [https://www.bbc.com/news/articles/crn4keqj112po](https://www.bbc.com/news/articles/crn4keqj112po)

美国特种部队士兵加农·肯·范戴克因涉嫌利用军方机密信息在预测市场 Polymarket 上押注美军抓捕委内瑞拉总统马杜罗的行动并赢得逾40.9万美元而受审。他在纽约法院作证时否认自己的行为违法，坚称自己只是在赌博，且押注依据的是公开报道，并表示为40万美元冒险失去军方养老金和医疗福利并不合算。他面临非法使用机密信息谋利、窃取非公开政府信息、电信诈骗等多项指控。检察官已展示长达五天的证据，Polymarket 则表示曾向司法部举报并配合调查。

---

## 95. 我在高斯素数中发现了一只鸟

**原文标题**: I found a bird in Gaussian primes

**原文链接**: [https://garyrobinson.net/2026/12/09/gaussian-primes-and-the-moat-problem/](https://garyrobinson.net/2026/12/09/gaussian-primes-and-the-moat-problem/)

本文介绍了作者利用AI辅助编程，在高斯素数中找到了已知最长且步长为最小非平凡步（√2）的步数序列，包含27个连通的高斯素数及一条24步的路径。该发现属于1976年论文中理论预测的“大鸟”图案的一部分。作者回顾了48年前的大学毕业设计渊源，指出代码完全由AI设计编写且一次运行成功，相关代码与说明已开源。

---

## 96. 关于黑光调查结果的声明

**原文标题**: Statement on Blacklight Findings

**原文链接**: [https://www.ipd.uw.edu/2026/12/statement-on-this-weeks-blacklight-findings/](https://www.ipd.uw.edu/2026/12/statement-on-this-weeks-blacklight-findings/)

大卫·贝克就其论文中电子显微镜粒径分布和共聚焦成像荧光强度数据异常表示严重关切，并正进行彻底调查。他向读者和期刊致歉，感谢黑光指出问题。12月14日的更新指出，正调查NumPy生成数值引入的原因，并对手工重新测量的图2D相关粒径分布数据进行了更新和公布。合作实验室也正对荧光强度数据问题开展独立调查。

---

## 97. 这个权重并不带来快乐

**原文标题**: This weight does not spark joy

**原文链接**: [https://ianbarber.blog/2026/11/18/this-weight-does-not-spark-joy/](https://ianbarber.blog/2026/11/18/this-weight-does-not-spark-joy/)

本文探讨了大语言模型后训练中的一种新方法——删除微调（Deletion Tuning）。研究表明，通过对门控线性单元的门权重进行稀疏掩码处理（即仅将部分权重置零或调整），其效果可媲美甚至在某些任务上优于全量微调（FFT）和LoRA，同时对基础模型原有能力的负面影响更小、遗忘更少。实验发现，尽管不同随机种子产生的具体被删除权重差异较大，但这种极其稀疏的权重删除策略确实能有效调整模型行为。

---

## 98. 循环工程原则：构建自主AI系统的指南

**原文标题**: Principles of Loop Engineering

**原文链接**: [https://jonathannen.com/principles-of-loop-engineering/](https://jonathannen.com/principles-of-loop-engineering/)

本文介绍了循环工程的核心原则，旨在设计能让AI自主工作、评估结果并进行修正的迭代系统。文章指出，实现高效循环需要明确且可测量的目标、容忍一定程度的回归，并遵循八大实用原则：设置背压防止队列拥堵、避免循环间的依赖震荡、闭环收集实际反馈、为每个循环赋予单一可测目的、将测试与控制工具纳入代码库管理、赋予循环删除代码的能力、缩短反馈周期以保持系统稳定，以及通过监督循环来更新指令，从而实现可持续的自动化演进。

---

## 99. OpenAI Jalapeño：每瓦性能达

**原文标题**: OpenAI Jalapeño: up to 17x Rubin's performance per watt

**原文链接**: [https://inferencex.semianalysis.com/news/2026-12-14-agentx-jalapeno-muse-spark](https://inferencex.semianalysis.com/news/2026-12-14-agentx-jalapeno-muse-spark)

OpenAI Jalapeño芯片在运行Muse Spark 1.3/Open 816B（AgentX FP4）时，每兆瓦额定公用电力可提供2210万token/秒的吞吐量，P90端到端延迟为4.36秒。相比之下，英伟达Vera Rubin NVL72芯片每兆瓦仅提供129万token/秒，延迟为4.39秒。该测试基于SemiAnalysis开源基准测试InferenceX，用于对比不同AI芯片的运行速度与成本。

---

## 100. 想要避免蚊虫叮咬？少喝啤酒并独自睡觉

**原文标题**: Want to avoid mosquito bites? Skip the beer and sleep alone

**原文链接**: [https://arstechnica.com/culture/2026/12/mosquitoes-seem-to-have-a-taste-for-people-who-party-hard/](https://arstechnica.com/culture/2026/12/mosquitoes-seem-to-have-a-taste-for-people-who-party-hard/)

一项发表在《PLOS被忽视的热带疾病》上的最新研究发现，啤酒饮用者、大麻使用者、与他人同床共枕者以及不涂防晒霜的人更容易吸引蚊子。研究人员在荷兰的一次音乐节上招募了465名参与者进行实验，通过让蚊子闻参与者手臂的气味来观察其反应。结果显示，蚊子更偏爱“享乐主义者”，而防晒霜则对蚊子有一定的驱避效果。尽管研究存在一定局限性，但科学家建议，若想减少蚊虫叮咬，可以适量少喝啤酒、多涂防晒霜、避免使用大麻并独自睡眠。

---

