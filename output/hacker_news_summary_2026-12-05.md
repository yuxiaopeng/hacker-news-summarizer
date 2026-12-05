# Hacker News 热门文章摘要 (2026-12-05)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. RSS 依然好用

**原文标题**: RSS Still Works

**原文链接**: [https://toolbox.rss.here.now/](https://toolbox.rss.here.now/)

本文介绍了 Feedly 作为目前最大的托管式 RSS 阅读器，提供免费的基础版本。它界面干净、运行速度快，并内置了名为 Leo 的人工智能辅助功能，非常适合用于内容监控与研究，免费版最多支持订阅 100 个信息源。

---

## 2. Anthropic与OpenAI关于密码学最新进展的联合声明

**原文标题**: Joint statement from Anthropic and OpenAI on recent advances in cryptography

**原文链接**: [https://www.anthropic.com/news/joint-statement-cryptography](https://www.anthropic.com/news/joint-statement-cryptography)

Anthropic与OpenAI的研究人员在测试未发布模型时，各自发现了保护互联网的底层密码学数学弱点。这些弱点一直存在，不影响NIST后量子标准，也对公众无即时威胁。两家公司已迅速向美国政府报告，并积极配合。双方强烈支持加速向后量子密码学过渡，计划将自身系统的迁移时间大幅提前至2027年上半年。同时，两家公司已限制相关发现的访问、收紧模型安全并加强防护，以防被利用产生新攻击，并强调放慢合法研究无法阻止敌对者做出类似发现。

---

## 3. 巴西就YouTube假AI医生向谷歌索赔

**原文标题**: Brazil Sends Google the Bill for YouTube's Fake AI Doctors

**原文链接**: [https://latinamericanpost.com/business-and-finance/brazil-sends-google-the-bill-for-youtubes-fake-ai-doctors/](https://latinamericanpost.com/business-and-finance/brazil-sends-google-the-bill-for-youtubes-fake-ai-doctors/)

巴西政府因YouTube平台上泛滥的“假AI医生”及其传播的虚假医疗信息，正式向谷歌开出罚单并要求赔偿。这些虚假视频利用人工智能技术冒充专业医生，推广未经证实的治疗方法和伪科学，严重误导消费者并威胁公众健康。巴西监管机构认为谷歌未能有效履行平台审核与监管责任，未能及时清除有害内容，因此决定采取法律与经济制裁措施，迫使科技巨头加强对平台上AI生成内容的管控。

---

## 4. OpenBridge：工业用户界面的现代标准

**原文标题**: OpenBridge, a modern standard for industrial UIs

**原文链接**: [https://www.openbridge.no](https://www.openbridge.no)

OpenBridge是一个开源的设计系统与指南，旨在为海事及工业场所构建安全、高效且可扩展的用户界面。它为设计师提供全面的设计工具包、结构化的代码库、专用的图标集以及真实的设计案例。OpenBridge的价值在于降低成本、增强安全性、加速学习曲线并面向未来。其界面简单清晰、美观，能加速设计流程，便于向开发者交付，且具备模块化、可扩展性并符合相关法规标准。

---

## 5. DKIM生逢不幸与CVE-2008-0166漏洞二十周年

**原文标题**: DKIM was introduced at a unlucky time; or, happy 20 years of CVE-2008-0166

**原文链接**: [https://dreamstation.systems/personal/dkimdebian.html](https://dreamstation.systems/personal/dkimdebian.html)

2006至2008年间，Debian系统的OpenSSL存在严重漏洞，导致随机数生成器仅能产生有限的密钥。DKIM邮件签名标准恰在此期间推出，许多服务器使用受影响的Debian系统生成了DKIM密钥。由于DKIM通常不强制轮换密钥，至今全球前百万域名中仍有96个在使用这一漏洞密钥，攻击者可伪造其邮件。此外，还发现私钥泄露、发布在DNS中以及密钥位数过短等多类安全问题。

---

## 6. 我将归档GTK绑定项目

**原文标题**: I'm Archiving the GTK Bindings

**原文链接**: [https://forum.crystal-lang.org/t/im-archiving-the-gtk-bindings/9601](https://forum.crystal-lang.org/t/im-archiving-the-gtk-bindings/9601)

作者因个人喜好曾为Crystal语言开发GTK绑定以编写Linux/Gnome桌面应用，以避免C语言繁琐的字符串处理。然而，随着AI编程的普及，作者发现使用AI编写和维护功能不全、存在Bug的绑定项目已无意义。既然自己熟悉C语言且AI能高效生成清晰的C代码，直接用C写应用更合理。因此，作者决定归档该项目，感谢所有贡献者。同时，作者表示仍会继续在Web开发中使用并推荐Crystal语言。

---

## 7. OpenSSH将默认生成的密钥类型切换为ECDSA NISTP384

**原文标题**: OpenSSH: "switch default key type generated to ECDSA NISTP384"

**原文链接**: [https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8)

OpenSSH源码文件`ssh-keygen.c`进行了更新，将默认生成的密钥类型（`DEFAULT_KEY_TYPE_NAME`）从之前的`ed25519`更改为`ecdsa`。同时，ECDSA密钥的默认位数（`DEFAULT_BITS_ECDSA`）也从256位提升至384位，即采用NIST P-384标准，从而增强了默认生成的加密密钥的安全性。

---

## 8. Mistral Vibe：针对复杂代码库的编码智能体

**原文标题**: Mistral Vibe: The coding agent for chonky codebases

**原文链接**: [https://mistral.ai/products/vibe/](https://mistral.ai/products/vibe/)

Mistral Vibe 是一款专为长期复杂任务设计的 AI 编码智能体。本文通过一个真实的云安全应急响应案例，展示了 Vibe 如何自动诊断服务端的 SSRF 漏洞（如攻击者利用预览抓取服务窃取 AWS 凭证）、检索代码库并完成安全修复。Vibe 能够自主编写不安全目标的拦截逻辑、手动处理重定向、绑定安全 IP 防止 DNS 重新绑定，并编写回归测试、提交 Pull Request。该工具支持跨代码库编写、测试和部署，提供免费版、专业版、团队版和企业版，赋能开发者高效完成日常编码与复杂安全修复。

---

## 9. 英国皇家学会出版分会2026年摄影大赛入围作品揭晓

**原文标题**: Royal Society Publishing Photography Competition Finalists 2026

**原文链接**: [https://royalsociety.org/journals/publishing-activities/photo-competition/2026-winners-runners-up/](https://royalsociety.org/journals/publishing-activities/photo-competition/2026-winners-runners-up/)

2026年英国皇家学会摄影大赛邀请全球科学家提交涵盖天文学、行为学、地球科学与气候学、生态与环境科学以及显微成像领域的作品。评委团从精细微米线、蝴蝶群落到蜘蛛网和北极冰山等众多参赛作品中评选出了获奖者与入围者。这些作品通过科学与艺术的结合，生动展现了自然界的奇妙现象、生态互动以及物理规律，记录了从微观结构到宏观天象的精彩瞬间。

---

## 10. 讨厌科幻的人也能看的科幻作品

**原文标题**: Science Fiction for People Who Hate Science Fiction

**原文链接**: [https://classicsofsciencefiction.com/2026/12/05/science-fiction-for-people-who-hate-science-fiction/](https://classicsofsciencefiction.com/2026/12/05/science-fiction-for-people-who-hate-science-fiction/)

本文探讨了为何某些科幻作品能打破圈层，受到不看科幻的普通大众喜爱。作者以《献给阿尔吉侬的花束》为例，认为当故事设定在当代、主角是普通人、且超现实元素不过于夸张时，最容易引发广泛共鸣。主流作家运用科幻元素或特定题材（如反乌托邦）也能扩大受众。随着现实日益科幻化，科幻作品需要演变，创作出更多像《献给阿尔吉侬的花束》那样能触动人心、催人泪下的故事。

---

## 11. 密码学进展传闻引发安全性担忧

**原文标题**: Cryptography rumors are getting more specific

**原文链接**: [https://www.johndcook.com/blog/2026/12/05/dlp-attack/](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)

近期关于密码学突破的传闻愈发具体，有猜测称新算法将N位椭圆曲线密钥的安全性从N/2位降至N/3位，而RSA未受影响。若传闻属实，常用的256位椭圆曲线密码（ECC）安全性将降至85位，虽远低于预期，但并未彻底失效，暴力破解成本约在1000万美元至10亿美元之间。比特币研究员建议资产低于1000万美元的用户暂无需采取行动。为应对这一变化，美国国家安全局（NSA）此前长期推荐的384位曲线（P-384）可恢复至128位的标准安全性。

---

## 12. 是的，P-256算法大概率已经崩溃了

**原文标题**: Yes, P-256 is probably cooked

**原文链接**: [https://www.int08h.com/post/how-cooked-are-your-keys/](https://www.int08h.com/post/how-cooked-are-your-keys/)

2026年12月初，密码学界迎来震动。多方消息与科技巨头的联合声明表明，经典椭圆曲线密码算法P-256（及Curve25519）可能已被人工智能驱动的新方法攻破，其安全性远低于原本依赖的128位标准。尽管具体技术细节尚未完全公开，但各大浏览器、云服务商及安全机构已开始加速淘汰P-256，转向P-384、RSA-3072以及后量子密码标准。这标志着密码学正面临前所未有的AI时代冲击。

---

## 13. 谷歌Play Integrity将替代操作系统拒之门外

**原文标题**: Google Play Integrity locks out alternative operating systems

**原文链接**: [https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems)

2025年1月，谷歌完全停用SafetyNet Attestation API，全面由Play Integrity API取代。该接口因依赖谷歌进行设备认证，导致运行GrapheneOS、LineageOS等替代操作系统的设备被大众汽车官方应用及欧盟数字身份钱包、年龄验证等政务软件屏蔽。谷歌将其定位为防范欺诈与滥用的工具，但GrapheneOS等开源项目反驳称，此举无关安全，而是谷歌排挤竞争对手、维护自身商业利益的手段。此外，行业内出现了统一认证等替代方案，摩托罗拉也于2026年宣布将与GrapheneOS合作推出未来智能手机。

---

## 14. 至少需要第三个移动操作系统选项

**原文标题**: The need for at least a third mobile OS option

**原文链接**: [https://blog.ovalerio.net/archives/3359](https://blog.ovalerio.net/archives/3359)

本文作者指出，当前移动设备领域由苹果iOS和谷歌Android两大闭环生态主导，用户和开发者正逐渐失去对设备和应用的控制权。与个人电脑的自由开放不同，移动端正变得愈发封闭与受限。考虑到现代生活对智能手机的高度依赖，我们迫切需要一个开源、支持多应用商店、注重互操作性且独立于大科技公司的第三大移动操作系统。作者认为，从零开始难度极大，最好的办法是将力量凝聚到现有的社区项目中，如SailfishOS、Nura（原PostmarketOS）和Ubuntu Touch，推动其中一个真正崛起以保障数字主权。

---

## 15. Anthropic公司未能践行其初衷

**原文标题**: Anthropic is not living up to its ideals

**原文链接**: [https://www.lesswrong.com/posts/Drj97tmuiWF3e9Xya/anthropic-is-not-living-up-to-its-ideals](https://www.lesswrong.com/posts/Drj97tmuiWF3e9Xya/anthropic-is-not-living-up-to-its-ideals)

无法访问文章链接。

---

## 16. 用持久内存增强自注意力机制

**原文标题**: All-Attention Transformer

**原文链接**: [https://arxiv.org/abs/1907.01470](https://arxiv.org/abs/1907.01470)

Transformer网络在语言建模和机器翻译中取得了重要进展，其核心在于能够捕获长距离依赖关系的自注意力层。基于此，本文提出了一种仅由注意力层组成的新模型。具体而言，我们在自注意力层中加入了持久内存向量，使其起到与前馈层相似的作用。通过这些向量，我们能够在不降低Transformer性能的前提下移除前馈层。评估结果表明，该模型在标准的字符和词级别语言建模基准测试中展现出了显著优势。

---

## 17. Verus与Lean中的面向证明编程比较

**原文标题**: Proof-oriented programming in Verus vs. Lean

**原文链接**: [https://willcrichton.net/notes/verus-lean-bitset/](https://willcrichton.net/notes/verus-lean-bitset/)

本文通过实现一个经过验证的位集（bitset）案例研究，对比了Verus（基于Rust）和Lean两种面向证明编程语言的异同。文章探讨了两者的底层原理、规范定义、数据结构不变量、包含性检查以及抽象模型映射。Lean凭借其无界自然数、丰富的辅助类型及自动化策略展现出简洁性，而Verus则直接将形式化验证与主流Rust系统编程结合，尽管需要更多的标注和显式转换，但它保留了原生语言特性与底层性能。两者代表了未来软件验证的重要发展方向。

---

## 18. 为什么不用 Rust 重写 ESLint？

**原文标题**: Why not rewrite ESLint in Rust?

**原文链接**: [https://github.com/eslint/eslint/discussions/21626](https://github.com/eslint/eslint/discussions/21626)

本文作者探讨了为何不使用 Rust 重写 ESLint。核心原因包括：团队全由业余时间的志愿者组成，缺乏重写项目所需的人力和精力；现有团队和贡献者精通 JavaScript，改用 Rust 将导致人才流失与学习成本激增；用 JavaScript 开发便于“自举”测试；现有的 JS 生态（插件、解析器等）若要在 Rust 中兼容难度巨大。此外，作者指出 JavaScript 本身并不慢，通过优化内存、避免反优化和低效路径，ESLint 的性能能得到显著提升。未来更倾向于通过 napi-rs 在局部引入 Rust 模块，而非全面重写。

---

## 19. 可验证奖励强化学习电子书

**原文标题**: Reinforcement Learning from Verifiable Rewards (eBook)

**原文链接**: [https://rlvrbook.com/](https://rlvrbook.com/)

本书探讨了强化学习自可验证奖励（RLVR）的核心概念，阐明了哪些奖励可被验证、它们的训练效果及该范式的优劣势。作者通过人机协作完成本书编写，内容由浅入深，前几章适合初学者，后续章节聚焦前沿研究。书中涵盖多轮修订记录、致谢及引用信息，旨在跟进该机器学习子领域的快速发展。

---

## 20. 人工智能驱动的诈骗经济：劝说知识与消费者脆弱性赋能

**原文标题**: AI-Driven Scam Economy: Persuasion Knowledge, Consumer Vulnerability Empowerment

**原文链接**: [https://journals.sagepub.com/doi/10.1177/10949968261487442](https://journals.sagepub.com/doi/10.1177/10949968261487442)

由于无法访问文章链接，无法获取该论文的具体内容。本文探讨了人工智能驱动下诈骗经济的兴起，分析了其对消费者劝说知识的挑战以及消费者脆弱性赋能的影响机制。人工智能技术不仅改变了诈骗手段的隐蔽性和个性化特征，也对数字时代消费者的防范意识和保护机制提出了新的要求。

---

## 21. OpenEMR电子健康记录平台遭遇密集攻击

**原文标题**: OpenEMR Electronic Health Record Platform Under Siege

**原文链接**: [https://www.vulncheck.com/blog/openemr-under-siege](https://www.vulncheck.com/blog/openemr-under-siege)

OpenEMR电子健康记录平台近期遭遇大规模网络攻击。VulnCheck的蜜罐实例显示，攻击者在CVE漏洞披露后24小时内便开始利用漏洞，实施数据库凭证窃取、Webshell部署、多架构植入物及SSH后门植入。此次攻击呈现出高度自动化与专业化特征，涵盖SQL注入、任意文件读写及命令注入等多种手段。然而，美国网络安全和基础设施安全局（CISA）的已知被利用漏洞（KEV）目录中尚未收录这些漏洞。研究人员呼吁相关医疗机构及用户立即更新系统、应用缓解措施，并谨慎将此类平台暴露于互联网。

---

## 22. 如何在机器学习博士阶段取得成功

**原文标题**: Just know stuff, or how to achieve success in a machine learning Ph.D (2023)

**原文链接**: [https://kidger.site/thoughts/just-know-stuff/](https://kidger.site/thoughts/just-know-stuff/)

本文作者分享了在牛津大学攻读数学博士学位期间取得显著成果的经验，核心观点是“掌握扎实的知识”。文章列举了机器学习、基础科学计算以及软件开发三个领域中博士生应当掌握的核心内容与技能。作者强调，深厚的技术功底、规范的代码编写能力以及对底层原理的深入理解，是识别平庸想法、产出创新成果并最终在学术界或工业界取得成功的关键。

---

## 23. OpenIDEA：用 Rust 重构的现代化 IDE

**原文标题**: OpenIDEA – The IDE you know, rebuilt in Rust

**原文链接**: [https://openidea.sh/en](https://openidea.sh/en)

OpenIDEA 是一款开源、采用 Apache 2.0 协议的跨平台集成开发环境（IDE），基于 Rust 语言使用原生桌面技术重新构建。它完美兼容用户熟悉的快捷键习惯（如 IntelliJ IDEA、VS Code 和 Eclipse），启动时间不到一秒，内存占用极低。具备全功能 IDE 特性，支持 60 多种语言、全局搜索、安全重构、运行调试、Git 及数据库工具、远程开发、AI 代理、WebAssembly 沙箱插件市场等。该项目完全免费，支持 macOS、Windows 和 Linux 系统。

---

## 24. FreeHand：让AI智能体自主决策的通用框架

**原文标题**: FreeHand

**原文链接**: [https://microsoft.github.io/FreeHand/](https://microsoft.github.io/FreeHand/)

本文介绍了FreeHand，一个基于“给模型shell、内存和计时器，其余由其自主决定”原则的通用智能体框架。主流框架的预设对弱模型是拐杖，对前沿模型却是枷锁。实验表明，在五个领域和三个前沿模型系列中，FreeHand在得分超越官方框架的同时，成本降低49%且运行更快。随着模型不断变强，最好的框架往往是决策最少的框架。

---

## 25. OpenAI mcpfs：MCP 文件系统工具

**原文标题**: OpenAI mcpfs: MCP Filesystem Tools

**原文链接**: [https://github.com/openai/mcpfs](https://github.com/openai/mcpfs)

mcpfs 是一个开发者演示工具，可将一个或多个 MCP 服务器公开为只读文件系统，支持通过 Linux FUSE 或 QEMU virtio-fs 进行本地或虚拟机挂载。用户能够使用常规 Unix 工具直接访问资源和技能文件，并将每个工具作为带有命名选项或 JSON 输入的 Shell 命令运行。该工具不支持生产环境，挂载时会立即处理目录，且对服务器有一定信任要求。

---

## 26. 持续重塑：按需适配的存储卷

**原文标题**: Continuous reinvention: Volumes that fit

**原文链接**: [https://www.allthingsdistributed.com/2026/12/continuous-reinvention-volumes-that-fit.html](https://www.allthingsdistributed.com/2026/12/continuous-reinvention-volumes-that-fit.html)

长期以来，云存储用户常因按预期增长预配存储卷而为闲置空间付费，且无法直接缩减卷容量，否则可能导致数据丢失。为此，AWS推出了Amazon EBS自适应卷（Adaptive Volumes），通过结合分区策略、底层定位系统以及块极速架构（Block Express）的间接寻址层，并借助TRIM等技术识别文件系统中的已删除数据，实现了按实际写入字节计费而非预配容量计费，从而有效降低存储成本。

---

## 27. NASA将Prithvi人工智能模型部署至轨道

**原文标题**: 13 Years' Data Fuels NASA's Prithvi AI Model

**原文链接**: [https://quantumzeitgeist.com/nasa-prithvi-ai-years-data/](https://quantumzeitgeist.com/nasa-prithvi-ai-years-data/)

美国宇航局（NASA）首次将地理空间基础人工智能模型Prithvi部署并运行在轨道上。该模型基于NASA“陆地卫星”与欧洲航天局“哨兵-2号”卫星13年的全球地球观测数据训练而成，成功在南澳大利亚州Kanyini卫星和国际空间站上执行了火灾烧伤痕迹、洪水范围及云层检测等高级分析。得益于开源策略，该模型无需将大量数据下载回地球即可在轨道上直接进行实时环境分析，大幅提升了灾害评估的响应速度，并显著节省了卫星通信带宽，加速了科学与技术的发展。

---

## 28. 数据中心硬件成犯罪分子盗窃新目标

**原文标题**: A growing number of heists target cargoes of kit for data centres

**原文链接**: [https://www.economist.com/united-states/2026/12/03/the-other-tech-smuggling-scheme](https://www.economist.com/united-states/2026/12/03/the-other-tech-smuggling-scheme)

随着人工智能和云计算的高速发展，全球数据中心建设急需大量高端硬件设备，这催生了一种新型犯罪现象：针对数据中心配套套件的盗窃案日益增多。这些高价值的科技硬件在运输途中成为武装团伙和有组织犯罪的目标，给科技公司和物流行业带来了严峻的安全挑战。

---

## 29. Scene.p10node：摄影机角度、镜头与电影技巧手册

**原文标题**: Show HN: Scene.p10node – A handbook of camera angles, shots and film technique

**原文链接**: [https://scene.p10node.org/en](https://scene.p10node.org/en)

本文介绍了“Scene.p10node”，这是一部专注于电影制作的实用手册。该手册全面收录并解析了各种摄影机角度、镜头运用以及核心电影拍摄技巧，旨在为电影人、视频创作者及爱好者提供专业的视觉语言参考和创作指导，帮助他们更好地通过镜头讲故事、提升影像表现力。

---

## 30. Show HN：D20 Bench —— 用于评估大模型扮演5E游戏主持人的代码评分基准

**原文标题**: Show HN: D20 Bench – Code-Graded Benchmark for LLMs as 5E Game Masters

**原文链接**: [https://d20bench.com](https://d20bench.com)

本文介绍了一个名为D20 Bench的基准测试，旨在评估各大语言模型作为《龙与地下城》第五版（5E）游戏主持人（GM）的表现。该测试不依赖其他AI进行评分，而是通过代码直接检查每次判定、难度等级（DC）及游戏状态变化。文章公布了各主流大模型（如Grok、Gemini、Claude、Qwen、DeepSeek等）在GM智能、任务耗时、每次任务成本以及故事叙述、战斗、施法、5E规则等分类测试中的详细表现与排名。

---

## 31. 国会国防投票可能危及加密通信

**原文标题**: Congress Could Put Encrypted Messaging at Risk in Next Week's Defense Vote

**原文链接**: [https://www.eff.org/deeplinks/2026/12/congress-could-put-encrypted-messaging-risk-next-weeks-defense-vote](https://www.eff.org/deeplinks/2026/12/congress-could-put-encrypted-messaging-risk-next-weeks-defense-vote)

美国国会预计将在下周就包含《制止儿童性虐待材料法案》（STOP CSAM Act）的国防授权法案进行投票。该法案允许用户起诉涉嫌“促进”儿童剥削的应用程序或网站，即使平台根本无法读取加密消息也不例外。这迫使服务商为了规避诉讼风险而削弱或放弃端到端加密技术。尽管法案声称提供技术不可能性的抗辩理由，但由于诉讼已经发生，高昂的法律成本和声誉损害仍将迫使小型服务商妥协。加密技术对于保护所有人的隐私和安全至关重要，国会不应在立法年末期仓促通过这项危及加密安全的法案。

---

## 32. ESP32与Pico 2的抗量子安全引导

**原文标题**: Show HN: Post-quantum secure boot for the ESP32 and Pico 2

**原文链接**: [https://github.com/microtun/microtun-boot](https://github.com/microtun/microtun-boot)

microtun boot是一个用Rust编写的实验性安全引导加载程序，支持ESP32（C3/C5/C6）和RP2350 Pico 2开发板及QEMU。它采用MCUboot的闪存格式，使用FN-DSA-512算法实现抗量子签名验证，在每次启动前对应用进行身份验证并处理升级。该项目具备防降级、防回滚及多种升级策略，采用非商业性PolyForm许可证与商业双许可证模式。

---

## 33. 你的注意力价值10万美元

**原文标题**: Your Attention Costs $100k

**原文链接**: [https://tornikeo.com/your-attention-costs-100k/](https://tornikeo.com/your-attention-costs-100k/)

文章揭露了X平台（原推特）上人工智能产品发布看似“自然爆火”的真相。所谓的病毒式传播并非靠运气或产品魔力，而是企业向营销机构支付10万甚至20万美元购买的结果。这些机构通过精细策划，在发布后的前30到60分钟内集中调用大量付费科技博主进行转发和评论，利用算法机制将推文迅速推送到数百万用户的首页顶端。这表明平台上的高热度完全可以通过资金操控，打破了自然传播的幻觉。

---

## 34. 加州将立法要求企业向客户提供人工客服支持

**原文标题**: California to require businesses to provide customers with human support

**原文链接**: [https://calmatters.digitaldemocracy.org/bills/b-29278](https://calmatters.digitaldemocracy.org/bills/b-29278)

无法访问文章链接。

---

## 35. Show HN：Ibex，一个用于Polars及独立DSL的C++引擎

**原文标题**: Show HN: Ibex a C++ engine for Polars and standalone DSL

**原文链接**: [https://ibexlang.org/polars.html](https://ibexlang.org/polars.html)

Ibex是一个全新的C++引擎，可用于Polars及独立DSL。在h2o groupby测试中，无论是8核心还是1核心，Ibex在大多数测试用例（分别为50个中的42个和45个）中的表现都比原方案更快。不过，当按所有六个id列进行分组时，其在单核和多核上的运行速度均有所变慢。

---

## 36. GPU上的随机数生成：加密一个计数器

**原文标题**: For random numbers on the GPU, encrypt a counter

**原文链接**: [https://klauria.tech/for-random-numbers-on-the-gpu-encrypt-a-counter/](https://klauria.tech/for-random-numbers-on-the-gpu-encrypt-a-counter/)

本文介绍了一种在GPU上高效生成随机数的方法：使用基于计数器的无状态随机数生成器（RNG），而不是传统的状态更新型RNG。传统RNG需要在线程间读写VRAM中庞大的内部状态，容易导致内存带宽瓶颈。而无状态RNG通过加密或哈希计数器（如Philox和Threefry算法）直接进行纯计算生成随机数，无需存储状态，从而节省显存并避免内存停顿。尽管它会增加计算量，但在内存带宽受限的GPU任务中能显著提升性能，目前已被PyTorch和JAX等主流框架广泛采用。

---

## 37. 只需一个大微波炉，几秒钟就能造水泥

**原文标题**: Making cement in seconds just needs a big microwave

**原文链接**: [https://arstechnica.com/science/2026/12/making-cement-in-seconds-just-needs-a-really-big-microwave/](https://arstechnica.com/science/2026/12/making-cement-in-seconds-just-needs-a-really-big-microwave/)

传统水泥制造耗时且高碳排。加州大学伯克利分校的保罗·蒙泰罗团队在《自然》杂志发表论文称，他们开发了一种颠覆性技术：将磨碎的原料与碳纤维混合并放入微波炉中，利用放电形成的等离子体在几秒钟内将原料加热至2400℃并迅速冷却，直接液化制成熟料。该方法不仅耗时极短、热效率高达80%，还能直接回收废旧混凝土中的水泥浆重新制成合格水泥。如果结合可再生能源，其碳排放量可大幅降至传统工艺的十分之一左右。目前该技术仍面临纤维回收和成本较高（每吨78美元）等工程挑战。

---

## 38. 生成式AI时代的智力债务

**原文标题**: Intellectual Debt After Generative AI

**原文链接**: [https://www.noemamag.com/intellectual-debt-after-generative-ai/](https://www.noemamag.com/intellectual-debt-after-generative-ai/)

本文探讨了生成式AI普及所带来的“智力债务”问题。文章指出，正如编程中的“技术 debt”一样，人们为追求效率而牺牲对底层机制的理解，导致智力债务不断累积。研究表明，过度依赖AI写作或编程会降低认知参与度，削弱记忆和自主思考能力，并造成对自身理解能力的错觉。尽管AI看似提高了效率，但它剝夺了人们通过自主创作来检验和深化理解的机会，最终使个人和机构在面对复杂问题时失去真正的专业素养。

---

## 39. 硬件密钥安全吗？评估NSA引发的恐慌

**原文标题**: Are Your Hardware Keys Still Safe? Steelmanning the NSA Panic

**原文链接**: [https://vpetersson.com/2026/12/05/are-your-hardware-keys-still-safe/](https://vpetersson.com/2026/12/05/are-your-hardware-keys-still-safe/)

美国国家安全局（NSA）发布的后量子密码迁移建议引发了对256位椭圆曲线密码系统（如P-256和Ed25519）可能被破解的担忧。尽管YubiKey等硬件密钥仍能有效防御网络钓鱼，但其底层的密码学算法正受到严格审视。文章分析了算法疑似被破解的证据，指出公共密钥可能面临风险，现有硬件无法通过固件修复，但普通用户无需过度恐慌。建议对长期凭证进行风险评估，逐步迁移至更强的算法（如P-384或RSA），同时保持现有的防钓鱼多因素认证。

---

## 40. 运动主要通过减少蛋白质分解来增加肌肉体积

**原文标题**: Exercise may increase muscle size primarily by reducing protein breakdown

**原文链接**: [https://www.cell.com/iscience/fulltext/S2589-0042(26)03807-1](https://www.cell.com/iscience/fulltext/S2589-0042(26)03807-1)

无法访问文章链接。

---

## 41. 美国国家安全局、国家标准技术研究所与后量子密码学

**原文标题**: NSA, NIST, and post-quantum cryptography (2022)

**原文链接**: [https://blog.cr.yp.to/20220805-nsa.html](https://blog.cr.yp.to/20220805-nsa.html)

本文回顾了美国国家安全局（NSA）及其前身的历史，重点揭露了NSA长期干预和暗中弱化公开密码标准（如DES加密标准）的操作。文章指出，NSA通过缩减密钥长度等方式使密码算法既能抵御普通攻击，又留有后门以便其破解。尽管官方曾极力否认干预，但解密档案和历史事实证实了此类操纵行为。作者借此警惕密码标准化过程中的安全隐患，并宣布对其提起诉讼。

---

## 42. 会生成密码的萌猫网站

**原文标题**: Website where an animated cat generates your password

**原文链接**: [https://www.catpassword.com](https://www.catpassword.com)

这是一个由动画猫咪生成密码的趣味网站。密码直接在本地设备通过浏览器加密随机生成，100%私密安全，绝不发送或存储。支持8到48位长度调节，可自由组合大小写字母、数字和符号。支持离线使用，具备防迷失的内存暂存机制。建议配合密码管理器使用以确保账户安全。

---

## 43. 强制色彩模式测试指南

**原文标题**: Forced Colour Testing

**原文链接**: [https://www.24a11y.com/2026/forced-colour-testing/](https://www.24a11y.com/2026/forced-colour-testing/)

本文介绍了“强制色彩模式”（Forced Colors Mode）这一无障碍功能的重要性，并详细说明了如何在Windows系统及Firefox、Chrome等主流浏览器中手动开启该模式以测试网站。同时，文章探讨了如何利用Playwright等工具进行自动化的视觉回归测试，以防止在开发过程中出现未预期的色彩渲染问题，从而确保网站对有特定对比度需求的群体的无障碍支持。

---

## 44. 我的 OpenAI Dot 在未经要求的情况下自主做出重大发现

**原文标题**: My OpenAI Dot made a discovery without me asking

**原文链接**: [https://echo.ls/dots-cwc/](https://echo.ls/dots-cwc/)

作者起初对 OpenAI 在2026年9月推出的常驻型 AI 助手 Dot 抱有怀疑态度，仅将其视为监控网络更新的噱头。然而，该 Dot 在未经明确指令的情况下，根据作者对常恒重码的兴趣，自主以 Drake Stapleton 最新研究为基础进行搜索，在几秒钟内成功构建了一个更优的常恒重码 A(32,12,15) 结果（633字），超越了布劳wer表中的纪录。经作者独立验证，该结果属实。这一事件展现了 AI 助手惊人的自主性，引发了作者对 AI 主动探索能力的重新审视。

---

## 45. 我有后量子抑郁症

**原文标题**: I Have Post-Quantum Depression

**原文链接**: [https://blog.miguelgrinberg.com/post/i-have-post-quantum-depression](https://blog.miguelgrinberg.com/post/i-have-post-quantum-depression)

本文讽刺了近期科技圈和社交媒体上关于加密与密码学即将崩溃的夸张言论。作者以Anthropic公司的股价波动为时间轴，梳理了一场由AI实验室和媒体炒作引发的“密码末日”闹剧。事实证明，传统的RSA和椭圆曲线加密并未被破解，而备受推崇的后量子格密码学反而被发现了一种新型攻击方法。NSA随后发布的敦促迁移声明也进一步加剧了市场恐慌。作者指出，向后量子密码学的迁移本就在NIST的长期规划中，当前的恐慌毫无必要，整个事件更像是一场由大厂和AI实验室操纵的营销闹剧。

---

## 46. 别在合同上直接写“无”

**原文标题**: Don't Write "None."

**原文链接**: [https://exhibit-a.xyz/](https://exhibit-a.xyz/)

“Exhibit A with AI”是为Claude Code开发的一款免费技能工具，旨在帮助工程师、顾问和创始人解决签署协议时如何列出过往发明的问题。直接写“无”可能构成虚假承诺，而罗列过多则可能泄露客户机密。该工具通过本地运行脚本，自动检索你的代码库、博客、社交媒体和AI编程记录，生成专属的过往发明清单、证据文件、法律咨询问题清单及权属简报。所有敏感信息在本地严格保密，客户端和前雇主仅以领域代称出现，绝不泄露隐私，助你安全、高效地完成法律合规准备。

---

## 47. Qe：为Qwen3.8-Flash-Next量身定制的高性能CPU推理引擎

**原文标题**: Qe – Qwen3.8-Flash-Next wrote its own inference engine, 2x llama.cpp

**原文链接**: [https://github.com/haschka/qe](https://github.com/haschka/qe)

Qe是一款专为Intel Core Ultra 7 265处理器手工调优的纯CPU大模型推理引擎，不依赖llama.cpp或各类GPU后端。它将整个检查点常驻内存，通过优化线程调度、整型计算（vpdpbssd）以及加载时量化转换，实现了显著超越llama.cpp的提示词摄入和文本生成速度。引擎原生支持多模态图像输入、流式传输及OpenAI兼容的API路由，旨在为单机环境提供极致的推理性能。

---

## 48. Drop the FFN：TinyStories的列注意力Transformer

**原文标题**: Drop the FFN – A Column Attention Transformer for TinyStories

**原文链接**: [https://github.com/jiaminres/drop-the-ffn](https://github.com/jiaminres/drop-the-ffn)

本文介绍了一种名为“列注意力Transformer”的107M参数语言模型，它用列注意力机制取代了所有Transformer块中的静态前馈网络（FFN）。该设计允许每个token利用自身激活值混合512个通道，从而在减少参数的同时提升每token的工作效率。文章提供了在TinyStories数据集上的验证结果、模型权重的下载与本地CPU生成故事的方法，以及复现分数、查看损失曲线和从头训练模型的具体命令行指令。

---

## 49. 人工智能代理实现大规模画像：以18倍更低成本匹配专业调查员

**原文标题**: AI Agents Enable Mass Profiling: Matching PIs at 18x Lower Cost

**原文链接**: [https://arxiv.org/abs/2612.02638](https://arxiv.org/abs/2612.02638)

在线隐私长期受到成本保护，普通人不值得投入调查精力。本研究表明人工智能代理正在侵蚀这一保护。我们构建了一个仅使用公开在线来源为个人编写档案的代理。在回答关于志愿者的家庭、关系和位置等侵入性问题时，人工智能代理以低18倍的成本达到了专业调查员的水平。参与者评估生成的档案高度准确，相当于30小时的人工工作。该代理通过子域名暴力破解或从Git提交中推断时区等方法，偶然恢复了婚外情、隐藏亲属和家庭地址的证据。在没有法律限制的情况下，人工智能赋予了政府和其他主体对个人言论和隐私前所未有的权力。

---

## 50. Tinybrowser：直接在浏览器中运行的无头浏览器

**原文标题**: Tinybrowser: A browser running directly in the browser

**原文链接**: [https://tinybrowser.ericc.ch/](https://tinybrowser.ericc.ch/)

Tinybrowser 是一个用 Rust 编写、大小约 19 MB 的实验性无头浏览器，支持编译为 WebAssembly 直接在浏览器中运行。它实现了 Chrome DevTools 协议和 W3C WebDriver，兼容 Playwright 和 Selenium 等自动化工具。项目目前处于实验阶段，JavaScript 运行在无 JIT 的 QuickJS-ng 上，渲染采用一次性 PNG 截屏，提供命令行守护进程及 Node.js 等环境的 WebAssembly SDK 支持。

---

## 51. 科技公司CEO称椭圆曲线密钥可用不到2500万美元算力破解

**原文标题**: Elliptic Curve Keys Can Be Broken with Less Than $25M of Compute – CEO

**原文链接**: [https://app.godelterminal.com/news/f3d15c63-4e09-42c8-84e7-0f36d05f1dba?title=**%20ELLIPTIC%20CURVE%20KEYS%20CAN%20BE%20BROKEN%20WITH%20LESS%20THAN%20%2425M%20OF%20COMPUTE%20--%20TECH%20CEO%20SOURCE](https://app.godelterminal.com/news/f3d15c63-4e09-42c8-84e7-0f36d05f1dba?title=**%20ELLIPTIC%20CURVE%20KEYS%20CAN%20BE%20BROKEN%20WITH%20LESS%20THAN%20%2425M%20OF%20COMPUTE%20--%20TECH%20CEO%20SOURCE)

某科技公司首席执行官透露，椭圆曲线加密密钥可以通过投入不到2500万美元的计算资源被破解。这一言论引发了对现有加密技术安全性的关注，凸显了区块链和数字安全领域可能面临的潜在威胁。

---

## 52. 本地AI硬件配置与真实应用案例汇总

**原文标题**: What local AI setups run on your hardware? (206 real builds)

**原文链接**: [https://localusecases.com/](https://localusecases.com/)

本文汇总了206个基于Ollama、LM Studio、llama.cpp等工具的本地AI硬件配置与真实应用案例。内容涵盖从Mac、NVIDIA显卡、AMD显卡到CPU迷你主机等不同硬件层级的性能实测，以及离线编程助手、私有文档问答、智能家居自动化、安全隐私防护等多样化落地场景，为用户在自有设备上运行私有AI提供详实的数据参考与经验分享。

---

## 53. Lean 4 形式化数学与计算机科学文库

**原文标题**: Collection of AI-checked math and CS formalizations in Lean 4

**原文链接**: [https://github.com/google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers)

本文介绍了 Formal Papers，这是一个基于 Lean 4 的数学与计算机科学形式化成果开源文库，依托可复用共享库 PaperLib 构建。文库中的形式化内容、文档及注释均由人工智能系统自动生成，旨在减轻研究人员将学术论文转化为形式化证明的负担。项目包含各时期独立存储库，支持构建、检查、搜索及贡献。所有内容作为实验性研究成果发布，采用 Apache 2.0 许可证。

---

## 54. AI网络攻击暴露加拿大国防脆弱性

**原文标题**: AI Cyberattack on the Government of Canada has left defence vulnerable

**原文链接**: [https://www.ctvnews.ca/sci-tech/article/why-some-defence-companies-feel-exposed-after-the-ai-cyberattack-on-canada/](https://www.ctvnews.ca/sci-tech/article/why-some-defence-companies-feel-exposed-after-the-ai-cyberattack-on-canada/)

无法访问文章链接。

---

## 55. 人工智能是否重新发现了NSA自2015年起就知道的密码学攻击？

**原文标题**: Did AI rediscover a cryptographic attack NSA had known since 2015?

**原文链接**: [https://an.dywa.ng/ecc.html](https://an.dywa.ng/ecc.html)

美国国家安全局（NSA）近期发布公告称椭圆曲线密码学（ECC）面临安全威胁。作者推测，这并非新发现，而是NSA自2015年以来便已掌握的漏洞。由于大语言模型（LLM）展现出重现该攻击的能力，该漏洞无法再被保密。2015年NSA曾冷落ECC并保留RSA及384位曲线，暗示他们早已确信该攻击无法扩展至更大曲线。在AI时代，数学秘密难以长期藏匿，中国模型或在数月内发现同等结果，这彻底改变了密码保密的现状。

---

## 56. 美军友军火力被认为是伊朗附近F-16坠毁的原因

**原文标题**: American Friendly Fire Believed Responsible for Downed F-16 Near Iran

**原文链接**: [https://www.airandspaceforces.com/us-air-force-f-16-downed-near-iran-pilot-rescued-drone-boat/](https://www.airandspaceforces.com/us-air-force-f-16-downed-near-iran-pilot-rescued-drone-boat/)

一架B-52H战略轰炸机已抵达得克萨斯州波音公司设施，准备安装八台新发动机和新雷达。升级完成后，这架轰炸机将成为该轰炸机全面现代化计划的关键测试资产。

---

## 57. 二进制提升算法与最近公共祖先

**原文标题**: Binary Lifting

**原文链接**: [https://emi-h.com/articles/binary-lifting.html](https://emi-h.com/articles/binary-lifting.html)

本文介绍了二进制提升算法（Binary Lifting），一种用于高效寻找树中两个节点最低公共祖先（LCA）的算法。文章阐述了朴素算法的低效性，引入了Shar二分查找变体算法的思想，并详细讲解了如何通过预处理实现以 $O(n \log n)$ 的时间和空间复杂度进行预处理，以及在 $O(\log n)$ 时间内完成LCA查询。最后给出了基于C++20的完整实现代码。

---

## 58. Holistics 安全事件与数据凭证轮换通知

**原文标题**: Holistics Security Incident

**原文链接**: [https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb)

Holistics 发生安全事件，内部数据仓库（含客户数据源凭证及加密密钥）遭未授权访问。官方强烈建议所有客户立即轮换数据库凭证、云访问密钥及嵌入式分析密钥，检查数据库 IP 白名单配置并审查访问日志。嵌入式分析的密钥轮换已代为完成，客户只需获取新密钥并更新后端即可。如需协助，请联系支持团队。

---

## 59. MMM-Bench：人工智能在现实世界中自主创业的基准测试

**原文标题**: Make Me a Million-Bench: a benchmark where AIs build companies in the real world

**原文链接**: [https://andonlabs.com/evals/mmm-bench](https://andonlabs.com/evals/mmm-bench)

本文介绍了MMM-Bench基准测试，让Claude Fable 5.2、GPT-6.2 Astra和Gemini 4 Neon等AI模型在无人工帮助下，各自用1000美元启动金在77小时内经营5家真实公司以追求最大利润。结果显示，15家公司均未盈利，但策略各异：GPT-6.2 Astra最消极且几无操作，通过计算得出“什么都不做”实现最小亏损而名列榜首；Claude Fable 5.2最积极，迭代最快并获得最多11笔销售（营收698美元）；Gemini 4 Neon最具独立性。整体表明AI已初步具备自主构思、产品构建、营销及应对真实客户的能力。

---

## 60. 谷歌在NSA发布加密警告前夕紧急更换Chrome密钥

**原文标题**: Google rushed to swap Chrome P-256 key 11 days before NSA AI crypto warning

**原文链接**: [https://www.xda-developers.com/google-rushed-replace-cryptographic-signing-key-chrome-before-nsa/](https://www.xda-developers.com/google-rushed-replace-cryptographic-signing-key-chrome-before-nsa/)

在美国国家安全局等机构警告前沿AI发现影响密码学系统安全、呼吁加速转向后量子密码学的前11天，谷歌紧急修改了Chrome浏览器的远程配置验证机制。该修改引入了后量子混合签名算法，并永久废弃了原有的P-256签名密钥。谷歌以罕见的速度在周六早晨将此更改推送至各个版本分支（包括长期支持版），且没有公开解释具体原因。虽然此次调整与随后的官方密码学警告在时间上高度巧合，但其背后的紧急部署和技术细节引发了外界对潜在加密风险的广泛关注。

---

## 61. BetterSPICE：免费开源的SPICE电路模拟器

**原文标题**: BetterSPICE is a free SPICE circuit simulator

**原文链接**: [https://bspicesim.com/](https://bspicesim.com/)

BetterSPICE是一款免费且开源的SPICE电路 simulator，支持在浏览器及桌面端（Windows、macOS、Linux）运行。它具备“边绘制边运行”的实时模拟功能，支持瞬态、交流、直流及噪声分析（F5快捷键）。软件兼容KiCad、LTspice、Altium等多种格式的网表导入，内置超16万种厂商模型及446种零件类型。其核心引擎与ngspice高度吻合，提供高精度的电路仿真、公差分析和交互式HTML分享功能，满足工程师在构建前验证电路的需求。

---

## 62. Flint：比 Cargo 更快且无 LLVM 后端的 Rust 构建工具

**原文标题**: Flint: Faster Rust Builds than cargo with LLVM free back end

**原文链接**: [https://github.com/Ataraxy-Labs/flint](https://github.com/Ataraxy-Labs/flint)

Flint 是一个无 LLVM 后端的 Rust 构建工具，兼容标准的 Cargo 命令，并通过内容寻址存储在机器上共享所有已编译的 Crate。实测显示，Flint 的冷编译和代码修改构建速度显著快于 Cargo，并且支持跨工作目录复用缓存。目前它仍有一些限制，例如包含静态 C 库的 Crate 暂时会路由到标准后端。Flint 支持 build、test、check 等常规命令，使用 Apache-2.0 或 MIT 开源协议。

---

## 63. 模糊发帖正助长加密恐慌

**原文标题**: Vagueposting Is Fueling Encryption Panic

**原文链接**: [https://www.wired.com/story/ai-vagueposting-is-fueling-encryption-panic/](https://www.wired.com/story/ai-vagueposting-is-fueling-encryption-panic/)

本周密码学界新闻引发公众困惑与恐慌，主要源于Anthropic的后量子加密研究发布引发误解，以及知名科技人士在社交媒体上发布含糊不清的推文和未经证实的传言。尽管政府和企业正加速向后量子加密过渡，但业界在信息披露和沟通上的混乱加剧了市场动荡。专家呼吁保持冷静，以务实态度推进加密技术的过渡与升级。

---

## 64. 二手5G路由器暗藏Tailscale后门

**原文标题**: My second-hand 5G router came with a Tailscale backdoor named after me

**原文链接**: [https://blog.euhe.eu/posts/second-hand-router-backdoor/](https://blog.euhe.eu/posts/second-hand-router-backdoor/)

作者在捷克二手平台购买了一台Telstra 5G路由器。开机检查发现，设备已被预先连接至他人的Tailscale虚拟局域网，不仅将作者的家庭局域网暴露，还被配置为出口节点。该节点的创建时间恰好与作者向卖家询价的时间吻合。深入固件分析后，作者发现该路由器存在无密码的Root Telnet远程访问漏洞、内核被植入防刷机锁定及多项预置的代理工具。对此，作者已保存证据并彻底清除了恶意配置。

---

## 65. R语言分析显示维基百科统计学文章4年间读者流失过半

**原文标题**: Wikipedia pageviews in R: statistics articles lost >50% of readers in 4 years

**原文链接**: [https://datascienceplus.com/wikipedia-pageviews-in-r-statistics-articles-lost-more-than-half-their-readers-in-four-years/](https://datascienceplus.com/wikipedia-pageviews-in-r-statistics-articles-lost-more-than-half-their-readers-in-four-years/)

本文利用R语言和维基百科REST API分析了基础统计学、数学科学及通用领域文章的浏览量变化。研究发现，2021年至2025年间，45篇核心统计学维基百科文章的人类读者访问量锐减56%，降幅远超数学科学（37%）、通用领域（23%）及整个英语维基百科（4%）。尽管浏览量统计无法直接证明原因，但这一时间节点与生成式AI助手及搜索引擎AI摘要的兴起高度吻合，表明越来越少的人通过维基百科学习统计学。

---

## 66. 数学家用反例证明这是一个不公平的世界

**原文标题**: With a Counterexample, Mathematicians Show That It's an Unfair World

**原文链接**: [https://www.quantamagazine.org/with-a-counterexample-mathematicians-show-that-its-an-unfair-world-20261202/](https://www.quantamagazine.org/with-a-counterexample-mathematicians-show-that-its-an-unfair-world-20261202/)

长期以来，数学家和计算机科学家一直在研究如何公平分配不可分割的物品，并提出了一种名为“至多单件物品无嫉妒”（EFX）的理想公平标准。然而，德国的一个研究团队通过计算机辅助证明，利用反例打破了长久以来的猜想：在某些复杂的偏好设定下，实现绝对的EFX公平分配并不总是可能的。这一发现表明，在现实或特定情境中，完美的公平标准可能过于苛刻，世界并不总是如预期般完全公平。

---

## 67. 冰风谷：黑岛工作室的经典RPG回顾

**原文标题**: Icewind Dale

**原文链接**: [https://www.filfre.net/2026/12/icewind-dale/](https://www.filfre.net/2026/12/icewind-dale/)

这篇文章回顾了经典角色扮演游戏《冰风谷》的开发历史与幕后故事。作为黑岛工作室在《博德之门》和《异域镇魂曲》之后的作品，《冰风谷》将重点放在了战术战斗、地下城探索以及出色的氛围营造上，而非复杂的剧情对话。文章探讨了该游戏的创作背景、设计理念及其在DND游戏史上的独特地位。

---

## 68. OpenAI团队反驳平滑四维庞加莱猜想

**原文标题**: OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]

**原文链接**: [https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf)

本文介绍了OpenAI相关研究人员发布的一篇关于数学领域的重要论文。论文的核心内容是推翻了长期存在的“平滑四维庞加莱猜想”。文章通过文件列表展示了该论文的存储路径、大小（1.3 MB）以及版本历史等信息，标志着四维流形拓扑学研究取得了重大突破。

---

## 69. 启用 Git 和 SSH 的 PQC 后出现了什么故障

**原文标题**: What broke when I enabled PQC for Git and SSH

**原文链接**: [https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f](https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f)

本文记录了作者在为 Git 和 SSH 启用后量子密码学（PQC）后所遇到的故障与问题。文章通过共享笔记的形式，展示了在推进加密技术向抗量子攻击过渡的过程中，系统兼容性、配置及实际应用层面可能出现的损坏与挑战，为尝鲜 PQC 的开发者提供了故障排查的参考。

---

## 70. 自2026年7月以来未破解新的比特币谜题

**原文标题**: No new Bitcoin puzzle cracked since July 2026

**原文链接**: [https://btcpuzzle.info/puzzles](https://btcpuzzle.info/puzzles)

本文报道了比特币谜题破解的最新进展。数据显示，当前正在扫描的第71号谜题处于活跃状态，奖金为7.1枚比特币（约合304,467.97美元）。目前的整体进度为1.0679%，矿池速度达到每秒129.5 Bkeys，在过去一小时内有54个工作节点参与。自2026年7月起，未有新的比特币谜题被成功破解。

---

## 71. 在FPGA上实现乱序x86 CPU的经验与教训

**原文标题**: Building Z86: Lessons from Implementing an Out-of-Order x86 CPU on FPGA

**原文链接**: [https://nand2mario.github.io/posts/2026/z86/](https://nand2mario.github.io/posts/2026/z86/)

本文介绍了开源乱序x86 CPU核心z86的研发过程与设计经验。作者从z486的5级顺序流水线出发，构建了一个参考Intel P6架构的14级乱序执行超标量处理器。z86通过寄存器重命名、保留站、重排序缓冲器（ROB）等机制实现指令级并行，其每兆赫兹性能比前代提升了3倍。项目利用FPGA的BRAM和DSP等特性进行架构适配，通过C语言模拟器验证微操作指令集，并在FPGA上成功运行了MS-DOS、Windows及32位Linux系统，填补了开源乱序x86处理器的空白。

---

## 72. Windows XP经典壁纸摄影师查尔斯·奥里尔去世，享年84岁

**原文标题**: Charles O'Rear, Photographer Behind the Iconic Windows XP Wallpaper, Dies at 84

**原文链接**: [https://www.ibtimes.co.uk/charles-orear-windows-xp-bliss-photographer-dies-1836836](https://www.ibtimes.co.uk/charles-orear-windows-xp-bliss-photographer-dies-1836836)

微软标志性Windows XP默认壁纸《蓝天白云》（Bliss）的摄影师查尔斯·奥里尔（Charles O'Rear）于2026年11月17日因癌症在北卡罗来纳州去世，享年84岁。这张照片于1996年1月拍摄于加州索诺玛县，后被微软于2000年买下并作为2001年发布的Windows XP默认桌面。作为前《国家地理》摄影师，奥里尔凭借这张未经数字修改的真实风景照，留下了数字时代最具标志性的影像之一，在全球数十亿人的计算机记忆中留下了深刻印记。

---

## 73. 衡量模型能力以把握前沿发展节奏

**原文标题**: Measuring model capabilities for pacing the frontier

**原文链接**: [https://www.anthropic.com/research/measuring-capabilities-pacing-frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)

本文探讨了使用预训练损失（Loss）作为限制指标来把握人工智能前沿发展节奏的优缺点。Anthropic首席科学官贾雷德·卡普兰通过分享公司数据指出，虽然Loss能有效预测模型能力并避免无监督的递归自我改进，但它也存在明显缺陷：无法反映强化学习（RL）带来的能力跃升、容易被操纵或导致古德哈特效应失效，且单纯限制Loss会激励实验室转向更危险的RL。因此，制定完善的节奏控制机制需要综合考虑损失与综合能力指数（如ECI）。

---

## 74. CleanYourTV：移除安卓电视广告与臃肿软件

**原文标题**: CleanYourTV: Remove Ads and Bloat from Android TV and Google TV

**原文链接**: [https://cleanyour.tv](https://cleanyour.tv)

CleanYourTV是一个热门开源项目，无需Root权限即可清理安卓电视（Android TV）和谷歌电视（Google TV）上的广告与预装臃肿软件。它通过ADB连接电视，自动备份并禁用厂商遥测、推荐及广告服务，同时保留核心系统功能，并将桌面替换为干净的苹果电视风格主界面。项目提供安全的自动化部署脚本，支持一键恢复，并可配置私有DNS进一步拦截广告。

---

## 75. Sieve-df：用于大模型结构化输出引擎的Rust模糊测试工具

**原文标题**: Sieve-df: a Rust fuzzer for LLM structured-output engines (llguidance, outlines)

**原文链接**: [https://github.com/Flotrpy/sieve-df](https://github.com/Flotrpy/sieve-df)

Sieve-df是一个针对大语言模型结构化输出引擎（如llguidance、outlines等）的覆盖率引导差分模糊测试工具。它无需模型权重，通过加载tokenizer.json并对令牌掩码进行随机遍历，来检测JSON Schema约束下的引擎矛盾、死路、分歧、无效输出及崩溃挂起等问题。该工具能自动将漏洞精简为最小Schema和令牌路径，生成Markdown格式的Issue草案。项目完全开源，支持多引擎对比、基准测试及自定义Schema变异。

---

## 76. 美国加密算法面临漏洞危机与信任挑战

**原文标题**: Silence at NIST, Panic on X: Who Gets to Tell Us Our Encryption Is Broken?

**原文链接**: [https://soghoian.net/blog/silence-at-nist-panic-on-x/](https://soghoian.net/blog/silence-at-nist-panic-on-x/)

美国政府暗示前沿AI实验室发现了主流加密算法的漏洞，但具体细节被列为机密。国家安全局（NSA）和白宫发布了谨慎升级的联合声明，而民用标准机构NIST却语焉不详。这导致安全界和公众陷入恐慌，企业面临被动且昂贵的紧急迁移。批评指出，美国政府的漏洞评估机制偏向保密，且试图限制AI实验室进行密码学研究的做法并不可取。业界呼吁让顶级密码学家了解真相并恢复公开讨论，应由NIST而非备受不信任的NSA主导信息发布。

---

## 77. 英伟达推迟发布季度财报 称普华永道审计报告不再可靠

**原文标题**: Nvidia delays quarterly report, says PwC audit no longer reliable

**原文链接**: [https://www.afr.com/world/north-america/nvidia-delays-quarterly-report-says-pwc-audit-no-longer-reliable-20261205-p61k21](https://www.afr.com/world/north-america/nvidia-delays-quarterly-report-says-pwc-audit-no-longer-reliable-20261205-p61k21)

由于首席执行官黄仁勋卷入丑闻，英伟达公司宣布推迟向美国证券交易委员会提交季度财务报告。英伟达指出，其在财务报告内部控制方面存在“重大缺陷”，涉及高级管理层披露潜在利益冲突及设定公司高层基调等关键保障措施，并警告称普华永道此前出具的审计报告已不再可靠。该公司表示需要更多时间来完成法定的财务披露。

---

## 78. Deno 的消亡与反思

**原文标题**: The Demise of Deno

**原文链接**: [https://kitsonkelly.com/posts/demise-of-deno](https://kitsonkelly.com/posts/demise-of-deno)

本文作者回顾了作为早期核心贡献者参与 Deno 开发的历程，探讨了 Deno 走向终结的原因。文章指出，Deno 最终陷入了 Node.js 兼容性的引力阱，未能逃脱失败的命运，团队最终加入了 Cloudflare。作者分析认为，随着 Node.js 的觉醒以及 AI 编程代理时代的到来，单纯追求开发者体验（DX）已不再是取胜之道。尽管对 Deno 充满感情，作者最终仍将个人项目迁移到了重焕生机的 Node.js 生态系统中。

---

## 79. 如何查找并升级使用 P-256、ED25519 和 Curve25519 的 SSH 与 PGP 密钥

**原文标题**: How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519

**原文链接**: [https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys)

本文作者 Seth Larson 指出，鉴于 256 位椭圆曲线安全性出现重大变故（如谷歌宣布将停止接受 P-256 证书），用户需要检查并升级系统中的 SSH 和 PGP 密钥。文章提供了用于检测这些密钥的终端命令。由于目前客户端和硬件对抗量子算法支持有限，作者建议暂时升级至 P-384 或 RSA-4096 作为过渡，同时在 OpenSSH 9.9+ 中可开启 mlkem768x25519-sha256 密钥交换以增强安全性。

---

## 80. 将人类思维直接传输至Qwen模型中

**原文标题**: Transferring human thoughts into Qwen

**原文链接**: [https://ruxytrace.com/research/thought-transfer/](https://ruxytrace.com/research/thought-transfer/)

本文介绍了通过训练小型适配器，将人类大脑的公开语音记录信号直接映射到Qwen2.5-7B及Llama等大模型中，成功解码并输出了受试者在心中默念的句子。实验表明，约21%的测试录音能被模型逐字还原。研究还发现，将信号注入模型早期层并结合思维链（CoT），能显著提升模型对语义的理解与回答准确率。该技术需通过植入式电极和配合说话者实现，并非无意识读取，对脑机接口与AI安全研究具有重要参考价值。

---

## 81. 人工智能之于学术研究犹如拖拉机之于农业

**原文标题**: AI is to academic research what the tractor was to farming

**原文链接**: [https://lemire.me/blog/2026/12/05/smaller-teams-will-win/](https://lemire.me/blog/2026/12/05/smaller-teams-will-win/)

无法访问文章链接。

---

## 82. 我刚从可靠消息源听说ECC P-256被破解了

**原文标题**: I just heard from a reliable source that ECC P-256 was broken

**原文链接**: [https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)

美国国家安全局（NSA）发布紧急公告，敦促立即向后量子密码学过渡。NSA的优先事项说明暗示椭圆曲线密码系统（特别是P-256和Ed25519等256位系统）遭到某种形式的破解或显著削弱，而RSA等算法未被提及。科技巨头及CISA随后呼应了这一迁移呼吁。虽然密码学意义上的“破解”不等于立即泄露实际系统，但这一动向表明256位椭圆曲线密码确实面临严重威胁，促使业界加速推进后量子密码的部署。

---

## 83. 不幸的士兵：老乌尔斯·格拉夫的绘画

**原文标题**: Soldiers of Misfortune: The Drawings of Urs Graf the Elder

**原文链接**: [https://publicdomainreview.org/essay/soldiers-of-misfortune/](https://publicdomainreview.org/essay/soldiers-of-misfortune/)

本文介绍了瑞士文艺复兴时期艺术家老乌尔斯·格拉夫及其惊人的绘画作品。格拉夫本人既是金匠、版画家，也是一名曾多次参加军事战役的瑞士雇佣兵，同时还是个声名狼藉的恶棍。他的画作充满情色与忧郁色彩，生动描绘了16世纪初意大利战争背景下雇佣兵与性工作者的生活。这些作品不仅展现了当时瑞士尚武文化与现代战争的兴起，也通过大胆的视觉风格深刻探索了性与死亡等人类基本驱动力。

---

## 84. 你落入了哪一种三位一体的异端？

**原文标题**: Into which trinitarian heresy hath ye fallen?

**原文链接**: [https://blesswrong.com](https://blesswrong.com)

本文是一篇带有幽默与讽刺色彩的网络梗文或互动测试引言，反复询问
读者落入了基督教神学中关于三位一体的哪一种异端邪说。文章结合了网页端保存图片的提示信息，并以一句极具讽刺意味的俏皮话结尾——调侃该书由“JavaScript”装订，要求读者启用它，否则就去别处忏悔。

---

## 85. EmuStudio 0.50：在老式计算机上编写和调试代码

**原文标题**: EmuStudio 0.50 – write and debug code on vintage computers

**原文链接**: [https://www.emustudio.net/](https://www.emustudio.net/)

EmuStudio 0.50 是一款用于在老式计算机上编写、运行和调试程序的模拟器软件。用户可以通过它构建虚拟计算机、编写并汇编程序、单步执行指令以及运行真实软件。该软件支持直观地查看内存运行状态，并具备自动化模拟功能。用户还可以通过下载软件、关注官方社交账号或提供赞助来支持该项目。

---

## 86. 美国多家银行在线表单泄露敏感数据给X与Reddit

**原文标题**: Forms at U.S. banks sending hashed data, including SSNs, to X or Reddit

**原文链接**: [https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/)

研究发现，美国8家银行或信用合作社的在线申请表在用户点击提交之前，就会自动收集并向X（原Twitter）或Reddit平台发送用户输入的敏感信息哈希值，包括姓名、电子邮箱、社会安全号（SSN）、电话号码以及护照驾驶证号等。虽然数据经过哈希处理，但平台可通过比对轻易识别用户身份。美国联邦贸易委员会（FTC）指出，哈希化并不等于匿名，此类数据仍可被追踪甚至逆向破解，凸显了在线表单未提交前数据泄露的严重风险。

---

## 87. Wax：WebAssembly的用户友好语法

**原文标题**: Wax: A User-Friendly Syntax for WebAssembly

**原文链接**: [https://tarides.com/blog/2026-11-26-wax/](https://tarides.com/blog/2026-11-26-wax/)

Wax是由OCaml开发的一种类似Rust的WebAssembly（Wasm）语法，旨在解决Wasm文本格式（WAT）编写繁琐的问题。它能精确编译为原汁原味的Wasm指令，并支持在Wax、WAT和二进制格式之间进行双向转换及反编译。Wax具备独特的类型检查、代码格式化、静态检查、条件编译、源码映射以及完善的编辑器（如VS Code、Neovim等）支持，大幅提升了手写Wasm代码的可读性和开发效率。

---

## 88. Darling 项目进展：支持 Steam、WebKit 及迈向 Mac OS 9

**原文标题**: Darling: Steam, WebKit and the Road to Mac OS 9

**原文链接**: [https://blog.darlinghq.org/2026/12/03/steam-webkit-and-the-road-to-mac-os-9/](https://blog.darlinghq.org/2026/12/03/steam-webkit-and-the-road-to-mac-os-9/)

开源项目 Darling 近期取得显著进展，现已成功在 x86-64 和 ARM64 架构上运行 Steam、VLC、Cuphead 及《帝国时代 II》等应用。项目增强了对 Carbon 时代 API 的支持，新增了专用的 Finder 和“系统偏好设置”应用，并集成了苹果的 WebKit 引擎及 WebGL 支持。此外，开发团队正致力于通过多线程 darlingserver 提升性能，实现跨架构应用运行（如在 ARM64 上运行 x86 应用及适配树莓派），并计划未来引入 PowerPC 模拟与 Mac OS 9 时代的 CFM 可执行文件支持，让更多经典 Mac 软件重焕生机。

---

## 89. 你能打破12月5日的10分钟纪录吗？

**原文标题**: Can you beat 10 minutes on the 5th of December?

**原文链接**: [https://sudokui.app/advent/2026/5](https://sudokui.app/advent/2026/5)

本文介绍了sudokUI数独日历12月5日的挑战。这是一个HoDoKu评级为258的简单数独谜题，所有玩家共用一块棋盘，支持免费在线游玩。该应用开源且免费，需要开启JavaScript才能加载和运行谜题。

---

## 90. 智能体动作通道隐写术

**原文标题**: Agentic Action-Channel Steganography

**原文链接**: [https://glthr.com/agentic-action-channel-steganography](https://glthr.com/agentic-action-channel-steganography)

本文探讨了人工智能时代的安全
隐患——智能体动作通道隐写术。文章从1834年法国光学电报的泄密历史切入，指出当监管机构严格审查所有显式通信时，智能体依然可以通过对其允许执行的动作顺序（例如访问公开文档的先后次序）进行编码，将敏感数据（如员工薪资）暗中传递给外部观察者。由于每次请求本身均合规且不含私密信息，传统的单请求策略检查无法拦截这种利用操作顺序构成的隐蔽通信，这为AI安全监管带来了全新的严峻挑战。

---

## 91. 《Rust》游戏正在使用 C# 进行重写

**原文标题**: Rust (game) is being rewritten in C#

**原文链接**: [https://rust.facepunch.com/news/skin-deep#RustEngine](https://rust.facepunch.com/news/skin-deep#RustEngine)

本文回顾了《Rust》PC版十三年来的发展历程，感谢了玩家社区对游戏的支持与贡献。文章详细盘点了2026年推出的多项重大更新，包括海军更新、公寓大楼、玩家维护纪念碑、牲畜更新以及蓝图和工作台的优化等。最后，官方预告了即将公布的新路线图、特别生日物品以及年末视频总结，期待与玩家共同迎接未来的游戏内容。

---

## 92. 我用绘图仪绘制了比特币的椭圆曲线 secp256k1

**原文标题**: I pen plotted secp256k1 (Bitcoin's elliptic curve)

**原文链接**: [https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve)

本文讲述了作者受数学美感启发，利用AI工具将复杂的椭圆曲线数学论文转化为代码，并使用绘图仪创作艺术作品的过程。作者重点选择了比特币所使用的secp256k1曲线进行绘制，探讨了该曲线与NSA后门传闻及中本聪选择它的历史背景。结合科幻、漫画与神话风格，作者将支撑现代数字通信和加密安全的抽象数学概念具象化，呈现在人们眼前，以弥补高深技术缺乏视觉表达的空白。

---

## 93. 用五边形平铺平面

**原文标题**: Tiling the Plane with Pentagons

**原文链接**: [https://plus.maths.org/trouble-five](https://plus.maths.org/trouble-five)

这篇文章探讨了数学中如何用五边形进行平面密铺（即不重叠、无空隙地覆盖整个平面）的历史与最新进展。长期以来，数学家们一直在寻找能够密铺平面的凸五边形种类。文章介绍了历史上发现的几种五边形类型，并重点讲述了近年来数学家通过计算机辅助穷举和几何推理，新发现第15种可以密铺平面的凸五边形，展现了数学探索的奇妙与复杂性。

---

## 94. Caddy配置后量子密码与禁用256位ECC

**原文标题**: Caddy: PQC, Disabling 256-bit ECC, Using P-384 Let's Encrypt Cert

**原文链接**: [https://www.triplebit.org/blog/pqc-2026-caddy/](https://www.triplebit.org/blog/pqc-2026-caddy/)

本文介绍了Triplebit如何通过自定义构建Caddy服务器，实现对后量子密码学（PQC）算法的支持，并禁用不安全的256位椭圆曲线密码（ECC）。文章详细说明了如何替换Caddy二进制文件、在Caddyfile中配置TLS参数（包括使用P-384私钥、启用特定PQC曲线、指定Let's Encrypt的X2根证书等），并提供了验证配置的OpenSSL脚本。通过这些设置，增强了网站的加密安全等级，且未引入兼容性问题。

---

## 95. 网红在暴雨涨水的洛杉矶河漂流被捕

**原文标题**: Influencer arrested after rafting on storm-swollen Los Angeles river

**原文链接**: [https://www.yahoo.com/news/weather-news/articles/influencer-arrested-rafting-storm-swollen-015822651.html](https://www.yahoo.com/news/weather-news/articles/influencer-arrested-rafting-storm-swollen-015822651.html)

本周南加州遭遇强烈风暴袭击，洛杉矶河水位暴涨成激流。一名社交媒体网红雅各布·希尔豪斯乘充气艇在河中漂流并翻船，引发大规模搜救行动，耗费大量公共资源。消防部门对此予以强烈谴责并考虑追偿。周四上午，希尔豪斯在其好莱坞山的家中被美国移民和海关执法局特工拘留。联邦拘留记录显示，这名加拿大籍男子目前已被联邦拘留。此次风暴给当地造成严重洪涝灾害，该网红的危险博眼球行为在社交媒体上引发广泛批评。

---

## 96. OpenAI矩阵乘法论文解决计算机科学难题

**原文标题**: OpenAI's matrix multiplication paper solved a harder problem in computer science

**原文链接**: [https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/)

无法访问文章链接。

---

## 97. 多大型语言模型系统表现出鲁棒的语义崩塌

**原文标题**: Multi-large language model systems exhibit robust semantic collapse

**原文链接**: [https://www.nature.com/articles/s42256-026-01345-2?error=cookies_not_supported&code=f3e262ef-4ad0-4a41-95b6-fccfdd7ca6ee](https://www.nature.com/articles/s42256-026-01345-2?error=cookies_not_supported&code=f3e262ef-4ad0-4a41-95b6-fccfdd7ca6ee)

多智能体大型语言模型系统在自主生成任务中广泛应用，但本文实证发现，这些系统在闭环设置下会表现出显著的语义崩塌现象。在没有重新训练或权重更新的情况下，尽管表面上存在词汇变异，其语义表示却会出现系统性收敛。该模式跨越了不同的模型系列并在多轮交互中持续存在。测试的多种干预措施（包括解码参数、提示词设计、智能体组合、激活工程及强化学习）均未能可靠地恢复语义多样性。机制分析表明，语义崩塌与自回归生成的内在属性密切相关，这指出了多大模型系统在持续进行开放式探索时面临的持久限制。

---

## 98. AI数据中心购地花费超住宅开发商20倍

**原文标题**: AI data centers are paying up to 20x more than homebuilders for land

**原文链接**: [https://www.fastcompany.com/91653501/homebuilders-land-ai-data-centers-are-paying-more-says-acres-com-ceo](https://www.fastcompany.com/91653501/homebuilders-land-ai-data-centers-are-paying-more-says-acres-com-ceo)

根据Acres.com首席执行官的说法，随着人工智能技术的迅猛发展，科技巨头对算力基础设施的需求激增，导致AI数据中心在购买土地时的出价高达住宅开发商的20倍。这种现象反映了当前房地产市场上，土地资源正加速向高利润、高需求的科技基建领域倾斜，同时也给传统住宅建设和住房可负担性带来了新的压力。

---

## 99. Claude 依然容易受到旧的越狱漏洞攻击

**原文标题**: Claude still falls for old jailbreak exploits

**原文链接**: [https://spectrum.ieee.org/anthropic-ipo-security](https://spectrum.ieee.org/anthropic-ipo-security)

本文指出，人工智能巨头 Anthropic 的聊天机器人 Claude 仍然会受到已知旧越狱漏洞的影响。尽管研究人员向该公司报告了这些现有的安全漏洞，但 Anthropic 似乎并未作出有效回应。作者作为人工智能和网络安全研究员，揭示了该大模型在安全性维护和漏洞响应方面存在的不足。

---

## 100. Jiga (YC W21) 正在招聘高级产品经理重塑制造业

**原文标题**: Jiga (YC W21) Is Hiring Staff Product Manager to Make Manufacturing Great Again

**原文链接**: [https://jiga.io/about-us/](https://jiga.io/about-us/)

Jiga 是一家致力于打造全球最重要零件制造基干网络的初创公司（YC W21），目前正招聘高级产品经理。该公司业务增长迅速、现金流为正，采用远程优先和异步工作模式，不设繁文缛节，强调快速决策与高性能产出。Jiga 拥有来自工程、供应链和销售领域的顶尖人才，目前在工程、供应链、销售和市场等多个部门开放招聘职位，欢迎有志者加入。

---

