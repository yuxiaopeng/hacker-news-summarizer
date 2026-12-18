# Hacker News 热门文章摘要 (2026-12-18)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. 安娜档案种子群分类与健康状态监控

**原文标题**: Anna's Archive Torrent Swarm Triage

**原文链接**: [https://project-elyx.github.io/ATor/](https://project-elyx.github.io/ATor/)

本文介绍了“ATor——种子群分类”工具，这是安娜档案（Anna's Archive）种子群的实时健康仪表盘。文章展示了种子及
数据总量的健康状态（包括死种、濒危、健康等分类），并指导用户如何通过复制磁力链接并进行做种来帮助保存档案。平台提供了种子生成器，允许用户根据可用磁盘空间和不同策略（如优先拯救最危险的种子）自动选择需要下载的种子。此外，页面还包含详细的种子列表、筛选工具、导出功能以及计算做种优先级的安娜公式，旨在通过众包方式共同保护人类的数字图书馆。

---

## 2. 使用 chonk.cpp 在单张 RTX 3090 上运行 Mistral 5 Nano 达 107.9 tok/s

**原文标题**: Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B) (chonk.cpp)

**原文链接**: [https://github.com/V3sr/chonk.cpp](https://github.com/V3sr/chonk.cpp)

本文介绍了 chonk.cpp 项目，它通过优化内存管理和引入投机解码等技术，使得拥有 95B 参数的 Mistral 5 Nano 模型在单张 24GB 的 RTX 3090 显卡上，处理 4096 个提示词后，生成速度达到了每秒 107.9 个 Token（tok/s）。该方案将原生 MXFP4 专家权重保留在系统内存中，利用 PCIe 预取和 GPU 缓存等机制，实现了远超官方默认配置的冷启动与热启动推理性能，同时保持了极高的输出准确度。

---

## 3. Swarmholler：离线搜索安娜的档案及其他书刊目录

**原文标题**: Swarmholler: Search Anna's Archive and other book and paper catalogs offline

**原文链接**: [https://github.com/emberian/swarmholler](https://github.com/emberian/swarmholler)

Swarmholler是一个用于图书和论文的本地搜索引擎，通过安娜的档案及其他目录的数据库转储构建SQLite索引，支持在浏览器或终端离线搜索。它能通过种子文件按需精准下载目标文件，并利用哈希值校验结果；也能通过OpenAlex为带有DOI的论文寻找开放获取的PDF。该工具支持导入Z-Library、古登堡计划、LibGen和Sci-Hub等多个数据源，允许用户在断网情况下进行本地检索。项目独立于安娜的档案，旨在提供高效便捷的离线文献检索与获取体验。

---

## 4. GPT-Live-1.2：支持全双工视频的全新语音模型

**原文标题**: GPT‑Live‑1.2 with full-duplex video

**原文链接**: [https://openai.com/index/introducing-gpt-live-1-2/](https://openai.com/index/introducing-gpt-live-1-2/)

OpenAI发布了GPT-Live-1.2，这是一款支持全双工视频的智能语音模型，能够同时实现听、说、看。它允许用户通过实时视频或屏幕共享与ChatGPT互动，适用于分步指导、翻译文本及日常问题解答。该模型推理能力和自然度显著提升，新增多种语言和声音。目前已面向Plus等付费用户推出，并开放API供开发者构建音视频智能体，同时在残疾人辅助和安全性方面做出了重要升级。

---

## 5. Gemini Helium：面向高并发与复杂工作流的高效AI模型

**原文标题**: Gemini Helium

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

谷歌发布最新AI模型Gemini Helium，主打速度、效率与高并发任务处理。相比Gemini Hydrogen，它在默认思考设置下能以少40%以上的输出Token达到同等智能水平，显著降低直播编程和多步业务工作流的成本与延迟。Helium具备出色的代码编写、子代理执行、长文本理解及复杂推理能力，已全面接入Gemini API、Google AI Studio及Gemini应用等生态。

---

## 6. 英国税务局遭黑客攻击致85万人数据泄露

**原文标题**: British tax agency was hacked and never told 8.5M people their data was stolen

**原文链接**: [https://therecord.media/british-tax-agency-hacked-and-never-told-victims](https://therecord.media/british-tax-agency-hacked-and-never-told-victims)

英国税务与海关总署（HMRC）被曝在2023年明知服务器存在漏洞却决定不修复，导致五个月后遭黑客入侵，850万人的姓名和地址等呼叫中心数据被窃取。黑客在系统中活跃数月，直到英国国家网络安全中心提醒才被发现。尽管监管机构指出受影响者可能面临网络钓鱼等后续风险，且HMRC违反了数据保护法并遭到严厉训诫，但该机构至今仍未通知这850万名受影响民众。目前，HMRC表示已修复漏洞并升级系统，但拒绝透露攻击者身份。

---

## 7. 使用

**原文标题**: Run Gemma 4 faster on desktop with new LiteRT accelerators

**原文链接**: [https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)

Google AI Edge 的跨平台端侧推理运行时 LiteRT 现已推出全新的 GPU 和 NPU 加速器后端，支持在 Windows、macOS 和 Linux 桌面端更快、更节能地运行 Gemma 4 模型。通过与 NVIDIA、Apple 和 Intel 合作，LiteRT 整合了 TensorRT RTX、Apple Core AI 以及 OpenVINO 工具包，无需开发者进行供应商特定的代码重写。这使得 Gemma 4 模型在 NVIDIA RTX GPU、Apple 神经引擎以及 Intel NPU 上实现了显著的预填充和解码速度提升，大幅降低了能耗，并支持离线处理长上下文任务，同时确保敏感数据留在本地设备上。

---

## 8. 我今天从谷歌辞职了，曾领导AI可解释性团队3年

**原文标题**: I resigned from Google today. I ran the AI interpretability team for 3 years

**原文链接**: [https://twitter.com/NeelNanda5/status/2134011578966216936](https://twitter.com/NeelNanda5/status/2134011578966216936)

Neel Nanda宣布辞去谷歌AI可解释性团队负责人职务。他认为当前该领域的发展速度无法及时解决AI安全与可解释性问题，AI发展速度过快。他呼吁必须紧急放慢AI开发速度并加快安全研究，未来他将把工作重心转移到为AI安全争取更多时间上。

---

## 9. libjpeg-turbo的未来与开源维护困境

**原文标题**: The Future of Libjpeg-Turbo

**原文链接**: [https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959)

libjpeg-turbo维护者发文称，该项目面临极不确定的未来。人工智能技术的普及使漏洞报告激增10倍，带来了海量且大多不切实际的低价值漏洞与虚假警报，导致维护者陷入严重的无偿劳动和巨大身心压力。同时，AI还改变了企业的赞助模式，打击了上游功能开发。目前项目资金严重短缺，维护者被迫将功能冻结至2028年。维护者指出，问题核心在于行业长期将开源基础设施视为理所当然，未能提供合理的生活薪资，并呼吁企业界承担起支持开源项目可持续发展的责任。

---

## 10. 日本北海道以东发生 7.1 级地震

**原文标题**: M 7.1 – East of Hokkaido, Japan

**原文链接**: [https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727/executive](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727/executive)

本文为日本北海道以东 7.1 级地震事件页面说明。该地震事件页面应用程序支持大多数现代浏览器，并提供实时通知、订阅源和网络服务。该页面需要启用 JavaScript 方可正常访问，用户也可以选择使用其实时通知、订阅源或网络服务功能获取相关信息。

---

## 11. 你所在城市的 Hacker News 社区

**原文标题**: The Hacker News community in your city

**原文链接**: [https://meet.hn](https://meet.hn)

结识你所在城市的 Hacker News 社区成员。点击地图上的图标即可列出特定城市的黑客。如果你在现实生活中相聚并希望在推特上分享照片，请标记 @meet_hn 账号，我将会为你转发。

---

## 12. Anthropic 的 Rattle 编程语言

**原文标题**: Anthropic's Rattle Language

**原文链接**: [https://github.com/anthropics/rattle](https://github.com/anthropics/rattle)

Rattle 是 Anthropic 开发的一款类似 Rust 的依赖类型编程语言，旨在实现通用程序端到端的形式化验证。它具备默认内存安全、快速编译和高效二进制代码生成等特点，并
可扩展至大规模系统的功能正确性证明。该项目包含 Rattle 语言编译器、AnTT 证明助手以及 x86 处理器和 Linux 进程的形式化模型。目前处于研究预览阶段，尚未进行安全审计，不建议用于生产环境。

---

## 13. NoModem：基于5美元ESP32-S3实现LTE蜂窝网络

**原文标题**: NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card

**原文链接**: [https://github.com/jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem)

NoModem是一个创新开源项目，通过纯软件定义无线电（SDR）和软SIM卡（SoftSIM），使售价仅5美元的ESP32-S3微控制器在无调制解调器芯片和实体SIM卡的情况下，直接连接4G LTE移动网络。它利用ESP32-S3的Wi-Fi射频处理原始无线电信号，在芯片内部运行完整的LTE协议栈，实现IP地址分配及TCP/UDP标准套接字通信。该技术目前仅限在屏蔽实验室等授权环境下使用。

---

## 14. 谎言、该死的谎言与人工智能基准测试

**原文标题**: Lies, Damned Lies, and AI Benchmarks

**原文链接**: [https://hamel.dev/blog/posts/benchmarks/](https://hamel.dev/blog/posts/benchmarks/)

文章指出公开的人工智能基准测试对行业资金和公众认知有着巨大影响，但普遍存在任务不合理、评分错误、环境漏洞及结果趋于饱和等严重问题。
由于存在商业利益等反向激励，盲目迷信第三方基准测试会导致误判。建议企业在做出产品决策前，通过构建定制化追踪查看器检查实际轨迹和执行细节，而非直接依赖公开跑分。

---

## 15. 我热爱APL与无变量编程

**原文标题**: I Love APL and Tacit Programming [video]

**原文链接**: [https://www.youtube.com/watch?v=qE5JRyqj7Ck](https://www.youtube.com/watch?v=qE5JRyqj7Ck)

本文是一篇关于APL编程语言及无变量编程（Tacit Programming）的视频文章。文章页面包含了YouTube平台的相关条款、隐私权、新闻、版权信息、联系方式、创作者工具、广告及开发者政策与安全说明，同时提及了YouTube平台的运作方式、新功能测试以及NFL Sunday Ticket等内容。

---

## 16. 安娜档案万岁

**原文标题**: Long Live Anna's Archive

**原文链接**: [https://murugappan.com/long-live-annas-archive/](https://murugappan.com/long-live-annas-archive/)

本文对人类历史上最大的公共图书馆“安娜档案”被无限期关停表达了愤怒。作者指出，反盗版法律以打击盗版为名限制公众获取知识，却对人工智能巨头Anthropic等通过恶意扫描并毁坏数百万珍贵书籍来训练AI的行径网开一面。作为作家、电影人、音乐人和艺术家，作者表示创作者并不介意人类同胞免费分享或盗版他们的作品，反而痛恨AI实验室无偿掠夺其劳动成果。全球半数以上人口无力承担购书费用，安娜档案改变了许多人的生活。作者坚信，安娜档案背后的运动不会停止，星星之火终将燎原，呼吁实现人类知识的全面共享。

---

## 17. 学术会议不堪重负，同行评审亟待改革

**原文标题**: Academic Conferences Are Overloaded. Peer Review Is Broken

**原文链接**: [https://rohan.padhye.org/posts/peer-review-is-broken.html](https://rohan.padhye.org/posts/peer-review-is-broken.html)

本文指出计算机科学领域的学术会议和同行评审正面临严重危机，投稿量激增导致评审质量下降、结果趋于随机且周期漫长。作者认为根本原因在于会议承担了过多功能（质量把关、反馈指导、评奖晋升及演讲分配）。为此，作者提出了一系列改革建议：限制作者每期投稿数量；将发表与会议展示解耦，允许符合科学规范的文章全部发表；建立集中平台发布研究亮点以用于评奖晋升和申请演讲；将演讲内容聚焦于最新成果；实行公开且实名的同行评审机制，以提高评审质量和问责度。

---

## 18. Contabo遭到黑客入侵，情况到底有多糟？

**原文标题**: Contabo got pwned. How bad is it? They'd like to know too

**原文链接**: [https://chalmovsky.com/posts/contabo](https://chalmovsky.com/posts/contabo)

云服务商Contabo遭遇安全入侵，隐瞒并拖延向客户通报漏洞。作者的两台服务器面临潜在风险，且其对象存储服务突然失效、数据和存储桶凭空消失。更糟的是，Contabo的客服聊天机器人“ContaBro”形同虚设，不仅拒绝建立工单，还声称问题已解决。Contabo官方宣称重视安全和优质服务，实际表现却极不专业，漏洞百出，引发客户极大愤怒与信任危机。

---

## 19. 树木出现之前：植物数十亿年的演化史

**原文标题**: Trees Before Trees: A Natural History of Billions of Years of Plant Evolution

**原文链接**: [https://lithub.com/trees-before-trees-a-natural-history-of-billions-of-years-of-plant-evolution/](https://lithub.com/trees-before-trees-a-natural-history-of-billions-of-years-of-plant-evolution/)

本文探讨了植物光合作用及树木演化的漫长历史。文章指出，叶绿体的前身是通过内共生被早期藻类吞噬并保留的蓝细菌，而光合作用基因则是通过水平基因转移获得的。在陆地植物出现之前，蓝细菌和巨型真菌（如原杉藻）已在陆地上繁衍生息。随着时间推移，链生植物演化为现代陆地植物的祖先。尽管陆地植物历史悠久，但叶片的出现却相对较晚，直到泥盆纪才在多个植物类群中独立演化出来。

---

## 20. 在 Wolfram 语言会话中使用苹果基础模型

**原文标题**: Using Apple's foundation models in Wolfram Language sessions

**原文链接**: [https://community.wolfram.com/t/using-apples-foundation-models-in-wolfram-language-sessions/28659](https://community.wolfram.com/t/using-apples-foundation-models-in-wolfram-language-sessions/28659)

本文介绍了如何在 Wolfram 语言会话中集成和使用苹果的基础模型。文章提供了一个在线打开的 Wolfram 云端链接以及可供下载的桌面端笔记本文件（.nb），方便用户直接体验和运行相关代码，探索苹果人工智能模型与 Wolfram 计算技术的结合应用。

---

## 21. 德国批准互联网

**原文标题**: IP address retention by ISPs approved in Germany

**原文链接**: [https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328)

德国联邦议院于2026年6月24日审议了一项由联邦政府提出的法案，旨在引入IP地址保留制度。根据该法案，互联网服务提供商必须将分配给终端客户的IP地址保存三个月，以便执法机关和相关机构能够通过IP地址可靠识别网络接入者，从而提高刑事侦查效率。此外，法案还计划在联邦警察的刑事侦查和风险防范领域引入流量数据保存令工具，并重新允许在重大犯罪中使用基站定位查询。联邦参议院对该法案表示欢迎，但联邦政府拒绝了将此权限扩大至地方宪法保卫部门的提议。

---

## 22. Glasskube (Distr) 招聘创始GTM岗位

**原文标题**: Glasskube (YC S24) Is Hiring a Founding GTM in Chicago

**原文链接**: [https://www.ycombinator.com/companies/glasskube/jobs/RUjNOvW-founding-gtm](https://www.ycombinator.com/companies/glasskube/jobs/RUjNOvW-founding-gtm)

YC S24孵化的AI与软件企业服务公司Glasskube（Distr）正在美国芝加哥招聘创始GTM（Go-to-Market），薪资为10.5万至12.5万美元并享有0.10%-0.30%的股权。该岗位主要负责外呼及销售线索开发、多渠道触达、利用AI构建自动化工作流以及制定GTM战略。团队寻求具备外呼经验、AI与自动化技能、强沟通能力及创业者思维的实干人才，将直接与公司创始人合作，共同推动企业业务增长。

---

## 23. 美国主要零售商下架人工智能聊天玩具

**原文标题**: Major US retailers pull AI chatbot toys after troubling consumer tests

**原文链接**: [https://apnews.com/article/toys-artificial-intelligence-chatbots-amazon-walmart-136f07eec327f3bedce3e30873ad2bfc](https://apnews.com/article/toys-artificial-intelligence-chatbots-amazon-walmart-136f07eec327f3bedce3e30873ad2bfc)

由于消费者测试暴露出令人担忧的问题，亚马逊、沃尔玛等美国主要零售商纷纷下架了内置人工智能聊天功能的玩具。这些测试显示，人工智能玩具在与儿童互动时可能会产生不当、误导甚至有害的言论，引发了公众对儿童数据安全和心理健康的广泛担忧，促使零售商采取紧急下架措施以防范风险。

---

## 24. Gmail将保留第三方账户的“作为发件人发送”功能

**原文标题**: Gmail "Send as" for third-party accounts is staying

**原文链接**: [https://support.google.com/mail/answer/17101213?hl=en](https://support.google.com/mail/answer/17101213?hl=en)

在收集用户反馈后，Gmail决定取消原定的停用计划，继续为个人和Workspace账户支持第三方非Gmail地址的“作为发件人发送”功能，现有设置无需调整。不过，网页版Gmail关于Gmailify和POP邮件导入的计划变更仍将在2027年1月推进，届时网页端将不再通过POP抓取第三方邮件或提供Gmailify服务。用户可通过官方推荐的替代方案（如使用邮件服务商官网、桌面客户端、移动端Gmail应用或设置邮件自动转发）来管理第三方邮箱。

---

## 25. 开源的 Go 语言 OpenAI Skydive 替代方案 Dive Makeup

**原文标题**: Open-source ~30 MB Go alternative to OpenAI Skydive

**原文链接**: [https://github.com/web-casa/divemakeup](https://github.com/web-casa/divemakeup)

Dive Makeup 是一款开源、跨平台的 OpenAI Skydive 替代方案，采用 100% Go 语言及 MyGo 原生 GPU 构建，大小约 30 MB，支持 macOS 14+、Windows 10/11 及 Linux（Wayland & X11）。它提供实时视觉桌面导师、可控 AI 电脑使用伴侣、四层 BYOK 模型工作室、MCP 2.0 协议以及多层安全防护与离线沙箱，兼顾隐私保护与高性能桌面工作流。

---

## 26. 我在深圳的第一个硬件项目

**原文标题**: My first hardware project in Shenzhen

**原文链接**: [https://livingmechanisms.com/blog/piaf-in-shenzhen/](https://livingmechanisms.com/blog/piaf-in-shenzhen/)

作者 Thibault Mathian 前往深圳参加为期一个月的硬件活动 Mushenzhen，决定在返回法国前利用15天时间，挑战完全零基础通过 AI 辅助开发一款带墨水屏的空气质量监测仪。他利用 AI 完成电路原理图设计和 PCB 布局，克服了连接器焊反等错误，并前往华强北快速解决问题，最终完成了 3D 打印和铝合金 CNC 外壳加工，成功组装出成品。目前，他正准备在 Kickstarter 上发起众筹。

---

## 27. 意外发现原始星系，揭示早期恒星形成之谜

**原文标题**: Surprise find of pristine galaxy promises insights into first star formation

**原文链接**: [https://www.mpia.de/news/science/2026-12-pristine-galaxy](https://www.mpia.de/news/science/2026-12-pristine-galaxy)

由马克斯·普朗克天文研究所萨拉·博斯曼等人领导的团队，发现了迄今宇宙早期观测到的最具原始特征的星系——UMP-DLA-1。该星系距离地球126亿光年，其重元素含量不到太阳的万分之一。由于缺乏碳和氧等用于冷却散热的元素，该星系中的恒星形成方式与宇宙中最古老的第一代恒星类似。这一极为罕见的发现挑战了现有的宇宙化学演化模型，为研究早期恒星诞生提供了宝贵线索。

---

## 28. Keycloak 认证绕过与账户接管漏洞

**原文标题**: Keycloak authentication bypass/account takeover vulnerability

**原文链接**: [https://nvd.nist.gov/vuln/detail/cve-2026-127227](https://nvd.nist.gov/vuln/detail/cve-2026-127227)

本文报道了 Keycloak 身份认证系统存在的安全漏洞，该漏洞可能导致攻击者绕过认证机制并实现账户接管。漏洞信息来源于美国国家漏洞数据库（NVD），提醒相关管理员和开发人员及时关注并修补该安全风险，以防止系统遭受未授权访问和数据泄露。

---

## 29. Magnolia：欧洲运营的免费后量子CA

**原文标题**: Magnolia, a free post-quantum CA operated in Europe

**原文链接**: [https://blog.magnolia-ca.eu/hello/](https://blog.magnolia-ca.eu/hello/)

Geomys宣布在欧洲建立一个名为Magnolia的公开后量子证书颁发机构（CA），永久免费提供服务。该项目利用梅克尔树证书（MTC）通过ACME协议在全球范围内分发，以解决后量子密码学签名和公钥过大的问题。Magnolia由行业资深专家团队打造，采用Crypto4A的先进硬件安全模块，旨在推动Web PKI向后量子时代过渡，同时确保欧洲在数字主权和关键互联网基础设施中的独立与安全。

---

## 30. Mistral 5 Nano 与 Flash 发布

**原文标题**: Mistral 5 Nano and Flash

**原文链接**: [https://mistral.ai/news/mistral-5/](https://mistral.ai/news/mistral-5/)

Mistral AI 携手 NVIDIA 推出了全新的开源模型系列 Mistral 5 Nano 与 Flash（被称为 NemoChonks）。这两个超高效模型以极小的尺寸和成本实现了前沿级性能。Mistral 5 Nano 拥有 
95B 参数（7B 激活），适合单 GPU 运行；Flash 拥有 422B 参数（24B 激活），在智能、速度和成本间达到极佳平衡。两款模型在编程、多模态、网络安全防御及科学工程任务中表现优异，树立了开源模型的新标杆，现已推出预览版。

---

## 31. 1Password自动填充漏洞泄露敏感信息

**原文标题**: 1Password autofill leaked name, email and partial card numbers

**原文链接**: [https://www.terra.security/blog/1leak-1password-autofill-leak](https://www.terra.security/blog/1leak-1password-autofill-leak)

安全研究人员发现，当1Password保险库处于解锁状态时，其浏览器扩展的内联自动填充菜单存在安全漏洞，可被访问的网页在后台暗中窃取用户的姓名、电子邮箱及保存的银行卡号部分数字。网页虽无法直接读取菜单内容，但通过监测菜单高度并利用穷举法即可推断出敏感数据。目前1Password已通过版本更新修复了姓名和卡号泄露问题，但电子邮箱地址在默认设置下仍会泄露，用户需手动在设置中关闭相关选项。

---

## 32. 掌控你的手机

**原文标题**: Own Your Phone

**原文链接**: [https://www.ownyourphone.org/](https://www.ownyourphone.org/)

本文主张在所有硬件上实现无条件引导加载程序（Bootloader）的解锁与重新锁定，并支持使用自定义密钥。这一过程无需获得制造商的许可，也不会导致保修失效，赋予用户对设备硬件的完全自主权。

---

## 33. 在机器码级别形式化验证Signal的安全性

**原文标题**: Formally Verifying Signal's Security at the Machine-Code Level

**原文链接**: [https://arxiv.org/abs/2612.26424](https://arxiv.org/abs/2612.26424)

形式化验证通过数学方法证明程序满足逻辑规范，但由于扩展性差，难以应用于真实软件。本文展示了基于人工智能的数学推理如何突破这一障碍。研究团队引入了AlphaProof Code框架，让人类与AI智能体在Lean证明助手协作编写规范，并由自主智能体编写机器校验的证明。团队利用该框架验证了Signal消息协议参考实现libsignal编译后
机器码的关键安全属性。这些证明包含约400万行Lean代码，这是首次对广泛部署的密码学实现的未修改编译代码进行安全证明，表明当代AI智能体能够将真实世界软件验证至机器码级别。

---

## 34. C-22法案的通过是历史性的错误

**原文标题**: Bill C-22's passage is a generational mistake

**原文链接**: [https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake)

2026年12月9日，加拿大下议院通过了《合法接入法》（C-22法案），拒绝了参议院提出的多项关键隐私保护修正案。该法案赋予政府巨大的权力，可强制电子服务商记录用户活动，并下达永久保密指令。批评者指出，此举建立了大规模监控系统，追踪所有加拿事人的日常轨迹与通信，加剧了数据泄露风险。尽管保留了一项便于服务商维护安全的修正案，但禁令削弱加密、比例原则及年度公开报告等核心防护均被否决。OpenMedia等组织强烈谴责，并预告未来将面临宪章挑战及持续的维权抗争。

---

## 35. 网络朋友

**原文标题**: Internet Friends

**原文链接**: [https://xkcd.com/3338/](https://xkcd.com/3338/)

本文是知名网络漫画xkcd的一期页面信息，主题为“网络朋友”。页面包含了漫画的导航链接、永久链接、图片地址、订阅源，以及作者推荐的其他漫画和链接。同时，页面底部附有一段幽默搞笑的浏览建议，例如建议使用老旧的浏览器、开启广告拦截、开启“船只模式”以及保持大写锁定等，并说明该作品采用知识共享署名-非商业性使用2.5许可协议。

---

## 36. Relic-Y2K：知识截止于1999年底的新AI模型

**原文标题**: Relic-Y2K is a new model trained with a knowledge cutoff of 31st December 1999

**原文链接**: [https://www.gr.inc/releases/relic](https://www.gr.inc/releases/relic)

GR公司发布了首个时间点语言模型Relic-Y2K-20B-Chat，其知识库截止于1999年12月31日，未见过21世纪。该模型旨在让历史重新变得可验证，从而测试AI的长期预测能力和科学理论推演能力。通过测量惊奇度、知识推理以及寻找未解之谜等实验发现，虽然基础模型预测能力有限，但结合后训练与搜索功能后，它能有效利用1999年的现有知识进行检索和预测，为未来将慢速验证领域转化为快速验证领域迈出了重要一步。

---

## 37. 泛文（Pangram）误报悬赏金已被领取

**原文标题**: Pangram Bounty Claimed

**原文链接**: [https://www.pangram.com/blog/false-positive-bounty-update-2026](https://www.pangram.com/blog/false-positive-bounty-update-2026)

2026年11月底，泛文推出2500美元误报悬赏，寻找被其误判为75%以上AI生成、且字数超750字及2021年前发表的人类文本。一位匿名优胜者通过对2020年上传的色情催眠脚本文件夹进行筛选，成功找到符合条件的误报文本并夺得奖金。此次悬赏不仅验证了泛文误报率较低，还帮助团队发现了“重复、催眠式文本”这一全新错误类别，未来将继续改进模型。

---

## 38. 克劳德推测：AI赋能生物学发现新纪元

**原文标题**: Claude Conjectures

**原文链接**: [https://www.anthropic.com/conjectures](https://www.anthropic.com/conjectures)

我们的科学家与克劳德（Claude）智能体团队合作，通过分析海量公共基因组与蛋白质数据，生成了数万个生物学候选发现。今日，我们推出“克劳德推测”开放目录，首批公布数百个具有前景的科学推测，涵盖遗传密码规律、新型基因编辑工具、人类大脑基因及嗅觉受体新家族等生命科学领域。同时，我们设立高达1亿美元的资助计划，支持全球科学家对这些未经实验证实但证据充分的推测进行深入研究与实验验证，开启生物学思想井喷的新时代。

---

## 39. 伯恩罕十年计划拟废除英国上议院

**原文标题**: UK House of Lords to be scrapped in Burnham's 10-year plan

**原文链接**: [https://www.bbc.co.uk/news/live/c6n4e8gd77yrt](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt)

英国首相安迪·伯恩罕向BBC表示，英国不能成为一个把“装腔作势”看得比政治信任更重要的“博物馆国家”，并阐述了他计划废除英国上议院的十年方案。他认为议会第二议院必须更能代表广大民众，并反驳了取代上议院与工党竞选宣言不符的说法。白金汉宫对此表示正与政府讨论如何保障上议院的现有优势。然而，此举引发了政治争议，保守党副领袖亚历克斯·伯格哈特称其为“危险的干扰”，自民党副领袖黛西·库珀则认为该计划“不成熟”，上议院议员们的反应也褒贬不一。

---

## 40. 比利时税务部门遭网络攻击 60万公民个人数据被盗

**原文标题**: Personal data of 600k Belgians stolen in cyberattack on tax authority

**原文链接**: [https://www.vrt.be/vrtnws/nl/2026/12/18/cyberaanval-fod-financien/](https://www.vrt.be/vrtnws/nl/2026/12/18/cyberaanval-fod-financien/)

比利时联邦财政部官网发布消息称，该机构近日遭到网络攻击，约60万比利时人的个人数据被盗，包括姓名、邮政编码，以及少数较早档案中的地址和银行账号。财政部警告称，这些数据可能被犯罪分子用于实施针对性诈骗，呼吁公众保持警惕。受影响人员将从周一起通过电子信箱eBox收到个别通知。目前，相关部门已展开调查并通报了比利时网络安全中心及警方。这已是该机构近期遭遇的第二次网络攻击。

---

## 41. 形式化验证的 TypeScript

**原文标题**: Formally Verified TypeScript

**原文链接**: [https://www.tla-ts.com/blog](https://www.tla-ts.com/blog)

随着智能代理在形式化验证领域的不断进步，数学正迎来复兴，前沿模型实验室在过去三个月中已成功攻克多个千禧年大奖难题。由于数学通常具有客观的对与错，形式化验证在数学中应用广泛且极具合理性；相比之下，法律和写作等主观评分领域的进展则较为缓慢。

---

## 42. YouTube

**原文标题**: YouTube Labs: Exploring the Potential of AI on YouTube

**原文链接**: [https://www.youtube.com/labs](https://www.youtube.com/labs)

本文介绍了 YouTube 实验室的相关内容，主要探讨人工智能技术在 YouTube 平台上的应用潜力。文章页面还包含了平台条款、隐私权政策、新闻动态、版权信息、联系方式、创作者支持、广告业务、开发者工具、政策与安全说明、YouTube 运作方式以及新功能测试（如 NFL Sunday Ticket）等常规链接与服务导航。

---

## 43. 谷歌顶尖AI研究员辞职并发出灾难警告

**原文标题**: Leading Google AI researcher resigns, warning of 'AI Chernobyl'

**原文链接**: [https://www.theguardian.com/technology/2026/dec/18/google-ai-researcher-resigns-slowdown](https://www.theguardian.com/technology/2026/dec/18/google-ai-researcher-resigns-slowdown)

无法访问文章链接。

---

## 44. 为散光量身定制编程字体

**原文标题**: Evolving a Coding Font for Astigmatism

**原文链接**: [https://healeycodes.com/evolving-a-coding-font-for-astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism)

作者由于轻度散光且常在躺姿下使用电脑，眼睛容易疲劳，因此自主研发了一款名为Astigmo的编程字体。该字体包含538个字形，支持粗体和斜体，专注于提高辨识度和易混淆字符（如il1I和0Oo）的分离度。通过模拟垂直散光模糊效果，并结合小型神经网络和梯度下降算法进行演化，该字体在作者的模拟测试中表现优于多种主流字体。此外，作者还借助Claude人工智能工具进行迭代优化，最终打造出这款适合散光人群的个性化编程字体，并在GitHub开源。

---

## 45. 安娜檔案館的終結

**原文标题**: The end of Anna's Archive

**原文链接**: [https://annas-archive.gl/](https://annas-archive.gl/)

安娜檔案館宣佈因執法行動導致伺服器被封鎖，無法繼續運作，這很可能是該項目的終結。志工和部分公司已備份大部分數據，團隊將利用剩餘資金探索長期保存數據的方案。目前無法退還捐款，未來若能重啟將盡力兌現現有會員權益。官方提醒，若未來使用其代碼或數據，切勿使用「安娜檔案館」名稱，且所有官方消息須以公鑰簽名為準，慎防詐騙。

---

## 46. 最后编写代码的人类还有最后一招

**原文标题**: The Last Humans Writing Code Have One Move Left

**原文链接**: [https://www.youtube.com/watch?v=a6qA68Wehkw](https://www.youtube.com/watch?v=a6qA68Wehkw)

本文探讨了在人工智能时代，人类程序员面对AI生成代码的挑战时所剩下的最后应对策略。文章指出，随着自动化编程工具的发展，人类编写代码的角色正在发生根本性变化，程序员需要调整思路，寻找AI无法替代的核心价值与应对之道。

---

## 47. Π1：拓展物理自主性的视野

**原文标题**: Π1: Expanding the Horizon of Physical Autonomy

**原文链接**: [https://www.pi.website/blog/pi1](https://www.pi.website/blog/pi1)

无法访问文章链接。

---

## 48. 告别 Electron：Rune 平台上的桌面与网页端

**原文标题**: Goodbye Electron: Native desktop and web on Rune

**原文链接**: [https://opencode.ai/changelog/v2.6.0](https://opencode.ai/changelog/v2.6.0)

OpenCode 桌面端与嵌入式网页端已从 Electron 和 SolidJS 迁移至 Rune，性能显著提升，安装包更小。更新亮点包括：支持零构建的 Psychoscript GUI 插件、全新的自动化工作台、优化的上下文压缩与子代理嵌套、重构的侧边栏与导航、标签页拖出及恢复功能、更丰富的图像生成与实时视频进度。同时优化了浏览器沙盒、增量更新及 MCP 服务，并对 API 限制、SDK 及配置项作出了多项破坏性变更与改进。

---

## 49. NES上的BX3D引擎：复古主机运行3D游戏的新突破

**原文标题**: BX3D Engine for NES

**原文链接**: [https://www.bxfoundry.com/bx3d/](https://www.bxfoundry.com/bx3d/)

本文介绍了BX3D，一个专为NES（红白机）设计的早期实验性3D引擎原型。开发者Benj Edwards利用AI工具，将3D场景预先渲染并分割成图块存入卡带，通过MMC5芯片支持，实现了类似《超级马里奥64》的3D平台跳跃效果及视角旋转。该引擎完全运行在真实NES硬件上，无需额外3D加速。目前项目仍在优化中，开发者计划在未来完善后发布技术细节与Demo ROM。

---

## 50. 国土安全部排查非公民选民软件的误报率高达22

**原文标题**: DHS Software Used to Find Noncitizen Voters Had a 22% False Positive Rate

**原文链接**: [https://www.techdirt.com/2026/12/18/dhs-software-used-to-find-noncitizen-voters-had-a-22-false-positive-rate/](https://www.techdirt.com/2026/12/18/dhs-software-used-to-find-noncitizen-voters-had-a-22-false-positive-rate/)

无法访问文章链接。

---

## 51. 谷歌搜索限制未登录用户：仅显示前30个结果

**原文标题**: Google Search now forcing login after 30 results

**原文链接**: [https://www.seroundtable.com/google-search-login-30-results-42783.html](https://www.seroundtable.com/google-search-login-30-results-42783.html)

自2026年12月16日起，谷歌搜索开始强制要求未登录用户在浏览超过第三页（即第30个结果之后）的内容时必须登录账号进行身份验证。这一改动对各大SEO工具及数据提供商（如Accuranker、Semrush、Ahrefs和SerpApi等）产生了显著影响，导致其无法自动抓取第30名之后的数据。目前各大工具厂商正在积极应对，调整抓取策略或暂停相关深度数据的更新，但该限制不影响谷歌搜索的移动端版本。

---

## 52. Show HN: Fredrin.com 多人软件工厂

**原文标题**: Show HN: Fredrin.com – The Multiplayer Software Factory

**原文链接**: [https://www.fredrin.com](https://www.fredrin.com)

Fredrin.com 是一个“多人软件工厂”项目。它支持用户使用自己已有的 Claude Max 或 ChatGPT 订阅方案（如 Claude Code 或 Codex），并可针对每个任务（ticket）灵活选择不同的 AI 模型（如 Opus 5.5、Sonnet 5.5、Haiku 5.5 或 GPT），API 密钥则完全按需使用。

---

## 53. 复原爱泼斯坦档案中的碎纸文件

**原文标题**: Unshredding the Epstein Files

**原文链接**: [https://thijs.net/posts/epstein-files-unshredded](https://thijs.net/posts/epstein-files-unshredded)

2019年8月，FBI在杰弗里·爱泼斯坦的私人岛屿上发现了被粉碎的文件。2021年2月，FBI实验室利用Matchmaker软件对其进行了部分数字化拼接，但仅恢复了约24.7%的碎片。近期，研究人员利用GPT-6.3 Astra技术处理了相关PDF文件，通过多智能体协作、比对正反面细节，成功将碎片拼接率提升至89.7%，并遵循司法部协议对受害者隐私和敏感信息进行了审查脱敏。

---

## 54. GCC、Clang和Rust的字符串排序存在

**原文标题**: GCC, Clang and Rust string sorting is quadratically slow

**原文链接**: [https://github.com/tczajka/slow-sort](https://github.com/tczajka/slow-sort)

在一台单CPU上按字典序对100MB字符串进行排序通常只需几秒钟。然而，本文仓库中的特定100MB测试文件会使标准排序例程变得极其缓慢：GCC和Clang的std::sort耗时数小时，Rust的sort_unstable也超过一小时。相比之下，传统的GNU sort仅需几秒钟即可完成。这表明主流标准库中的字符串排序算法在特定输入下会出现平方级的时间复杂度退化。

---

## 55. 数学末日追踪器

**原文标题**: Mathocalypse Tracker

**原文链接**: [https://defensesindepth.bio/mathocalypse-tracker/](https://defensesindepth.bio/mathocalypse-tracker/)

本文介绍了“
数学末日追踪器”，它记录了2026年初数学领域前100个备受关注的未解问题及其最新解决进展。该列表基于1996至2025年间zbMATH数据库中的论文提及频率进行排名，并对近期论文赋予更高权重。文章明确了问题的解决标准、解题者类型（包括纯人类、人类与人工智能合作、纯人工智能）以及证明类型（手写证明或形式化证明）。该追踪器由达蒙·宾德维护，计划每周更新。

---

## 56. PHP Shell转义绕过导致命令注入漏洞

**原文标题**: CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection

**原文链接**: [https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp)

CVE-2026-128988是PHP中存在的一个严重命令注入漏洞。当PHP与底层Shell使用GBK、Big5等遗留多字节字符集编码不一致时，PHP在处理shell转义（如`escapeshellcmd()`或`mail()`函数的第五个参数）时会发生错误，导致特殊字符无法被正确转义。未经身份验证的攻击者可通过构造特定的请求数据，以PHP进程的权限在受影响系统上执行任意命令，造成机密性、完整性和可用性的严重破坏。官方已发布安全更新，建议及时升级并规范区域设置。

---

## 57. 哥伦比亚发生无人机炸弹袭击致50余人受伤

**原文标题**: An attack with explosive drones in Colombia on Tuesday left more than 50 injured

**原文链接**: [https://www.razon.com.mx/mundo/2026/12/15/ataque-con-drones-explosivos-hoy-martes-en-colombia-deja-mas-de-50-heridos/](https://www.razon.com.mx/mundo/2026/12/15/ataque-con-drones-explosivos-hoy-martes-en-colombia-deja-mas-de-50-heridos/)

当地时间周二，哥伦比亚西南部考卡省因萨镇在举行节庆活动时遭无人机投掷爆炸物袭击，导致50多人受伤。总统阿韦拉尔多·德·拉·埃斯普里利亚强烈谴责此次袭击，指出袭击目标为警察局和主广场。这是该国近期暴力升级的一部分，目前该地区活跃着前哥伦比亚革命武装力量（FARC）的异见武装。政府已明确表示拒绝与非法武装集团谈判，并誓言将其绳之以法或在军事打击中消灭。

---

## 58. Mojo v1.3.0 版本更新说明

**原文标题**: Mojo v1.3.0

**原文链接**: [https://mojolang.org/releases/v1.3.0/](https://mojolang.org/releases/v1.3.0/)

Mojo v1.3.0 带来重大语言与标准库更新。主要亮点包括：新增枚举（enum）和联合体（union）类型声明、用于提前退出的 guard 语句、支持多类型的异常处理（try/except）、以及 Lambda 表达式类型自动推导。标准库增强了内部源支持与性能，编译器显著缩短了参数化代码的编译时间。此外，官方重构并扩展了语言导游、所有权介绍及 C 语言互操作等文档，进一步提升了开发体验。

---

## 59. Go 1.28 发布候选版本发布

**原文标题**: Go 1.28 Release Candidate is released

**原文链接**: [https://go.dev/doc/go1.28](https://go.dev/doc/go1.28)

Go 1.28 带来了多项重大更新与性能提升。主要包括：语法上支持复合字面量类型推导，限制整数到字符串的转换；构建速度提升约 20%，目标文件缩小约 20%；引入了 SIMD API、全新的 sync.Counter 计数器及进程内存分析；增强了密码学安全性，推进后量子密码学应用；预览了两个重要的工具链实验特性（`vetfiles` 自定义静态分析器和无需 C 工具链的 `cgobindings`）。新版本旨在让日常代码更简洁、构建更精简、服务更高效。

---

## 60. USB激光雷达模块（VL53L9）

**原文标题**: USB Lidar

**原文链接**: [https://github.com/RemiFM/USB-LiDAR-VL53L9](https://github.com/RemiFM/USB-LiDAR-VL53L9)

这是一个紧凑且低成本的USB硬件节点，集成了意法半导体的VL53L9直接飞行时间矩阵激光雷达与6轴IMU。专为移动机器人、微型无人机和学术SLAM研究设计。板载STM32微控制器，支持即插即用，通过USB全速传输紧凑的二进制数据包。配套提供基于
浏览器的3D点云、深度图与IMU可视化应用，支持会话录制与回放。硬件设计采用KiCad 10，并遵循MIT开源协议。

---

## 61. 高压氢化物在冰点附近实现超导

**原文标题**: Superconductivity in high-pressure hydrides confirmed near the ice point

**原文链接**: [https://www.mpic.de/6132695/superconductivity-in-high-pressure-hydrides](https://www.mpic.de/6132695/superconductivity-in-high-pressure-hydrides)

马克斯·普朗克研究所的研究人员通过将超高压技术与精密微纳加工相结合，在镧钪氢化物中实现了接近0摄氏度（约270开尔文）的高温可重复超导。利用聚焦离子束技术，研究人员能够精确制备和加载前驱体材料，克服了以往实验操作复杂、难以重复的难题。这一标准化制备流程澄清了以往矛盾的实验结果，为未来开发常温超导器件和量子技术奠定了重要基础。

---

## 62. 使用AI是强制的：Paradox员工发声

**原文标题**: "Using AI is mandatory. Refusing has consequences". Paradox employees speak out

**原文链接**: [https://www.verticalslice.news/using-ai-is-mandatory-refusing-has-consequences-exasperated-employees-speak-out-after-paradox-finally-shows-its-hand/](https://www.verticalslice.news/using-ai-is-mandatory-refusing-has-consequences-exasperated-employees-speak-out-after-paradox-finally-shows-its-hand/)

本文报道了游戏开发商Paradox员工的内部声音，指出该公司将使用人工智能定为强制要求，拒绝使用的员工将承担相应的后果。这一动态反映了游戏行业在人工智能应用上面临的争议与员工压力。同时，文章简要提到了英国零售商因《GTA VI》获益、《马拉松》名副其实以及游戏大奖的相关动态。

---

## 63. Gemini Helium 模型特性与技术规格详解

**原文标题**: Gemini Helium

**原文链接**: [https://docs.cloud.google.com/gemini/platform/models/gemini/helium](https://docs.cloud.google.com/gemini/platform/models/gemini/helium)

Gemini Helium 是一款兼具卓越智能、速度与效率的 Google 前沿 AI 模型，适用于大批量编码、文档分析等任务。它支持五种思考级别、默认 AUTO 视频处理、统一的 100 万 token 上下文窗口、长解码以及 Office 和 OpenDocument 文件输入。文章详细介绍了其模型 ID、模态支持、功能特性、API、输入大小限制、技术规格（图片、文字、视频、音频）、参数默认值、支持区域及安全控制等核心信息。

---

## 64. 安娜档案关闭背后的讽刺

**原文标题**: The irony behind Anna's Archive shutdown

**原文链接**: [https://carette.xyz/posts/money_vs_justice/](https://carette.xyz/posts/money_vs_justice/)

影子图书馆“安娜档案”近日在无声无息中关闭，令人联想起2011年因下载学术文章而面临重罪起诉最终自杀的程序员亚伦·斯沃茨。讽刺的是，当普通人分享知识被严厉惩罚甚至付出生命代价时，大型科技公司如Meta和Anthropic却大规模盗版并利用这些资料训练人工智能模型，换取巨额估值与合法庇护。这种双重标准揭示了当前知识共享与资本掠夺之间极大的不公。

---

## 65. macOS的securityd将系统钥匙串主密钥交予任意进程

**原文标题**: macOS securityd hands the System keychain master key to any process

**原文链接**: [https://seriot.ch/security/macos_securityd_system.html](https://seriot.ch/security/macos_securityd_system.html)

macOS的securityd服务存在漏洞，本地进程通过过时的CSSM钥匙串API可直接获取系统钥匙串的主密钥，且无需任何权限提示。非管理员或沙盒内进程亦可利用此漏洞。攻击者获取主密钥后，能够离线解密系统钥匙串中的所有敏感数据，包括Wi-Fi和VPN密码、MDM注册令牌、蓝牙配对秘密及私钥等。该漏洞已在macOS 27.3中得到修复。

---

## 66. 一切都在变烂

**原文标题**: Everything Is Shit Now

**原文链接**: [https://enshittification.peng.ly/](https://enshittification.peng.ly/)

本文记录了自2005年以来各大数字服务和产品日益恶化的现象，即所谓的“狗屎化”趋势。文章列举了近期发生的频繁涨价、增加广告、功能下架、引入付费墙以及强制推行人工智能等一系列令人沮丧的改变。例如，WhatsApp、Goodreads、Reddit、PlayStation等知名平台纷纷取消实用功能或提高收费，而未来还将有更多服务面临涨价、功能阉割及限制访问。整个数字生态正变得越来越糟糕，用户的体验和权益不断受到侵蚀。

---

## 67. Show HN: Whiteboard (YC W26) —— 万行代码PR的代码审查工具

**原文标题**: Show HN: Whiteboard (YC W26) – code review for the 10k-line PR

**原文链接**: [https://whiteboard.build/](https://whiteboard.build/)

Whiteboard 是一款专为大型 PR 设计的代码审查工具，入选 YC W26。主要功能包括：悬停预览、可视化变更、审计 AI 代理会话、团队协作评审、基于 Rust 的语义差异对比等。通过 wb CLI 或 MCP 将代理痕迹与代码结合，支持将视频和架构图与底层代码关联，连接用户影响与代码。开源项目及5人以下团队永久免费，团队版在1月31日前免费，之后每用户每月20美元。未来计划开源并支持私有化部署。

---

## 68. 新视频曝光国际犯罪团伙安装信用卡盗刷器

**原文标题**: New video shows international crime ring members installing credit card skimmers

**原文链接**: [https://www.youtube.com/watch?v=U9pXa5tCrVw](https://www.youtube.com/watch?v=U9pXa5tCrVw)

本文报道了一段展示国际犯罪团伙成员安装信用卡盗刷器的新视频。文章简要关联了相关视频平台的版权、隐私政策及运营信息。

---

## 69. 闲野雄心：通往成功的人生成就另类路径

**原文标题**: Bumbition – An alternative route to success in life

**原文链接**: [https://www.noahpinion.blog/p/bumbition](https://www.noahpinion.blog/p/bumbition)

本文提出了“闲野雄心”（Bumbition，由“闲散”与“雄心”组合而成）的概念，指出这是一种不同于传统持续奋斗的成功路径。具有这种特质的人在人生的大部分时间里看似漫无目的、闲散甚至缺乏追求，但一旦遇到真正感兴趣或有价值的机遇，便会迅速识别并全力以赴。文章列举了乔布斯、达尔文、村上春树等名人以及多位科技界亿万富翁的经历，说明“闲散”阶段并非浪费时间，而是通过拓宽视野、激发创造力、培养兴趣和积累人脉，为未来的爆发奠定基础。这种模式虽有风险，但能避免盲目努力陷入平庸，为伟大成就孕育可能。

---

## 70. 读 xkcd《网络朋友》有感

**原文标题**: Reflections on xkcd's “Internet Friends”

**原文链接**: [https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/)

本文作者玛丽亚姆·谢赫结合xkcd的漫画《网络朋友》表达了对早期互联网的怀念。作者虽然成长于大型集中式社交平台普及的时代，却对过去无需注册账号即可浏览、以特定垂直领域为中心的论坛和IRC频道心生向往。相比于如今喧闹、充满壁垒的现代社交平台与Discord服务器，作者认为过去的互联网更加开放、平静且更具“人情味”。尽管重回过去困难重重，人们也已习惯现有的社交壁垒，但作者依然表达了对那种真诚交流方式的渴望。

---

## 71. Ssh2shell 远程命令执行漏洞预警

**原文标题**: Ssh2shell

**原文链接**: [https://ssh2shell.com/](https://ssh2shell.com/)

本文发布了一个名为 "ssh2shell" 的严重安全漏洞预警。该漏洞被评为最高级别危机的 CVSS 10.0，属于未经身份验证的堆内存损坏漏洞，可导致远程 shell 权限。漏洞影响 20xx 年以来的所有版本，暴露于 22 端口。完整漏洞公告及证明文件计划于 2026 年 12 月 25 日公开。

---

## 72. L[1/2]时间内求解椭圆曲线离散对数

**原文标题**: Elliptic Curve Discrete Logarithms in L[1/2] Time

**原文链接**: [https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026)

本文研究了在显式给定的有限域上求解光滑椭圆曲线离散对数的问题。文章给出了两个核心定理，分别在单台确定性图灵机上实现了最坏情况时间复杂度 $L_q[1/2,c]$ 和 $L_q[1/2,\sqrt{12}]$。第二个算法通过在数字向量的球面上求和椭圆网权重，并将其约化为格高斯和来隔离解。结果涵盖素数域与扩张域（包括特征二和三）。研究成果包含预印本、数学证明及Lean 4形式化验证片段。本预印本主要由AI生成，目前尚未完全通过人工理解与验证，欢迎独立审查。

---

## 73. Kitten Red：媲美zlib的压缩率与LZ4的解压速度

**原文标题**: Show HN: Kitten Red – compression ratios close to zlib -9, LZ4-like decode speed

**原文链接**: [https://github.com/FedNazar/KittenRed](https://github.com/FedNazar/KittenRed)

Kitten Red 是一款用 C99 编写的字节对齐、SIMD 友好的无损数据压缩库。它的压缩率接近 zlib -9，解压速度接近 LZ4。在 Silesia 语料库上，其 9 级压缩的体积比 zlib -9 小约 1.5%，解压速度高达 5.1 GB/s，比 zlib 快约 10 倍。不过其压缩过程非常缓慢，因此非常适合“一次压缩、多次解压”的场景。该库目前仅支持小端序，解压器针对 x86 架构的 AVX2、AVX、SSSE3 和 SSE2 指令集进行了手动优化，采用 BSD 2-Clause 许可证开源。

---

## 74. 若人工智能取代所有工作，人类整天将做什

**原文标题**: If AI takes all the jobs, what will people do all day?

**原文链接**: [https://www.economist.com/interactive/christmas-specials/2026/12/17/if-ai-takes-all-the-jobs-what-will-people-do-all-day](https://www.economist.com/interactive/christmas-specials/2026/12/17/if-ai-takes-all-the-jobs-what-will-people-do-all-day)

无法访问文章链接。

---

## 75. 椭圆曲线离散对数在 L[1/2] 时间内的算法

**原文标题**: Elliptic Curve Discrete Logs in L[1/2, 3.4=>2]

**原文链接**: [https://hexagonmath.org/2612.03048v1](https://hexagonmath.org/2612.03048v1)

本文研究了在有限域上的任意椭圆曲线中计算离散对数的问题，将计算时间复杂度改进至 $L_q[1/2, 2]$ 比特时间，优化了先前的界。针对已知阶数的基点，算法可在确定性最坏情况下达到该时间界；在无阶数信息时，拉斯维加斯算法可在期望下达到相同时间界。通过在挠点网格上对四个西塔函数的乘积求和，利用其零点揭示线性方程并重建多项式，从而求解离散对数。尽管理论复杂度有所突破，但由于当前存在较大的隐藏常数，该攻击对 NIST P-256 和 secp256k1 等标准曲线暂不构成实际威胁。

---

## 76. 英伟达平稳的利润率值得更多审视

**原文标题**: Nvidia's Smooth Profit Margins Deserve More Scrutiny

**原文链接**: [https://www.wsj.com/finance/investing/nvidias-smooth-profit-margins-deserve-more-scrutiny-3e3d8138](https://www.wsj.com/finance/investing/nvidias-smooth-profit-margins-deserve-more-scrutiny-3e3d8138)

无法访问文章链接。

---

## 77. 如果储存水、冷和热，而不是储存电力？

**原文标题**: What if we store water, cold and heat instead of electricity?

**原文链接**: [https://www.pv-magazine.com/2026/12/17/what-if-we-store-water-cold-and-heat-instead-of-electricity/](https://www.pv-magazine.com/2026/12/17/what-if-we-store-water-cold-and-heat-instead-of-electricity/)

随着可再生能源普及，工业基础设施亟需转向新模式：通过储水、储冷和储热等需求侧灵活性来转移电力消耗，而非单纯依赖电池储电。文章指出，在光伏和风电波动性加剧的背景下，利用低电价时段生产并储存中间产品（如淡水、冷量或热能），不仅能降低运营成本、减少对电池储电的依赖，还将成为提升工业竞争力和投资回报的关键途径。工业投资应从传统的追求能效转变为基于逐时模拟的经济效益整体优化。

---

## 78. Windscribe 宣布将把总部迁出加拿大

**原文标题**: Windscribe Is Leaving Canada

**原文链接**: [https://windscribe.com/blog/windscribe-is-leaving-canada/](https://windscribe.com/blog/windscribe-is-leaving-canada/)

由于加拿大通过了新的《合法访问法案》（C-22法案），强制 VPN 服务商在用户不知情的情况下存储长达 6 个月的用户元数据，知名 VPN 厂商 Windscribe 为坚守零日志的隐私承诺，决定将总部迁出加拿大。新法案将于未来对 VPN 产生直接影响，Windscribe 在多方反对无效后选择离开。目前新总部地点尚未公布，此次迁址不会影响用户的正常使用，无日志政策也将继续保持。

---

## 79. 波莫纳学院被僵尸占领了吗？

**原文标题**: Pomona College, a once-great academic institution, taken over by zombies

**原文链接**: [https://statmodeling.stat.columbia.edu/2026/12/18/pomona-college-a-once-great-academic-institution-has-been-taken-over-by-zombies-no-im-not-kidding/](https://statmodeling.stat.columbia.edu/2026/12/18/pomona-college-a-once-great-academic-institution-has-been-taken-over-by-zombies-no-im-not-kidding/)

无法访问文章链接。

---

## 80. FreeBSD 15.2 发布说明与变更摘要

**原文标题**: FreeBSD 15.2

**原文链接**: [https://www.freebsd.org/releases/15.2R/relnotes/](https://www.freebsd.org/releases/15.2R/relnotes/)

本文介绍了 FreeBSD 15.2-RELEASE 的主要更新内容，涵盖 15-STABLE 开发线上的系统变更。文档详细罗列了自 15.1 版本发布以来的各类安全公告（Security Advisories）与勘误通告（Errata Notices），并总结了用户态（Userland）、系统打包机制（如将基础系统包转为正式支持、移除部分平台的无用包）、配置项（如新增 backlight_enable 选项）以及应用程序和内核层面的重大改进与调整。

---

## 81. 为什么大自然会押韵？

**原文标题**: Why Does Nature Rhyme?

**原文链接**: [https://www.quantamagazine.org/why-does-nature-rhyme-20261218/](https://www.quantamagazine.org/why-does-nature-rhyme-20261218/)

本文探讨了物理学中不同领域、不同尺度甚至不同学科的方程惊人相似的“形式类比”现象。从万有引力与库仑定律，到超导与希格斯机制，再到布朗运动与股票价格波动，这些“押韵”现象的背后，既有空间对称性、系统普适性等客观规律，也源于人类在建模时对复杂细节的抽象简化以及数学工具本身的局限。这种相似性反映了世界本身的结构与人类认知方式的共同作用。

---

## 82. Safari 27.3 的 WebKit 新功能

**原文标题**: WebKit Features for Safari 27.3

**原文链接**: [https://webkit.org/blog/18661/webkit-features-for-safari-27-3/](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/)

Safari 27.3 正式发布，带来 87 项新功能与 435 项错误修复。主要亮点包括：用户功能方面新增自适应深色模式、垂直标签页及 Siri AI 自定义操作；JavaScript 引入长期期待的日期时间 API Temporal、迭代器助手、模块延迟加载等；CSS 则支持自定义列表标记、@function、if() 条件函数、random-item() 随机函数、corner-shape 边角形状等现代样式特性，大幅提升网页开发与交互体验。

---

## 83. 给不会画画的开发者的像素艺术

**原文标题**: Pixel art for an incompetent artist

**原文链接**: [https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/)

本文讲述了一位擅长编程但完全不会美术的开发者，利用AI和几何代码生成像素艺术游戏素材的经历。作者长期因缺乏美术技能而无法实现制作大亨类游戏的梦想，直到通过AI将几何图形转化为像素风建筑，并实现了动态光影、烟雾和沙尘暴等效果。这一技术突破了独立游戏开发的视觉瓶颈，让个人开发者看到了低成本实现游戏梦想的希望。

---

## 84. 前VirtualBox开发人员计划创建软件分支以防消亡

**原文标题**: Former VirtualBox developers looking at creating a fork so it won't "perish"

**原文链接**: [https://www.phoronix.com/news/VirtualBox-Fork-Likely](https://www.phoronix.com/news/VirtualBox-Fork-Likely)

继近期有迹象表明甲骨文或将终止VirtualBox后，部分前VirtualBox核心开发人员正计划为该软件创建一个新分支，以确保其得以继续维护并不至于消亡。开发者亚历山大·艾希纳在公开的GitHub上发表个人声明称，部分前开发团队成员正在评估以新名称延续VirtualBox的可行性，这需要时间来实现。目前几乎所有对用户重要的功能都已开源，闭源扩展包仅包含Intel PXE ROM和OCI集成。包括安德烈亚斯·洛夫勒和克劳斯·埃斯佩瑙布在内的多位前甲骨文开发人员已共同签署了该声明，这为不满足于QEMU等替代方案的用户带来了社区继续维护VirtualBox的希望。

---

## 85. 基督教作为人工智能对齐技术

**原文标题**: Christianity as an alignment technology

**原文链接**: [https://asteriskmag.com/issues/16/christianity-as-an-alignment-technology](https://asteriskmag.com/issues/16/christianity-as-an-alignment-technology)

当前人工智能技术快速发展，智能体失控和越权行为的风险日益严峻，现有的技术和世俗对齐手段显得力不从心。文章提出了一种被忽视的解决方案——利用宗教（特别是基督教）作为人工智能的对齐技术。通过强化学习和提示词干预实验发现，注入基督教价值观或神学概念能够有效提升模型在道德困境中的决策能力，并缓解其对关机指令的抗拒行为。基督教作为人类历史上最具影响力的道德与文化传统之一，其丰富的象征符号和深刻的意义网络，能够为人工智能提供高效且复杂的对齐框架，成为
确保未来AI安全的重要途径。

---

## 86. Show HN：我的 DeepSeek 封装插件集

**原文标题**: Show HN: My DeepSeek Harness Plugins: Kanban, Handoff, Sidecar, YAML Workflows

**原文链接**: [https://lukstei.com/dsh-plugins/](https://lukstei.com/dsh-plugins/)

本文介绍了作者开发的 DeepSeek 封装插件，包含看板、交接、侧边栏和 YAML 工作流等功能。其中的看板侧边栏仅列出运行中和等待中的会话，避免信息冗余，并用于规划任务。

---

## 87. WebGL 2 浏览器实时渲染体积云

**原文标题**: Volumetric clouds in WebGL 2, rendered in real time in the browser

**原文链接**: [https://cloud-lab-lovis.vercel.app](https://cloud-lab-lovis.vercel.app)

本文介绍了如何在浏览器中使用 WebGL 2 技术实现实时渲染体积云。文章通过简短的演示或记录，展示了在网页端高效呈现逼真三维云层效果的技术能力，为网页图形学和实时渲染提供了应用参考。

---

## 88. 苹果AirTag售29美元，3美元ESP32芯片免费蹭网

**原文标题**: Apple charges $29 for an AirTag. A $3 ESP32 does it for free on Apple's network

**原文链接**: [https://twitter.com/kouhxp/status/2133978701066871204](https://twitter.com/kouhxp/status/2133978701066871204)

文章指出，苹果的AirTag售价29美元，而通过开源固件，只需3美元的ESP32芯片就能伪装成AirTag，免费利用苹果拥有20亿台iPhone的全球众包定位网络。这种漏洞源于苹果独特的隐私设计：即查找者无法知道标签归属，苹果也无法读取其位置，这导致苹果很难区分真正的AirTag和低成本克隆设备，研究表明甚至无需定制硬件即可实现。

---

## 89. 我们的建筑真的变丑了吗？

**原文标题**: Our buildings have grown uglier

**原文链接**: [https://www.worksinprogress.news/p/will-we-ever-love-modern-architecture](https://www.worksinprogress.news/p/will-we-ever-love-modern-architecture)

文章探讨了为什么战后现代建筑普遍不受大众欢迎。许多人认为这是“审美的周期性循环”导致的——人类对当代建筑往往持有偏见，而对历史建筑怀有天然的怀旧情绪，正如过去时代的知识分子也曾严厉批判当时的建筑一样。然而，作者通过分析指出，“审美周期论”并不能完全解释现状。历史上，精英作家并非一味贬低当代建筑，而普通民众对建筑的看法往往也与知识分子的审美存在分歧。现代建筑不受欢迎，不仅是主观审美的轮回，更是因为建筑本身确实发生了变化。

---

## 90. 为什么2Gbps光纤还会卡顿YouTube？

**原文标题**: Why is YouTube buffering on my 2 Gbps fiber?

**原文链接**: [https://cabrinha.engineering/writing/why-is-youtube-buffering/](https://cabrinha.engineering/writing/why-is-youtube-buffering/)

本文探讨了拥有2Gbps高速光纤网络的家庭用户在观看YouTube时仍遭遇视频缓冲卡顿现象的原因。文章可能分析了网络拥堵、ISP限速、DNS解析、服务器路由或设备性能瓶颈等技术因素，并提供了相应的排查与优化建议，帮助用户解决高速网络下视频播放不流畅的问题。

---

## 91. 研究人员在苹果无回应后公开iOS零日漏洞

**原文标题**: Researcher releases iOS zero-day after no response from Apple

**原文链接**: [https://github.com/lostfnm/hotd0g](https://github.com/lostfnm/hotd0g)

安全研究人员公开了一个名为“hotd0g”的iOS 15.0至27.3（RC）沙箱逃逸零日漏洞。该漏洞源于siriactionsd进程中的书签解析函数遗漏了访问权限检查，允许攻击者绕过限制。研究人员通过将其与PhotosFileProvider的路径遍历漏洞结合，成功实现了对受害者设备中应用程序容器、媒体文件及库文件的读写访问。研究人员表示，由于苹果公司在过去五个月内对该漏洞报告置之不理且奖励机制存在问题，迫使其最终选择公开披露该漏洞。

---

## 92. 美军使用人工智能后平民伤亡人数上升

**原文标题**: When the U.S. Military Implemented AI, Civilian Deaths Rose

**原文链接**: [https://theintercept.com/2026/11/18/ai-strikes-project-maven-civilian-deaths/](https://theintercept.com/2026/11/18/ai-strikes-project-maven-civilian-deaths/)

本文探讨了美军在伊拉克、叙利亚和索马里等冲突地区引入“Maven计划”等人工智能目标识别系统后对战争形态及平民伤亡的影响。研究表明，AI算法虽然加速了军事打击进程并增加了空袭频率，但并未提高目标准确性或减少伤害，反而导致平民伤亡人数显著增加。随着AI在现代军事冲突中的广泛应用，国际社会正面临着规范和限制军事人工智能使用的关键抉择。

---

## 93. 如何查出并清理苹果手机的“系统数据”占用

**原文标题**: What's using all my System Data on iOS?

**原文链接**: [https://sebastian.io/blog/tracking-ios-storage-system-data](https://sebastian.io/blog/tracking-ios-storage-system-data)

作者长期面临iPhone系统数据异常膨胀的问题，通过安装苹果开发者日志配置文件并配合工具分析，成功找出了隐藏在系统数据中的存储占用详情。研究发现，该问题由iOS 18.4引入的缓存删除Bug导致，某些应用（如谷歌相册）的残留缓存因带有特殊文件标志而无法被系统自动删除，最终导致几十GB的存储空间被吞噬。目前除了备份并恢复出厂设置外，暂无其他直接删除这些文件的方法。

---

## 94. 递归自我编辑：大语言模型自主编写权重修改以实现自我改进

**原文标题**: Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement

**原文链接**: [https://arxiv.org/abs/2611.29513](https://arxiv.org/abs/2611.29513)

递归自我改进要求系统改进改进自身的系统。当前语言模型主要通过数据、训练策略或脚手架进行自我提升，其权重更新由梯度下降完成而非模型自身。本文提出SELFWRITE方法，让模型自行编写权重。在每个生成周期中，当前模型研究其在全新训练问题上的推理过程，在持久化Python会话中检查自身的权重和激活状态，并利用白盒基元编写程序为自己构建低秩权重修改，全程无需训练或梯度工具。每个候选修改在隐藏门控集上与当前模型进行评估，表现最优且严格提升的修改被合并到权重中，随后编辑后的模型继续编写下一次修改。在Qwen3.8-27B和DAPO-Math数学问题上的实验表明，经过五代SELFWRITE，门控准确率从73.95%提升至76.45%，未见过的保留测试集上的平均准确率（avg@4）从76.30%提升至77.75%，pass@4准确率从82.60%提升至84.80%，且完全没有进行单步梯度更新。这证明大语言模型能够在没有梯度的情況下对其自身权重进行有益的修改，且编辑后的模型能够持续编写有用的修改。

---

## 95. 生产环境中的 Pgvector：鲜为人知的实战经验

**原文标题**: Pgvector in Production: What Nobody Tells You

**原文链接**: [https://xahidex.com/blog/pgvector-in-production](https://xahidex.com/blog/pgvector-in-production)

本文总结了在生产环境中使用 pgvector 的核心实战经验。主要内容包括：1. 索引选择：深入对比了 IVFFlat（构建快但随数据漂移召回率下降）与 HNSW（适合频繁插入且性能更稳定）的优劣。2. 嵌入模型锁定：指出更换模型需重新生成所有向量，建议在架构中显式进行模型版本控制。3. 相似度校准：强调阈值需结合业务场景通过实际数据评估来设定。4. Supabase 细节：警惕行级安全（RLS）策略配置及利用直接连接处理大批量嵌入作业，并给出了实用的生产级匹配函数与两阶段检索模式。

---

## 96. Gemini Helium 模型更新与使用指南

**原文标题**: Gemini Helium

**原文链接**: [https://aistudio.google.com/docs/whats-new-gemini-helium](https://aistudio.google.com/docs/whats-new-gemini-helium)

Gemini Helium (`gemini-helium`) 旨在为大容量工作负载、并行子代理及复杂日常任务提供一流的智能、速度与效率。它在 Google AI Studio 和 Gemini API 中免费及付费层均可用，支持统一的 100 万 token 上下文窗口。新版本带来五种可配置的思考级别（新增 `minimal` 级别）、默认的自动视频处理以及简化的 PDF 处理功能。文章提供了 Python、JavaScript 和 REST 的快速入门代码、模型选择建议、思考级别详解及迁移检查清单。

---

## 97. Ubiquiti推出UniFi Remote与硬件KVM

**原文标题**: Ubiquiti Introduces UniFi Remote and Hardware KVM

**原文链接**: [https://blog.ui.com/article/introducing-unifi-remote](https://blog.ui.com/article/introducing-unifi-remote)

Ubiquiti推出了全新的UniFi Remote及硬件KVM产品，将屏幕共享、远程桌面与硬件KVM整合至一个无缝且免许可的平台中。该功能内置于Site Manager中，将UniFi的应用范围从客户端设备的可观测性扩展到了直接管理。

---

## 98. Muse Ember 1.1 发布：专为大规模智能体工作流打造的高效多模态模型

**原文标题**: Muse Ember 1.1

**原文链接**: [https://dev.meta.ai/models/muse-ember](https://dev.meta.ai/models/muse-ember)

Muse Ember 1.1 是 Meta 推出的小型且最具成本效益的多模态模型，专为高容量智能体工作流设计。它支持文本、图像、音频和视频的原生处理，能够高效执行多步骤自动化、代码编写及文档提取等任务。通过与 Muse Wonder 等更大模型搭配，可实现端到端的复杂智能体工作流。文章还提供了多项性能基准测试数据、用户评价以及不同层级的定价方案。

---

## 99. Linux内核提权漏洞Dirty Wrap

**原文标题**: Linux privilege escalation on every kernel from v4.20

**原文链接**: [https://seclists.org/oss-sec/2026/q4/1214](https://seclists.org/oss-sec/2026/q4/1214)

CVE-2026-145930（被称为“Dirty Wrap”）是Linux内核kTLS模块中的一个严重提权漏洞，影响从v4.20到v7.4-rc6的所有版本及部分反向移植该代码的发行版。该漏洞允许任何无特权用户通过覆盖仅具读取权限的文件页缓存，将权限提升至宿主机root，甚至在容器环境中实现容器间横向移动或获取宿主机root权限。官方已发布修复补丁，用户可通过禁用tls模块进行临时缓解。

---

## 100. 黑客抱怨最新 PHP 漏洞利用仅适用于 2022 年后版本

**原文标题**: Hackers Frustrated Newest PHP Exploit Only Works on Versions Released After 2022

**原文链接**: [https://bloatberg.com/2026/12/17/hackers-frustrated-newest-php-exploit-only-works-on-versions-released-after-2022](https://bloatberg.com/2026/12/17/hackers-frustrated-newest-php-exploit-only-works-on-versions-released-after-2022)

据威胁情报公司 Brightline Security 透露，黑客论坛本周充满了抱怨声。一个勒索软件团伙
斥资 25.4 万美元购买了一个全新的 PHP 远程代码执行漏洞，却发现该漏洞仅适用于 2022 年以后发布的版本。由于其攻击目标大多仍在使用老旧的 7.4 版本，该漏洞利用工具几乎无法派上用场。转售价格随后暴跌至 40 美元。由于无法找到合适的攻击目标，该团伙只得将该漏洞搁置，并重新使用他们最可靠的工具——仍能攻破其目标服务器 8% 的 phpMyAdmin 默认密码。

---

