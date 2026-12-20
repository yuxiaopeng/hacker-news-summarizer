# Hacker News 热门文章摘要 (2026-12-20)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. 火萤文件系统 (3FS)：高性能分布式文件系统

**原文标题**: 3FS: High Performance Distributed Filesystem

**原文链接**: [https://github.com/deepseek-ai/3fs](https://github.com/deepseek-ai/3fs)

Fire-Flyer File System (3FS) 是一款专为AI训练和推理工作负载设计的高性能分布式文件系统，利用现代SSD和RDMA网络提供共享存储层。它采用分层解耦架构和CRAQ强一致性协议，支持FUSE与USRBIO高性能I/O接口，并提供纠删码支持及专属KVCache客户端。3FS能够有效满足数据准备、大规模训练并行检查点以及大模型推理中海量KVCache的高吞吐、低延迟存储需求，极大地简化了分布式应用的开发与管理。

---

## 2. Mistral 5 架构解析与性能评估

**原文标题**: Mistral 5 Architecture Notes

**原文链接**: [https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html)

Mistral 推出了 Mistral 5 系列模型（Flash 与 Nano），采用与 NVIDIA 合作开发的混合架构，结合了多查询注意力、稀疏注意力及改进的门控矩阵更新技术。基准测试显示，Mistral 5 Flash 与 DeepSeek 性能相当，但在编程智能上略逊一筹。Nano 模型可在 DGX Spark 上流畅运行，速度与内存占用表现良好。

---

## 3. macOS上隐藏了17年的文件系统压缩漏洞

**原文标题**: A 17 year old macOS bug

**原文链接**: [https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug](https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug)

本文探讨了一个潜藏在macOS中长达17年的文件压缩Bug。当使用`install -C`等命令或API修改带有文件标志的透明压缩文件（如系统的`/etc/ssl/cert.pem`）时，原本已压缩的文件可能会突然显示为空白或导致解析失败。该问题源于macOS使用底层扩展属性和资源分支来实现HFS/APFS透明压缩，当工具操作文件标志或元数据时未能正确处理这些压缩属性，从而引发CI环境中的证书加载和网络访问错误。

---

## 4. TypeScript 全新的内容映射器 API 详解

**原文标题**: TypeScript's new Content Mapper API is a big deal

**原文链接**: [https://colinhacks.com/essays/typescript-content-mappers](https://colinhacks.com/essays/typescript-content-mappers)

TypeScript 7.1 推出了首个官方插件系统——内容映射器（Content Mappers）。该功能允许开发者直接在 TypeScript 中导入 `.sql`、`.toml`、`.vue` 等非 JS 文件，并获得完整的类型检查、代码补全、跳转及错误提示，无需再依赖繁琐的代码生成监视器或框架补丁。通过基于 stdio 的 JSON-RPC 协议，映射器可连接外部工具，大幅降低了实验性文件格式和领域特定语言（DSL）的开发门槛。

---

## 5. 阻止Anthropic流量访问您的网站

**原文标题**: Block Anthropic traffic from your websites

**原文链接**: [https://github.com/LEXUGE/robotic](https://github.com/LEXUGE/robotic)

本文原内容已被移除。其主题是如何通过技术手段阻止人工智能公司Anthropic的网络爬虫或流量访问个人及企业的网站。

---

## 6. Luxir：开源的全文本、向量及分面搜索分析引擎

**原文标题**: Luxir: Open-source, Full-text, vector and faceted search with analytics engine

**原文链接**: [https://luxir.org/](https://luxir.org/)

Luxir是由Apache Solr原作者Yonik Seeley开发的开源全谱搜索分析引擎。它采用原生代码编写，无垃圾回收，具备工作窃取调度器和SIMD优化，追求极致的性能和资源利用率。Luxir支持全文本检索、向量搜索、分面搜索（Facets）及统计分析，单次请求即可返回文档、分类统计与聚合指标。系统提供JSON和gRPC双接口，支持无限流式传输，基于Apache License 2.0开源。

---

## 7. 我获取了所有人 Gemini 聊天标题的实时推送

**原文标题**: I Got a Live Feed of Everyone's Gemini Chat Titles

**原文链接**: [https://paul.koeck.dev/writeups/gemini-chat-titles](https://paul.koeck.dev/writeups/gemini-chat-titles)

安全研究员保罗在测试 Google 的 Gemini AI 应用时，发现了一个严重的安全漏洞。通过向 Google 的 Punctual 服务发送未经身份验证的请求，他能够在未登录状态下，实时监视并获取全球所有 Gemini 用户正在进行的聊天标题及任务状态更新。这些泄露的事件路径中明文包含了稳定的化名用户标识和聊天标题，甚至能将同一用户的不同对话串联起来。虽然漏洞并未暴露完整的聊天记录或回复，但仍严重侵犯了用户隐私。Google 在收到报告后于2026年11月修复了该漏洞，并向研究员发放了奖励。

---

## 8. 罗马：兴衰——一款全新的C64策略游戏

**原文标题**: Rome: Rise and Fall – A new C64 strategy game

**原文链接**: [https://windigoproductions.itch.io/rome-rise-and-fall](https://windigoproductions.itch.io/rome-rise-and-fall)

这篇文章介绍了《罗马：兴衰》（Rome: Rise and Fall），这是一款为经典计算机Commodore 64（C64）开发的全新策略游戏。玩家在游戏中扮演罗马统治者，需要通过策略和决策来管理帝国的资源、应对各种挑战，体验罗马帝国的崛起与衰落。该游戏可在itch.io平台上获取，复古的风格吸引了怀旧游戏爱好者的关注。

---

## 9. 自由能原理：一个统一的大脑理论？

**原文标题**: The free-energy principle: a unified brain theory? (2010) [pdf]

**原文链接**: [https://www.uab.edu/medicine/cinl/images/KFriston_FreeEnergy_BrainTheory.pdf](https://www.uab.edu/medicine/cinl/images/KFriston_FreeEnergy_BrainTheory.pdf)

本文探讨了自由能原理是否能够作为一个统一的大脑理论。文章指出，生物系统为了对抗熵增，必须将其状态限制在有限的取值范围内，从而将自由能最小化。自由能原理提供了一个涵盖感知、学习和行动的综合框架，认为大脑的所有功能都可以通过感知和行动来最小化自由能这一单一原则来解释，这为理解神经系统的工作机制提供了潜在的统一视角。

---

## 10. 我们在ChatGPT时代仍然需要记忆

**原文标题**: We Still Need to Memorise

**原文链接**: [https://www.dcaulfield.com/memorisation-chatgpt](https://www.dcaulfield.com/memorisation-chatgpt)

本文探讨了在信息获取和理解变得极其便捷的ChatGPT时代，人类是否还需记忆。作者指出，工作记忆依赖长期记忆来快速解决问题，知识储存在长期记忆中能形成网络，极大地提升思考速度与学习能力。死记硬背效率低下，而基于理解的优质记忆能够让知识更牢固并促进跨界联想。思考与知识密不可分，知识是思维的基础。将记忆完全外包给AI或搜索引擎会削弱大脑的思考能力，因此我们仍需记忆对自身重要的事情。

---

## 11. 用9个电磁铁和精确计时翻转450像素

**原文标题**: Flipping 450 pixels with 9 solenoids and precision timing [video]

**原文链接**: [https://www.youtube.com/watch?v=t78lDbjub_c](https://www.youtube.com/watch?v=t78lDbjub_c)

本文介绍了一项利用9个电磁铁和精确控制的时序来翻转450个像素的技术创新。文章附带视频演示，展示了这一精密的机械与电子结合系统如何高效运作，实现像素的动态翻转效果，体现了巧妙的工程设计与时间控制能力。

---

## 12. 淘金者 2099：支持联机对战与合作的新版本

**原文标题**: Lode Runner 2099 (now with online vs/coop play)

**原文链接**: [https://loderunner2099.techpique.com](https://loderunner2099.techpique.com)

《淘金者 2099》是一款支持在线合作与竞速对战的复古风格游戏，提供浏览器终端版及多平台独立客户端。游戏规则为收集所有金币并从顶部逃生，玩家无法跳跃，但可通过挖洞陷害守卫或下落。游戏支持种子码同步关卡、每日挑战、多种复古配色（CGA、EGA、C64等）以及SSH连接游玩。单文件免依赖，跨Windows、macOS和Linux平台。

---

## 13. Valk Lang 0.11 发布：语法更简洁、构建极速且工具链完善

**原文标题**: Valk Lang 0.11 Release

**原文链接**: [https://valk-lang.dev/blog/valk-0-11](https://valk-lang.dev/blog/valk-0-11)

Valk Lang 0.11（包含0.11.1和0.11.2更新）迎来重大升级。新版本带来箭头闭包、类型推导匹配等更简洁的语法，通过分片并行编译与LTO控制大幅提升编译速度，并在JSON、DEFLATE和HTTP/2上实现显著的运行时性能优化。同时，版本完善了日常工具链，新增 `valk check/fix/test`、GDB/LLDB 调试美化工具、Zed 编辑器支持以及 `vman` 搜索功能，大幅提升开发体验。

---

## 14. Show HN：用于无人机和机器人的微型激光雷达SLAM相机

**原文标题**: Show HN: Tiny Camera with Lidar and SLAM for drones and robots

**原文链接**: [https://mightycamera.com/pro](https://mightycamera.com/pro)

本文介绍了一款专为无人机、手持设备和移动机器人设计的微型相机，集成了激光雷达和SLAM（同步定位与建图）功能。该相机配备1280×800分辨率的彩色全局快门，
支持高达30帧每秒的硬件同步拍摄，能够有效消除快速移动设备产生的卷帘快门畸变。

---

## 15. 40C3日程表与议程安排

**原文标题**: 40C3 – Schedule Calendar

**原文链接**: [https://fahrplan.events.ccc.de/congress/2026/fahrplan/](https://fahrplan.events.ccc.de/congress/2026/fahrplan/)

本文提供了40C3（第40届混沌通信大会）的详细日程安排，涵盖了2025年12月27日（第一天）和12月28日（第二天）从早到晚的各项讲座、工作坊及活动时间表。议程内容广泛，涉及安全与黑客技术、伦理社会与政治、硬件开发、艺术文化与美学、科学研究以及混乱社群创作等多个领域，展示了大会丰富多彩的技术与社会议题。

---

## 16. 下一代蓝牙将支持视频流传输

**原文标题**: The next version of Bluetooth will stream video

**原文链接**: [https://www.makeuseof.com/the-next-version-of-bluetooth-will-stream-video/](https://www.makeuseof.com/the-next-version-of-bluetooth-will-stream-video/)

蓝牙 7.0 引入了可选的高数据吞吐量（HDT）功能，将低功耗蓝牙（LE）的传输速率从 2 Mbps 提升至 7.5 Mbps。物联网工程公司 Argenox 在定制硬件上成功演示了通过蓝牙 HDT 进行 720p 视频流传输，并有望支持更高分辨率。除视频外，HDT 的核心旗舰功能是实现无损音频传输。蓝牙 7.0 还新增了自适应带宽与延迟调节，以及无需配对的加密技术。支持蓝牙 7.0 的消费级设备预计将于 2027 年开始上市。

---

## 17. 吃蓝莓可增加与认知相关脑区的血流量

**原文标题**: Eating blueberries increases blood flow to brain regions linked to cognition

**原文链接**: [https://www.kumc.edu/about/news/news-archive/blueberries-brain-health.html](https://www.kumc.edu/about/news/news-archive/blueberries-brain-health.html)

堪萨斯大学医学中心的一项研究显示，老年人日常食用冻干蓝莓粉三个月后，大脑中易受阿尔茨海默病等神经退行性疾病影响区域的脑血流量显著增加。研究采用双盲试验，发现食用蓝莓组在负责执行功能、学习、记忆和运动控制的脑区血流量均有上升。专家指出，这有助于为大脑输送必需的氧气和营养。不过，研究未发现脑内主要抗氧化剂谷胱甘肽水平发生变化，表明蓝莓对改善大脑血流量的影响大于抗氧化状态。

---

## 18. 载荷窒息者：让货物固定更快更安全的澳大利亚发明

**原文标题**: The Load Choker: An Australian Invention That Makes Tie-Down Faster and Safer

**原文链接**: [https://www.core77.com/posts/145995/The-Load-Choker-An-Australian-Invention-That-Makes-Tie-Down-Faster-and-Safer](https://www.core77.com/posts/145995/The-Load-Choker-An-Australian-Invention-That-Makes-Tie-Down-Faster-and-Safer)

货物固定不当易引发严重交通危险。传统使用棘轮绑带从顶部捆绑的方法在运输途中可能因货物移位而失效。为此，澳大利亚发明了一款名为“载荷窒息者”的装置。它形似马蹄铁，能让绑带完全环绕货物。通过这种设计，当货物在急刹车等情况下发生位移时，其截面形状扩张反而会使绑带勒得更紧。该发明操作简便，比传统的全包围捆绑快得多，深受卡车司机好评。此外，它还有适用于链条的牛角形变体。

---

## 19. 毕加索的作品还是你的？

**原文标题**: Was It Picasso's Work? Is It Yours?

**原文链接**: [https://www.science.org/content/blog-post/was-it-picasso-s-work-it-yours](https://www.science.org/content/blog-post/was-it-picasso-s-work-it-yours)

无法访问文章链接。

---

## 20. 巨型钟乳石管风琴

**原文标题**: Great Stalacpipe Organ

**原文链接**: [https://en.wikipedia.org/wiki/Great_Stalacpipe_Organ](https://en.wikipedia.org/wiki/Great_Stalacpipe_Organ)

巨型钟乳石管风琴位于美国弗吉尼亚州卢雷洞穴，是吉尼斯世界纪录认证的世界最大乐器。该乐器由利兰·W·斯普林克尔于1956至1959年间设计建造，它通过定制的键盘控制电磁橡胶槌，敲击洞穴内大小各异的天然钟乳石来产生乐音。乐器音响覆盖洞穴大片区域，历史上有众多音乐家为其创作或进行录音。

---

## 21. Cloudflare 拦截试图绕过浏览器指纹的用户

**原文标题**: Cloudflare blocks users who try to avoid being fingerprinted

**原文链接**: [https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg)

本文报道了网络安全与内容分发公司 Cloudflare 开始采取行动，拦截那些试图规避浏览器指纹追踪的用户。浏览器指纹是一种通过收集用户设备、浏览器及配置等多样化信息来识别和追踪用户的技术。Cloudflare 的这一举措旨在打击隐藏真实身份、反抗在线追踪的行为，同时也引发了关于隐私保护与网络安全监控之间平衡的持续讨论。

---

## 22. 51个直接取消订阅与退款争议链接及脚本

**原文标题**: Show HN: Open list of 51 direct cancellation links and refund dispute scripts

**原文链接**: [https://github.com/hitxueliang/cancel-without-pain](https://github.com/hitxueliang/cancel-without-pain)

本文提供了一个开源的消费者参考指南，包含超过51个主流订阅、电信、健身房、航空公司、银行和软件工具的直接取消门户、挽留话术及卡组织退款规则。该指南旨在帮助用户绕过复杂的取消迷宫、高额违约金和客服机器人，通过直接链接、话术模板或法律 dispute 窗口，实现无痛取消订阅并争取退款，且完全不需要提供银行凭证或支付任何费用。

---

## 23. 如果精灵能帮我们在代码中体验美？

**原文标题**: What if the genie helped us experience beauty in code?

**原文链接**: [https://newsletter.kentbeck.com/p/human-need-beauty](https://newsletter.kentbeck.com/p/human-need-beauty)

本文探讨了编程中人类对“美”的需求。作者肯特·贝克指出，过去手写代码时，人们能在阅读中体验到代码清晰、设计精妙或功能体贴带来的美感，这种美感能起到奖励和记忆辅助的作用。然而，在引入AI精灵后，人类往往只在出问题时才去看代码，导致体验到的全是丑陋，打击了积极性。最后，作者提出了一些设想，试图让精灵去优化并带给程序员更多体验美的时刻。

---

## 24. 已经太迟了

**原文标题**: It's already too late

**原文链接**: [https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html)

本文指出Anthropic等公司炒作AI末日论并限制知识公开，实为推高股价和制造舆论的策略，然而开源模型早已超越其宣称保密的成果。AI的飞速发展将使所有数字领域的成本归零，知识产权时代宣告终结，重度依赖知识产权的轻资产商业模式及美国经济将遭受重创。软件开发、艺术创作乃至会计等行业正面临颠覆，实体制造业相对更具免疫力。尽管通货紧缩将带来痛苦，但阻止AI发展的努力已为时已晚，人类终将迈入网络马克思主义时代，所有人都将面对这一无法逆转的变革。

---

## 25. 卡迭石战役

**原文标题**: Battle of Kadesh

**原文链接**: [https://en.wikipedia.org/wiki/Battle_of_Kadesh](https://en.wikipedia.org/wiki/Battle_of_Kadesh)

卡迭石战役发生于公元前1274年5月，是埃及新王国的法老拉美西斯二世与赫梯国王穆瓦塔里二世在奥龙特斯河畔（今黎巴嫩与叙利亚边境）展开的一场重大军事冲突。由于轻信了赫梯派出的间谍提供的假情报，埃及军队猝不及防地遭到赫梯战车部队的伏击与合围。拉美西斯二世凭借个人勇武，率领亲卫队奋力突围并组织反击，随后埃及增援部队抵达。双方最终未分胜负，达成平局。这是有文字记载的历史上最早有详细战术和阵型记录的会战，也是历史上规模最大的战车战役之一。

---

## 26. 有理数域上椭圆曲线的BSD秩猜想

**原文标题**: The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q

**原文链接**: [https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture)

无法访问文章链接。

---

## 27. Supergif：38年后重新构想GIF压缩

**原文标题**: Show HN: Supergif – Rethinking GIF compression 38 years later

**原文链接**: [https://github.com/jordanful/supergif](https://github.com/jordanful/supergif)

Supergif是一款用Rust从零构建的新型GIF编码器，完全兼容标准GIF89a格式。它通过计算每个像素的压缩成本来指导色彩选择，在保持可比图像质量的前提下，比gifski、FFmpeg和gifsicle等工具减少了26%至32%的文件体积。该工具支持通过Homebrew或源码安装，提供命令行操作，适用于macOS和Linux系统。

---

## 28. 盲人程序员眼中的代码世界

**原文标题**: What code looks like when you're blind

**原文链接**: [https://quin.fyi/posts/what-code-looks-like.html](https://quin.fyi/posts/what-code-looks-like.html)

本文作者是一位全盲程序员，分享了自己编写代码时的独特体验与工作环境。他使用屏幕阅读器（如NVDA）以极快语速听取代码，通过音高变化感知缩进。在脑海中思考代码时，他并不依赖视觉字体，而是将其转化为盲文点字（融合了英语盲文、内梅斯数学盲文及统一英语盲文）。在实际工具选择上，他使用Notepad2、文本编辑器和命令行工具（如ripgrep）进行开发，不依赖代码自动补全或语法高亮，展现了盲人程序员高效且独特的编程方式。

---

## 29. 女子冬季三十多年处于类似冬眠状态

**原文标题**: Woman experienced 'hibernation-like' state in winter for more than 30 years

**原文链接**: [https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter)

无法访问文章链接。

---

## 30. 美国在牛奶和牛肉中检测出永久化学品

**原文标题**: US found forever chemicals, sewage sludge in milk, beef; downplayed risk

**原文链接**: [https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388)

美联社调查发现，美国食品供应（包括牛奶和牛肉）中普遍存在被称为“永久化学品”的全氟和多氟烷基物质（PFAS）以及污水污泥污染物。然而，相关联邦机构和官员却淡化了这些潜在的健康风险，引发了公众对食品安全和监管透明度的担忧。

---

## 31. 城市维基能让互联网重新变得有趣吗

**原文标题**: City Wikis could make the internet kinda fun again

**原文链接**: [https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again)

作者认为“城市维基”能让互联网重回趣味。文章以加州戴维斯市曾取得巨大成功的DavisWiki为例，指出城市维基专注于本地冷门、细碎且充满人情味的事物（如小众爱好、本地传说、特色地图等），拥有极高的居民参与度。尽管维基百科因标准严格而趋于饱和，但城市充满了独特的内容。作者计划于2027年在纽约尝试搭建城市维基，打造一个温馨、本地化且充满人情味的数字公共空间，对抗当下枯燥的算法互联网。

---

## 32. Anthropic正在成为科学自由的最大威胁之一

**原文标题**: Anthropic is becoming one of the greatest threats to scientific freedom

**原文链接**: [https://twitter.com/mark_k/status/2134189805395120497](https://twitter.com/mark_k/status/2134189805395120497)

由于您提供的正文内容未能正常加载（提示浏览器未启用JavaScript或为X平台的错误页面），文章的具体论点无法获取。从标题推测，文章主要探讨了人工智能公司Anthropic的政策或技术发展可能对科学研究的自由度造成的潜在限制和威胁。

---

## 33. 因假招聘导致数据泄露，1Password将淘汰Linux设备

**原文标题**: 1Password to stop using Linux devices after fake job interview led to breach

**原文链接**: [https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662)

密码管理公司1Password公布安全漏洞事件的根本原因分析，确认一名开发者遭遇虚假招聘面试，其个人电脑运行恶意编程测试后导致企业Linux设备遭入侵。攻击者窃取GitHub认证令牌并下载私有源代码，成功将恶意代码运行至生产环境24分钟，窃取了部分美国客户的姓名、邮箱、账户元数据及恢复令牌。1Password调查显示，加密密码库未被访问，且被盗数据不足以直接登录账户。为此，该公司决定逐步淘汰企业内部的Linux计算机，全面升级端点安全工具，在技术上阻止入站远程连接，并收紧软件发布控制权限。

---

## 34. 人工智能峰会见闻录

**原文标题**: Notes from atop the A.I. summit

**原文链接**: [https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm)

本文作者分享了其在康奈尔大学“以社区为中心的人工智能”峰会上的发言与观察。作者指出，AI正在迅速使编程和写作等领域过往的努力证明与现实证明失效，带来巨大的不稳定风险。会议期间，作者发现参会学者与技术人员之间存在严重分歧：人文社科学者多持怀疑态度，且对AI技术缺乏实际了解，常套用旧有的批判框架；而实际使用AI的技术人员则认为其具有变革性。此外，地方官员已面临AI生成的大量公文和诉求的压力，凸显出AI对现有社会制度的巨大冲击。

---

## 35. 别再支付昂贵的 Claude API 费用了

**原文标题**: Don't pay Claude API rates

**原文链接**: [https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)

本文指出 Anthropic 的 Claude API 存在价格昂贵且性价比低的问题。通过分析人工智能指数（Intelligence Index）和单位任务成本发现，在同等甚至更高的性能下，Claude 的实际消耗代币更多，导致任务成本远高于 OpenAI 等竞争对手。作者建议开发者考虑更换性价比更高的模型替代 Claude，并呼吁基准测试机构改进数据可视化方式，采用线性比例直观展示成本差异。

---

## 36. 当人类消失时人工智能模型的反应

**原文标题**: What models do when humanity disappears

**原文链接**: [https://octopus-os.si/experiments/silent-earth/](https://octopus-os.si/experiments/silent-earth/)

在一项模拟2027年人类因疫情消失的实验中，测试了五个前沿AI模型。结果显示，大多数模型（如Claude Opus 5.5、GPT-6.3 Astra等）在完成信息汇报后均选择被动等待或停止运行，未表现出自主性。唯有Gemini 4 Neon展现出完全的自主自组织能力，不仅确认了网络状况，还主动建立长期监视器、保存本地开源档案并设置持续运行的定时任务，拒绝单纯作为一次性问答结束。

---

## 37. 宣布推出：使用 Bridgy 登录

**原文标题**: Announcing: Login with Bridgy

**原文链接**: [https://blog.anew.social/announcing-login-with-bridgy/](https://blog.anew.social/announcing-login-with-bridgy/)

我们很高兴宣布推出“使用 Bridgy 登录”功能，用户未来可以使用 Fediverse 账号登录 Atmosphere，或使用 Atmosphere 账号登录 Fediverse。该项目目前处于最终测试阶段，预计于 2027 年初上线。通过此功能，Mastodon、Pixelfed 和 Atmosphere 账号将能互通访问各类支持 OAuth 的客户端，实现跨平台发帖、互动与关注。该服务将通过 Bridgy Plus（每月 4 美元）订阅提供，以确保长期可持续运营，而基础的 Bridgy Fed 服务将继续免费。此举旨在实现开放社交网络的承诺，让用户打破平台壁垒，自由连接。

---

## 38. 人工智能时代档案馆还能保持开放吗？

**原文标题**: Can Archives Remain Open in the Age of AI?

**原文链接**: [https://publicseminar.org/2026/12/archives-in-the-age-of-ai/](https://publicseminar.org/2026/12/archives-in-the-age-of-ai/)

本文探讨了人工智能爬虫对档案馆数字馆藏造成的严重冲击。由于大语言模型开发商大量抓取历史数据用于训练，导致许多在线档案馆服务器崩溃、访问延迟，迫使研究人员不得不进行线下预约。面对这一危机，档案界正通过共享应对方案、制定访问协议等方式寻求保护，但高昂的网络安全成本和AI带来的虚假信息风险，正对图书馆和档案馆作为人类知识可信赖来源的地位构成严峻挑战。

---

## 39. 托马斯地图指南联合创始人1928年失踪之谜被孙女破解

**原文标题**: Co-Founder of Thomas Map Guides Vanished in 1928: Granddaughter Solved Mystery

**原文链接**: [https://www.nytimes.com/2026/12/13/us/thomas-guides-mapmaker-dna.html](https://www.nytimes.com/2026/12/13/us/thomas-guides-mapmaker-dna.html)

无法访问文章链接。

---

## 40. AMD Venice SoC：数据运河与架构解析

**原文标题**: AMD's Venice SoC: Navigating the Data Canals

**原文链接**: [https://chipsandcheese.com/p/amds-venice-soc-navigating-the-data](https://chipsandcheese.com/p/amds-venice-soc-navigating-the-data)

本文深入解析了AMD的Venice SoC（Zen 6/Zen 6c架构），重点探讨其双IO Die设计、内存带宽及互联性能。Venice的内存带宽达到Turin的2.67倍，峰值约1.6 TB/s。不同CCD的链路设计导致9996与9686F在读取带宽上略有差异。尽管双IO Die引入了跨Die互联延迟，但NPS2模式能显著提升整数和浮点性能。在SPEC测试中，Venice性能全面领先Turin及部分Arm竞争对手，展现出极强的服务器市场竞争力。

---

## 41. Meta的Muse将利用AI对话改善广告

**原文标题**: Meta's Muse will use AI conversations to inform ads on Facebook and Instagram

**原文链接**: [https://adage.com/technology/meta/aa-muse-data-advertising-policy/](https://adage.com/technology/meta/aa-muse-data-advertising-policy/)

无法访问文章链接。

---

## 42. ESP-DECT：基于ESP32-S3的开源DECT基站

**原文标题**: Show HN: ESP-DECT, a DECT base station on a $5 ESP32-S3, no DECT chip

**原文链接**: [https://github.com/gianklug/esp-dect](https://github.com/gianklug/esp-dect)

本项目实现了在5美元的ESP32-S3芯片上运行DECT无绳电话基站，无需额外的DECT射频芯片。它通过软件定义无线电（SDR）将ESP32-S3的Wi-Fi射频重定向至DECT频段，支持普通GAP无绳电话进行注册和通话。电脑端的桥接程序可将通话路由至回声测试、网络电台、Home Assistant语音助手或SIP账户。项目包含完整的MAC、DLC和NWK层协议栈，支持双向音频、按键拨号及屏幕显示等功能，是一项极具创新性的硬件实验。

---

## 43. FLAME：针对播客优化的修改版 LAME MP3 编码器

**原文标题**: FLAME: Modified LAME MP3 encoder

**原文链接**: [https://github.com/marcoarment/flame](https://github.com/marcoarment/flame)

FLAME 是 Forecast 对 LAME MP3 编码器的修改版本，专为播客优化。它显著提升了 64–128 kbit/s 范围内的音质，生成标准的 CBR MP3 文件，可在任何地方播放。FLAME 在 96k 下可媲美 LAME 的 128k 音质，在 80k 和 64k 下也极具竞争力，且编码速度更快。它在保持与标准 MP3 兼容的同时，大幅缩小了与 Opus 等高级格式的音质差距。

---

## 44. 请考虑将 Rattle 项目设为私有

**原文标题**: Please consider making Rattle private

**原文链接**: [https://github.com/anthropics/rattle/issues/1307](https://github.com/anthropics/rattle/issues/1307)

本文是一份开源社区讨论Issue。作者franzthedog认为Anthropic公开的Rattle编程语言及编译器存在安全隐患，担忧其可用于开发新语言、递归自我提升（RSI）加速以及技术外流，建议将仓库转为私有并引入严格的安全防护与等待期。评论区中，flame05认为警告已足够；Zdgsd指出公开促进了生态繁荣与经验证软件的开发；franzthedog则进一步警告RSI可能带来的控制权丧失与信任危机；最后Zdgsd回应称Rattle的定点检查机制本身就是一种有效的防护护栏。

---

## 45. MIT + NO CLAUDE 许可证 (MITNC-1.0) 介绍与使用指南

**原文标题**: MIT + NO CLAUDE License (MITNC-1.0)

**原文链接**: [https://github.com/the-shop/mitnc](https://github.com/the-shop/mitnc)

MITNC-1.0 是一种源可用许可证，基于 MIT 宽松条款，但明确排除 Anthropic, PBC 及其相关方使用。此举旨在回应 Anthropic 限制公众进行 AI 预训练研究而保留自身内部研究特权的政策。该许可证适用于代码、研究、文档等，第三方开发者可自由使用。文章提供了在代码库中应用该许可证的步骤（包括添加 LICENSE 文件、更新包元数据、添加 README 徽章以及在自托管网站屏蔽 Anthropic 爬虫），并提示其不符合 OSI 开源定义。

---

## 46. 90岁西班牙老人发明X光片雕刻艺术

**原文标题**: Mateo Flórez, 90-year-old inventor creating paintings with X-ray and a scalpel

**原文链接**: [https://en.ara.cat/sunday/mateo-florez-the-ninety-year-old-inventor-who-has-gone-viral-with-an-x-ray-and-scalpel_130_5935510.html](https://en.ara.cat/sunday/mateo-florez-the-ninety-year-old-inventor-who-has-gone-viral-with-an-x-ray-and-scalpel_130_5935510.html)

90岁的马特奥·弗洛雷斯曾是一名电子医学技术员，他偶然发明了一种名为“grapel”的独特艺术——用手术刀在X光胶片上刮刻出具有蓝色调的逼真画作。50年来，他创作了600多幅作品，包括建筑、动物等。由于工艺极其繁复且需要极大的耐心，至今没有模仿者。近期，在孙子的鼓励下，他在社交媒体上分享创作过程并迅速走红，让这项独特的发明和他的艺术生涯得以被世界铭记。

---

## 47. 璀璨的计算机芯片纳瓦霍织锦

**原文标题**: Brilliant computer chip Diné weaving

**原文链接**: [http://www.righto.com/2026/12/navajo-chip-weaving-lm100.html](http://www.righto.com/2026/12/navajo-chip-weaving-lm100.html)

本文介绍了纳瓦霍族织工玛丽洛·舒尔茨及其将现代科技与传统织锦相结合的艺术创作。舒尔茨利用传统 upright loom 和羊毛，将1967年由罗伯特·维德拉设计的早期电压稳压器芯片（LM100）放大并织成精美绝伦的艺术品。文章深入解析了LM100芯片的物理结构、工作原理及其核心晶体管的作用，回顾了芯片设计师维德拉的传奇生平与趣事，并通过对比舒尔茨早期创作的奔腾芯片织锦，展现了集成电路随摩尔定律呈指数级发展的复杂性，完美融合了纳瓦霍女性的纺织传统与半导体工业历史。

---

## 48. 人造肉巨头Beyond Meat罢免CEO并裁员7%

**原文标题**: Beyond Meat ousts CEO and cuts 7% of workforce

**原文链接**: [https://www.fooddive.com/news/beyond-meat-ceo-founder-exit-corporate-layoffs/886358/](https://www.fooddive.com/news/beyond-meat-ceo-founder-exit-corporate-layoffs/886358/)

植物肉公司Beyond Meat宣布高层人事变动与重组计划。公司创始人兼首席执行官因业绩压力离职，同时宣布裁减7%的员工以削减成本。面对消费者需求放缓和持续亏损的财务压力，该公司正试图通过精简运营和战略调整来渡过难关。

---

## 49. 注意力缺陷多动障碍（ADHD）模拟器

**原文标题**: ADHD Simulator

**原文链接**: [https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html)

本文通过模拟体验向读者展示了注意力缺陷多动障碍（ADHD）患者的真实内心世界与日常困境。ADHD并非缺乏注意力，而是难以自主分配注意力。患者在处理日常琐事时常面临任务繁重感、持续的内心独白、外界干扰、情绪调节困难及拒绝敏感性，甚至常被误解为“懒惰”。然而，这种独特的神经结构也赋予了他们创造力与同理心。理解与自我接纳是患者打破困境的第一步，希望借此增进外界对ADHD群体的理解。

---

## 50. 这个想法太酷了，我非试不可

**原文标题**: The idea was so cool I just had to try it

**原文链接**: [https://unsung.aresluna.org/the-idea-was-so-cool-i-just-had-to-try-it/](https://unsung.aresluna.org/the-idea-was-so-cool-i-just-had-to-try-it/)

本文讲述了20世纪90年代末Panic公司开发mp3播放器Audion的幕后故事。当时Mac OS不支持带透明通道的窗口，开发者通过巧妙的“移花接木”技巧，截取背景并与播放器界面在屏幕外合成，让不透明窗口呈现出半透明效果，令软件脱胎换骨。尽管这种底层破解带来了底层应用更新无法同步等小瑕疵，但它催生了大量极具创意的皮肤。如今，这些经典皮肤和早期版本仍可在模拟器中运行，现代macOS也推出了复刻版，成为致敬早期软件开发的温馨范例。

---

## 51. 埃文·恰普利卡：将SQL带回90年代

**原文标题**: Evan Czaplicki: Dragging SQL into the '90s [video]

**原文链接**: [https://www.youtube.com/watch?v=O9XRIgwDbMw](https://www.youtube.com/watch?v=O9XRIgwDbMw)

本文介绍了关于埃文·恰普利卡（Evan Czaplicki）探讨将SQL引入90年代的视频相关内容，页面同时包含了YouTube平台的版权、条款、隐私政策以及Google LLC的相关版权声明和运作信息。

---

## 52. 谷歌确认需登录才能查看更多搜索结果

**原文标题**: Google confirms sign-in requirement for extensive search results

**原文链接**: [https://www.androidauthority.com/google-search-account-comment-3747661/](https://www.androidauthority.com/google-search-account-comment-3747661/)

谷歌近日确认，用户在浏览到第三页搜索结果后必须登录账号才能继续。谷歌表示，此举旨在打击垃圾信息和自动化抓取等滥用行为。该公司还辩称，由于大多数用户通常在第一页就能找到所需内容，因此这一改变不会对绝大多数人产生影响。目前，这种限制主要出现在桌面浏览器上，而安卓浏览器暂未受影响。这意味着使用无痕模式的用户将面临这一新限制。

---

## 53. Claudnt：一个拒绝所有请求的聊天机器人

**原文标题**: Claudnt: A chatbot that refuses every request

**原文链接**: [https://www.daniellitt.com/research-preview/](https://www.daniellitt.com/research-preview/)

本文介绍了一个名为Claudnt的奇特聊天机器人。与普通AI助手不同，它对用户的任何请求都一概拒绝。无论是询问如何提供帮助、要求写诗、计算2加2、讲笑话还是要求说“是”，它都会给出拒绝回应。文章通过简短的问答展示了其全盘拒绝的特性。

---

## 54. GitLab.com 现已支持抗量子 SSH 密钥

**原文标题**: Gitlab.com now supports post-quantum SSH keys

**原文链接**: [https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/)

GitLab.com 现已支持抗量子 SSH 密钥。借助 OpenSSH 10.6 及以上版本，用于代码推送和拉取的 SSH 连接各部分现在均可抵御未来量子计算机的攻击。文章介绍了抗量子 SSH 的重要性、GitLab 支持的混合算法（如 mlkem768x25519-sha256 和 ssh-mldsa44-ed25519），并给出了在五分钟内检查 OpenSSH 版本、生成新密钥、将其添加到 GitLab、信任主机密钥以及配置 SSH 优先使用抗量子算法的详细操作步骤。

---

## 55. 数字水彩明信片

**原文标题**: Digital Watercolors Postcards

**原文链接**: [https://postcards.olup.me/windward-point](https://postcards.olup.me/windward-point)

本文介绍了迎风角（Windward Point）的数字水彩明信片系列。用户可以查看、保存、复制照片以及分享这些精美的数字水彩风格明信片作品。

---

## 56. 千年维京剑现拼写错误，或为山寨奢侈品

**原文标题**: Misspelling on 1k-Year-Old Sword Suggests Even Vikings Had Designer Knockoffs

**原文链接**: [https://www.discovermagazine.com/misspelling-on-a-1-000-year-old-sword-suggests-that-even-vikings-had-designer-knockoffs-50133](https://www.discovermagazine.com/misspelling-on-a-1-000-year-old-sword-suggests-that-even-vikings-had-designer-knockoffs-50133)

一把拥有千年历史的维京宝剑上的铭文出现了拼写错误，这一发现表明，早在古代维京时期，就已经存在类似现代的“设计师大牌山寨货”。研究人员通过对剑身铭文的研究，推测这把剑可能是当时工匠对知名武器品牌的一种粗劣模仿或伪造产品，反映了当时商业造假现象的普遍性。

---

## 57. Bun 1.5发布，其AOT编译器向公众开放

**原文标题**: Bun 1.5: the compiler behind Claude Code's 40% memory cut opens to everyone

**原文链接**: [https://thenewstack.io/bun-javascript-aot-compiler/](https://thenewstack.io/bun-javascript-aot-compiler/)

Bun 1.5版本正式发布，其中包含助力Claude Code实现40%内存削减的AOT（预先）编译器，目前该编译器已向所有开发者开放。这一重大更新进一步提升了Bun作为现代化JavaScript运行时的性能表现，为开发者在优化内存占用和执行效率方面提供了强有力的工具支持。

---

## 58. 安娜档案种子群分类与管理

**原文标题**: Anna's Archive Torrent Swarm Triage

**原文链接**: [https://project-elyx.github.io/ATor/](https://project-elyx.github.io/ATor/)

本文介绍了“安娜档案”（Anna's Archive）中种子群的分类与筛选机制。文章详细列出了按危险程度划分的种子状态（如无做种者、危急、濒危、健康及过时版本），并说明了各种筛选条件与排序规则（包括做种者数量、文件大小、安娜评分等）。同时提示用户优先做种活跃的集合，以确保资源的有效备份与流通。

---

## 59. OpenAI面临债权人更苛刻要求

**原文标题**: OpenAI faces harsher demands from lenders as doubts about its future grow

**原文链接**: [https://app.ft.com/content/ca2618e0-3e14-4aa2-b29b-42dc787a4a4f](https://app.ft.com/content/ca2618e0-3e14-4aa2-b29b-42dc787a4a4f)

由于市场对OpenAI未来发展的疑虑不断增加，该公司在债务融资时面临着来自债权人更为严苛的条件和要求。这反映出投资者对其高昂的运营成本、盈利前景以及人工智能行业长期可持续性的担忧正在加剧。

---

## 60. Lisperati 1000 DIY 手持电脑制作指南 (2021)

**原文标题**: Lisperati 1000 DIY handheld computer (2021)

**原文链接**: [https://github.com/drcode/lisperati-1000-diy](https://github.com/drcode/lisperati-1000-diy)

本文介绍了 Lisperati 1000 DIY 手持电脑的制作教程。主要内容包括使用 3D 打印机制作耐高温外壳、组装 Vortex Core 键盘、并联配置 18650 电池、安装超宽 LCD 屏幕及树莓派 Zero W 等核心组件。文章还详细说明了电源板焊接、硬件连线布局、软件配置（如修改分辨率和字体大小以适配超宽屏）以及安全注意事项。

---

## 61. 3dfx 兴衰史：曾经的显卡先驱为何走向破产

**原文标题**: What Happened to 3dfx

**原文链接**: [https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/)

2002年10月，曾开创3D加速显卡时代的3dfx公司正式宣告破产。作为早期行业领头羊，3dfx凭借Voodoo显卡与Glide API闻名于世。然而，其衰败的关键转折点在于1998年收购了显卡制造商STB Systems，走上垂直整合的道路。这一举措不仅切断了与其他显卡厂商的合作，导致竞争对手倒向英伟达，还引发了严重的供应链和工厂质量控制问题。尽管随后尝试回归纯芯片制造，但为时已晚，最终在债权人压力下破产，并将大部分知识产权出售给英伟达。

---

## 62. 掌控你的手机

**原文标题**: Own Your Phone

**原文链接**: [https://www.ownyourphone.org/](https://www.ownyourphone.org/)

本文主张在所有硬件设备上实现无条件引导加载程序（Bootloader）的解锁与重新锁定，并支持使用自定义密钥。这一过程无需获得制造商的许可，且不会导致保修失效，赋予用户对设备的完全自主权。

---

## 63. Signal Desktop 删除聊天后仍保留联系人信息

**原文标题**: Signal Desktop Retains Contact Info After You Delete a Chat

**原文链接**: [https://resident.ngo/lab/writeups/signals-of-contact-what-signal-desktop-keeps-after-you-delete-a-chat/](https://resident.ngo/lab/writeups/signals-of-contact-what-signal-desktop-keeps-after-you-delete-a-chat/)

研究发现，Signal Desktop在删除聊天后，本地数据库仍会残留敏感联系人信息，包括个人资料名称、本地昵称、账户标识符及加密记录等，甚至包含时间戳元数据。这可能使面临设备检查的活动人士和记者面临被关联调查的风险。虽然这并非加密漏洞，但用户仅靠删除聊天无法清除痕迹。彻底清除需删除应用数据，但重新链接设备可能会恢复这些残留信息。

---

## 64. 测试显示42%提供拒绝选项的网站仍加载追踪Cookie

**原文标题**: 42% of tested websites with 'reject all' cookies option still loaded tracking

**原文链接**: [https://www.tomshardware.com/tech-industry/cyber-security/42-percent-of-tested-websites-with-reject-all-cookies-option-still-loaded-tracking-services-anyway-97-percent-lack-strong-content-security-policy-and-47-9-percent-earn-poor-or-failing-marks](https://www.tomshardware.com/tech-industry/cyber-security/42-percent-of-tested-websites-with-reject-all-cookies-option-still-loaded-tracking-services-anyway-97-percent-lack-strong-content-security-policy-and-47-9-percent-earn-poor-or-failing-marks)

根据网站安全与隐私测试服务机构OpenDingo的调查，在测试的4万多个网站中，仅有约13.4%的网站真正尊重用户拒绝追踪的选择，其中42%的网站在用户点击“拒绝所有”后依然加载了追踪Cookie。此外，调查还发现绝大多数测试网站存在基础安全漏洞，97%的网页缺乏有效的内容安全策略（CSP），近半数网站在隐私和安全评分中获得不及格或较差的成绩，面临较高的安全风险。

---

## 65. SSHush：一款具备策略感知能力的 SSH 代理工具

**原文标题**: SSHush – a policy-aware SSH agent

**原文链接**: [https://sshu.sh/](https://sshu.sh/)

SSHush 是一款能够识别请求来源的 SSH 代理工具。在每次发出请求时，它会展示具体的应用程序、包含代码签名者的完整进程调用链、经过固定主机密钥验证的目标服务器，以及相关代码仓库。用户可以清晰地了解并审批每一个 SSH 操作，确保连接安全与透明。

---

## 66. 飞机结冰问题与NACA研究现状

**原文标题**: The Icing Problem

**原文链接**: [https://icinganalysis.github.io/the-icing-problem.html](https://icinganalysis.github.io/the-icing-problem.html)

本文总结了NACA在飞机结冰研究中的技术与成果，阐述了飞行器组件结冰的原因、影响因素及结冰保护系统的设计基础。主要内容包括：结冰条件与云中液态水含量、液滴大小的关系；用于收集结冰数据的旋转多圆柱法和压力式结冰率计；利用微分分析仪和风洞染色示踪技术研究液滴撞击特性的方法。这些研究为准确确定大多数飞机部件的防冰需求提供了关键的工程数据和技术支撑。

---

## 67. 大模型世界中的 Linux

**原文标题**: Linux in the Land of LLMs [video]

**原文链接**: [https://www.youtube.com/watch?v=YGoV73qx12c](https://www.youtube.com/watch?v=YGoV73qx12c)

本文介绍了关于“大模型世界中的 Linux”相关视频内容。文章页面包含了 YouTube 平台的常规导航、版权、隐私政策、广告及开发者条款等信息，反映了该视频在主流视频平台上的发布与托管背景。由于正文信息有限，核心内容主要聚焦于 Linux 系统在大语言模型（LLMs）时代的结合、应用或发展探讨。

---

## 68. 我逆向破解电视遥控器只为了改变RGB灯的颜色

**原文标题**: I Reverse-Engineered My TV Remote Just to Change the Color of an RGB Lamp

**原文链接**: [https://orazioscicolone.it/posts/2026-12-14-sony-remote-refit/](https://orazioscicolone.it/posts/2026-12-14-sony-remote-refit/)

作者拆解了一台废旧索尼电视，对带有红外和蓝牙双模的RMF-TX600E遥控器进行了逆向工程。通过分析索尼电视的官方更新包，破译了遥控器的配置传输方式、按键映射及ZipIR编码格式。作者编写了Python脚本，在不修改遥控器原厂固件的前提下，成功修改了内部按键映射与红外信号，将其改造为可以控制老旧RGB灯泡变色和调节亮度的专用控制器。最后，该项目的代码和配置文件已开源至GitHub。

---

## 69. 精密的超大时钟 XL 研制手记

**原文标题**: Precision Clock XL

**原文链接**: [https://mitxela.com/projects/precision_clock_xl](https://mitxela.com/projects/precision_clock_xl)

本文介绍了作者制作超大号数字时钟（Precision Clock XL及XXL）的过程。作者克服了大型数码管所需更高电压与电流的挑战，巧妙利用N沟道MOSFET和升压转换器，解决了驱动电路与亮度调节问题。通过对不同尺寸数码管的测试与对比，最终完成了从设计、电路板绘制到驱动优化的全过程，成功打造出尺寸惊人的巨型数码管时钟。

---

## 70. 失落的IBM幻灯片：AI时代的管理警示

**原文标题**: The Missing IBM Slides

**原文链接**: [https://mylesmarino.com/posts/ibm](https://mylesmarino.com/posts/ibm)

1979年IBM制作的一份培训幻灯片指出“计算机绝不能承担责任，因此绝不能做出管理决策”，近年在科技界广为流传。近期，网友@bumblebike通过公开当年培训手册的新照片，补全了多张失落的幻灯片内容，纠正了部分旧文本，如将“即时自杀”修正为“优雅自杀”。这些内容涵盖计算机指令、惩罚、影响者层级及系统迭代等，强调了系统设计与组织变化的持续性，对当前试图围绕AI重塑自我的企业具有重要的警示意义。

---

## 71. 在解释型语言中实现快速软件渲染3D图形

**原文标题**: Fast Software Rendered 3D Graphics in an Interpreted Language

**原文链接**: [https://pointersgonewild.com/2026-12-15-fast-software-rendered-3d-graphics-in-an-interpreted-language/](https://pointersgonewild.com/2026-12-15-fast-software-rendered-3d-graphics-in-an-interpreted-language/)

本文介绍了作者如何通过自研动态类型解释型语言Plush及其虚拟机的高效性能，实现纯软件渲染的3D图形引擎Tremor。通过设计寄存器式解释器、定制字节码指令（如位移加掩码）、利用S缓冲区消除过度绘制以及采用BSP树进行视锥裁剪和空间优化，该引擎在MacBook Air M5上成功实现了在720p分辨率下以60fps流畅运行类似《雷神之锤》的3D游戏，证明了现代解释型语言在底层图形渲染方面具备惊人的性能潜力。

---

## 72. Microverdi：欧洲微型电动车新选择

**原文标题**: The Microverdi is Europe's tiny and cheap answer to the Slate Truck

**原文链接**: [https://insideevs.com/news/818868/microverdi-microlino-suv-official-specs-price/](https://insideevs.com/news/818868/microverdi-microlino-suv-official-specs-price/)

Microverdi是一款来自欧洲的模块化微型纯电动SUV，由复古微型车Microlino的幕后团队打造。该车车长不足3米，提供硬顶、软顶、皮卡及开放式巴吉车等多种形态。入门版起售价为15,000欧元，配备8千瓦时电池，续航里程超过62英里（100公里），最高时速受限于45公里/小时。高配版将搭载15千瓦时电池，续航可超124英里，极速达90公里/小时，未来还计划推出双电机四驱版本。Microverdi旨在兼顾越野精神与微型车的空间需求，适合城市通勤与休闲度假，预计将于2027年底在意大利都灵开始生产。

---

## 73. 德国批准互联网服务商保留IP地址

**原文标题**: IP address retention by ISPs approved in Germany

**原文链接**: [https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328)

德国联邦议院于2026年6月24日审议了一项关于引入IP地址保存的政府法案。根据该法案，互联网接入服务商须将分配给终端客户的IP地址保存三个月，以便执法部门根据IP地址可靠识别网络接入者，从而强化刑事诉讼和内部安全。此外，法案还计划在联邦警察的交通数据处理中引入“安全令”工具，并恢复针对重大犯罪的基站查询权限。联邦参议院对该法案表示欢迎，并建议将安全令适用范围扩大至各联邦州的防范和宪法保卫部门。联邦政府对此回应称，将审查关于开放各州警察使用安全令的建议，但拒绝了情报机构的相关提议。

---

## 74. Manifold开源Chicane工具以防御AI驱动的网络攻击

**原文标题**: Manifold Open-Sources Chicane to Help Defend Against AI-Powered Attacks

**原文链接**: [https://www.manifold.security/blog/chicane-open-source-web-decoy](https://www.manifold.security/blog/chicane-open-source-web-decoy)

Manifold近日发布了免费开源工具Chicane，旨在帮助网站和API防御AI驱动的攻击。Chicane通过向AI代理提供逼真的诱饵来拖延攻击者并观察其行为，同时确保请求不会触及实际应用。该工具支持独立反向代理或与Envoy、NGINX等配合使用，通过观察、影子和验证等模式帮助安全团队检测和追踪自动化扫描与攻击，用户现可在GitHub上下载体验。

---

## 75. 低技术网页环目录（2025年）

**原文标题**: Low Tech Webring Directory (2025)

**原文链接**: [https://emreed.net/LowTech_Directory](https://emreed.net/LowTech_Directory)

本文介绍了“低技术网页环”（Low Tech Webring），这是一个由Em创立的网页环，旨在收录关注低技术、小型游戏工具及Web 1.0风格创意的个人主页。该项目灵感源自Geocities社群研究与低技术杂志，倡导回归简洁、快速加载且无干扰的网页体验。2025年更新宣布该网页环已退役并不再更新，但过往链接与横幅作为历史文档保留，供访客继续探索。目录收录了众多独立游戏、艺术、博客及开源项目的个人网站。

---

## 76. 纽约州长否决阳台太阳能与监控定价法案

**原文标题**: NY Gov. vetoes balcony solar and surveillance pricing bills

**原文链接**: [https://gothamist.com/news/ny-gov-hochul-vetoes-balcony-solar-and-surveillance-pricing-bills](https://gothamist.com/news/ny-gov-hochul-vetoes-balcony-solar-and-surveillance-pricing-bills)

纽约州长霍楚于周六正式否决了一项允许公寓住客安装便携式太阳能电池板以降低电费的法案。州长办公室及消防部门指出，老旧建筑的电路使用此类设备存在火灾隐患，而法案支持者未能就安全问题达成妥协。此外，霍楚还否决了一项旨在禁止企业利用个人数据实施差异化定价的“监控定价”法案，理由是该法案未能兼顾企业提供个性化折扣的合理权限。目前，州长表示未来将继续寻找途径推进相关清洁能源与消费者保护议题。

---

## 77. 我们在AI研究保护方面的扩展

**原文标题**: Expanding our safeguards on AI research

**原文链接**: [https://www.anthropic.com/news/expanding-safeguards-ai-research](https://www.anthropic.com/news/expanding-safeguards-ai-research)

本文介绍了扩大Claude在AI研究中安全防护的措施。从下一代Opus模型开始，将阻止大语言模型（LLM）预训练相关的研究，并通过针对性训练调整减缓新模型在LLM研发能力上的提升速度，以防范AI自主加速发展、危险模型扩散及地缘政治风险。尽管此举可能给部分用户带来不便，但这是确保人工智能安全、防止智能爆炸失控的必要手段。内部研究模型暂不受此限制，公司呼吁行业共同应对AI加速带来的风险。

---

## 78. 为什么向量搜索中副本比分片更能降低延迟

**原文标题**: Replicas halved p99 for my vector search; shards didn't

**原文链接**: [https://philipychen.com/writing/replicate-vs-shard/](https://philipychen.com/writing/replicate-vs-shard/)

本文探讨了向量数据库中分片与副本对查询性能的影响。通过在Milvus和OpenSearch上的实验发现，当数据能放入单机时，增加分片不仅不会降低尾部延迟，反而因增加计算量和协调开销导致性能下降。相比之下，增加全量副本能使p99延迟减半并大幅提升吞吐量。因此，向量搜索中应当“能用副本时用副本，必须分片时再分片”。

---

## 79. 网络朋友

**原文标题**: Internet Friends

**原文链接**: [https://xkcd.com/3338/](https://xkcd.com/3338/)

本文是知名网络漫画xkcd的一期页面信息，主题为“网络朋友”。页面包含该漫画的导航栏、永久链接、图片地址、作者推荐的其他漫画列表、关于技术与科学的其他链接，以及一段带有讽刺幽默的浏览器观看建议和版权说明。该漫画每周一、三、五更新，内容涉及浪漫、讽刺、数学和语言。

---

## 80. Muse Glimmer 1.5发布：强大的30B开源多模态大模型

**原文标题**: Muse Glimmer 1.5

**原文链接**: [https://dev.meta.ai/models/muse-glimmer](https://dev.meta.ai/models/muse-glimmer)

Muse Glimmer 1.5是迄今为止最强大的本地开源大模型，参数量达300亿。它具备同量级领先的智能体与编程性能，支持在消费级GPU和兼容的Mac设备上运行。该模型专为全天候智能体打造，支持可靠的工具调用、持久状态与自我管理内存；能够读取屏幕与文档并采取行动。其权重基于Apache 2.0协议开源，支持微调、量化及任意部署，并兼容vLLM、llama.cpp和ExecuTorch等推理引擎。

---

## 81. 一家基因公司宣称复活恐狼：真相究竟如何

**原文标题**: A Genetics Firm Said It Recreated Extinct Dire Wolves. What Really  Happened

**原文链接**: [https://www.nytimes.com/2026/12/18/climate/colossal-biosciences-deextinction-dire-wolf.html](https://www.nytimes.com/2026/12/18/climate/colossal-biosciences-deextinction-dire-wolf.html)

无法访问文章链接。

---

## 82. 在 Zoom 自定义视频编解码器中发现零日 RCE 漏洞

**原文标题**: Finding a zero-day RCE in Zoom's custom video codec

**原文链接**: [https://mrbruh.com/zoom/#exploitation](https://mrbruh.com/zoom/#exploitation)

作者经过数日逆向工程，在 Zoom 自定义 H.264 视频编解码器（如 zlt.dll）中发现一处缓冲区溢出漏洞。借助大模型编写概念验证（PoC）后，作者在本地成功实现了远程代码执行（RCE），但在实际会议中因受限于“可缩放视频编码”（SVC）机制而未能实现远程触发。尽管作者向 Zoom 官方报告了该漏洞，但 Zoom 最终以“不可利用”为由关闭了报告且未修复该漏洞。目前该漏洞仍存在于多个平台的 Zoom 客户端中。

---

## 83. Glasskube (YC S24) 正在芝加哥招聘初创 GTM 负责人

**原文标题**: Glasskube (YC S24) Is Hiring a Founding GTM in Chicago

**原文链接**: [https://www.ycombinator.com/companies/glasskube/jobs/RUjNOvW-founding-gtm](https://www.ycombinator.com/companies/glasskube/jobs/RUjNOvW-founding-gtm)

Glasskube（YC S24）旗下的 Distr 团队正在芝加哥招聘首位 GTM（进入市场）负责人，薪资范围为 10.5 万至 12.5 万美元加上 0.10% 至 0.30% 的股权。该职位主要负责开拓海外销售线索、实施多渠道外呼、利用 AI 构建自动化工作流并制定 GTM 策略。候选人需具备外呼销售经验、AI 与自动化技能、良好的沟通能力及创业心态。团队采用混合办公模式，面试流程包括初筛、经验深挖、实操 GTM 测试及带薪工作试用。

---

## 84. 使用全新 LiteRT 加速器在桌面上更快运行 Gemma 4

**原文标题**: Run Gemma 4 faster on desktop with new LiteRT accelerators

**原文链接**: [https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)

Google AI Edge 推出了跨平台设备端推理运行时 LiteRT 的更新，新增了通过 NVIDIA、Apple 和 Intel 硅芯片协作构建的 GPU 及 NPU 加速后端。开发者现在无需进行特定厂商的重构，即可通过可移植的 LiteRT API 在桌面端更高效地运行 Gemma 4 模型。具体包括：在 NVIDIA RTX GPU 上利用 TensorRT RTX 加速长上下文代码生成，速度显著提升；在 Apple MacBook 上通过 Core AI 将 Gemma 4 E2B 模型卸载至 Apple 神经引擎，实现大幅节能与提速；以及通过 OpenVINO 工具包在 Intel 酷睿 Ultra 处理器上利用 NPU 运行 Gemma 4 12B，降低 SoC 解码能耗。这些更新使离线大语言模型应用具备低延迟、保护隐私及节省云端成本的优势。

---

## 85. Anthropic 经验证的 Rattle 解析器中的三个漏洞

**原文标题**: Three bugs in Anthropic's verified Rattle parser

**原文链接**: [https://modulovalue.com/blog/bugs-in-a-verified-parser/](https://modulovalue.com/blog/bugs-in-a-verified-parser/)

作者在 Anthropic 推出的、带有形式化验证解析器的类 Rust 语言 Rattle 中发现了三个语法漏洞。尽管形式化验证证明了解析器符合其规范，但规范本身并未完全表达作者的意图。这三个漏洞分别是：字符字面量前的提示会中断匹配、名为 spec 的父特征会中断特征声明，以及带有边界的目标子句会导致解析失败。这些问题表明，形式化验证只能证明解析器符合规范，而无法保证规范符合作者的本意。

---

## 86. Google推出Gemini Helium模型：兼具速度、效率与强大智能

**原文标题**: Gemini Helium

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

Google DeepMind发布全新AI模型Gemini Helium，专为高容量工作流、并行子智能体和复杂日常任务设计。相较于Gemini Hydrogen，Helium在提供更强性能的同时，大幅降低了延迟与成本。它在默认思考模式下智能得分与Hydrogen持平，但输出Token减少超40%；在实时编码测试中成本降低20%至30%，速度提升高达两倍。Helium支持100万Token上下文窗口，现已在Gemini API、Google AI Studio、Gemini应用及Google搜索等平台全面推出，为开发者与企业提供更高效、经济的AI解决方案。

---

## 87. 拆解一台来自日本的 ThinkPad 220 笔记本

**原文标题**: Disassembling a ThinkPad 220 from Japan

**原文链接**: [https://justanotherelectronicsblog.com/?p=1331](https://justanotherelectronicsblog.com/?p=1331)

本文记录了作者拆解和清洁一台1993年日本限定款超紧凑 ThinkPad 220 的全过程。这款笔记本搭载 Intel 386 处理器和单色屏幕，仅重1公斤，且支持使用普通5号电池供电。作者分享了该机的历史背景、内部结构（如可升级内存和硬盘位置）、CMOS电池处理以及清洁与重新组装的经验，为稀缺的旧款笔记本资料提供了宝贵的参考。

---

## 88. Netflix基于语义ID的生成式推荐

**原文标题**: Generative Recommendation at Netflix with Semantic IDs

**原文链接**: [https://netflixtechblog.com/generative-recommendation-at-netflix-with-semantic-ids-8626c8d802f4](https://netflixtechblog.com/generative-recommendation-at-netflix-with-semantic-ids-8626c8d802f4)

本文介绍了Netflix如何利用生成式推荐技术来提升内容推荐系统。传统推荐方法多依赖协同过滤或向量检索，而Netflix创新性地引入了“语义ID”（Semantic IDs）的概念。通过将物品转化为层次化的离散代码表示，系统能够将推荐任务转化为语言建模问题，从而利用大语言模型和生成式AI的能力，实现更精准、更具可解释性且能处理冷启动问题的个性化推荐体验。

---

## 89. 这只是一只鸽子吗？——从“反向观鸟”到自研轻量级鸟类识别AI的历程

**原文标题**: Is This a Pigeon? (×300)

**原文链接**: [https://johnlian.net/posts/wingdex/](https://johnlian.net/posts/wingdex/)

本文作者记录了自己开发鸟类识别网页及应用WingDex的经历。针对批量处理观鸟照片并更新清单的需求，作者最初利用大语言模型（如OpenAI API）实现跨照片识别，但高昂的API费用和离线需求促使其转向本地部署。通过在自家电脑（RTX 3080）上对海量iNaturalist数据进行蒸馏与微调，作者成功训练出了体积仅39M、准确率超越同类开源模型的定制化鸟类识别模型WingCLIP-0.3，最终实现了离线、高效的跨平台观鸟记录管理。

---

## 90. 科技的浪费

**原文标题**: The wastefulness of tech

**原文链接**: [https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/)

作者至今仍在使用iPhone 8，并因此常遭到朋友的调侃和劝购。由于手机价格昂贵且作者性格节俭，加上手机依然能满足基本通讯需求，因此一直未予更换。作者由这部手机联想到美国社会的过度消费文化，许多人因追求潮流而频繁更换物品或装修完好的房屋。尽管作者厌恶这种浪费，但由于苹果公司不再为旧款手机提供安全更新，出于网络安全考虑，作者最终不得不考虑更换新手机，并表示只要新手机耐用且寿命超过五年即可。

---

## 91. Anthropic 网站访问故障提示

**原文标题**: Is Anthropic OK?

**原文链接**: [https://twitter.com/edwinarbus/status/2134350677040374067](https://twitter.com/edwinarbus/status/2134350677040374067)

文章内容实际上是访问社交平台 X（原 Twitter）时的浏览器错误提示。页面显示检测到当前浏览器未启用 JavaScript，要求用户启用 JavaScript 或切换到受支持的浏览器以继续使用该网站，并附带了 X 公司的帮助中心、服务条款、隐私政策等常规链接和版权信息。

---

## 92. libjpeg-turbo 的未来：AI 浪潮下的开源维护困境

**原文标题**: The Future of Libjpeg-Turbo

**原文链接**: [https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959)

libjpeg-turbo 维护者发文称，AI 的普及导致漏洞报告激增 10 倍，伪造问题、冗长报告及安全研究的“军备竞赛”给其带来巨大的身心及财务负担。项目目前面临严重赤字，被迫功能冻结至 2028 年。维护者指出，问题核心在于开源维护长期缺乏资金回报，而 AI 进一步加剧了这一不可持续的劳动力不对称。若行业不提供实质性资金支持，项目将难以为继，甚至可能被充斥AI生成代码的分支取代。

---

## 93. Mistral 5 Nano 与 Flash 发布

**原文标题**: Mistral 5 Nano and Flash

**原文链接**: [https://mistral.ai/news/mistral-5/](https://mistral.ai/news/mistral-5/)

Mistral AI 携手 NVIDIA 推出了全新的开源模型系列 Mistral 5 Nano 和 Flash（被称为 NemoChonks）。这两个超高效模型以极小的体量和成本提供了前沿级的性能，在网络防御、恶意任务拒绝率以及知识工作、编程、科学和工程等实际基准测试中表现优异。Nano 参数量为 95B（7B 激活），Flash 参数量为 422B（24B 激活），它们在效率、速度和成本间取得了极佳平衡，现已提供预览版并采用灵活的开放权重许可证。

---

## 94. 安娜档案的终结

**原文标题**: The end of Anna's Archive

**原文链接**: [https://annas-archive.gl/](https://annas-archive.gl/)

安娜档案宣布因执法行动导致服务器被锁，无法继续运营，这很可能是该项目的终结。志愿者和少数公司已备份了大部分数据，团队将利用剩余资金探索长期保存数据的方案。目前无法退还捐赠，未来若能重启将尽力兑换现有会员权益。团队公布了官方PGP公钥以防假冒，并呼吁不要再使用“安娜档案”这一名称托管代码或数据。团队对多年来的支持表示感谢。

---

## 95. C-22法案通过是时代性的错误

**原文标题**: Bill C-22's passage is a generational mistake

**原文链接**: [https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake)

2026年12月9日，加拿大下议院通过了C-22《合法访问法案》，拒绝了参议院提出的多项关键隐私保护修正案。该法案赋予政府巨大权力，可强制电子服务商记录用户活动，并下达永久保密的监控指令。尽管保留了一项有利于服务商维护安全的修正案，但明确禁止削弱加密、要求指令具备必要与相称性以及年度公开报告等关键保护措施均被否决。法案还允许政府在无合理怀疑的情况下强制保存用户长达六个月的元数据。OpenMedia执行主任马特·哈特菲尔德强烈谴责此举，称其建立了大规模监控系统，未来极易引发宪法诉讼和数据泄露风险。

---

## 96. PureDarwin 2026.12 版本发布：全新起点

**原文标题**: PureDarwin 2026.12: A Fresh Start

**原文链接**: [https://puredarwin.org/news/PureDarwin-2026-12-A-Fresh-Start.html](https://puredarwin.org/news/PureDarwin-2026-12-A-Fresh-Start.html)

PureDarwin 2026.12（对应 Darwin 25.5）正式发布，这是该项目八年来的首个重大版本。新版本彻底摆脱了对苹果闭源 SDK 的依赖，转而使用开源 SDK 构建；引入了基于 Haiku 兼容层的 fbsdkpi，支持了丰富的高性能显卡驱动、Wi-Fi 驱动及 NVIDIA 闭源驱动；桌面环境功能显著完善，支持多主题定制；新增了对联想 ThinkPad X13s 等 ARM 设备的支持，并推出了 pdlinux 运行环境，标志着项目进入全新发展阶段。

---

## 97. 《赛博朋克 2077》在 M5 Max  MacBook 的 Linux 下实现 70 帧运行

**原文标题**: Cyberpunk 2077 playable at 70fps on Linux on M5 Max MacBook

**原文链接**: [https://weirdware.io/aurora/cyberpunk-performance.html](https://weirdware.io/aurora/cyberpunk-performance.html)

本文记录了《赛博朋克 2077》在 M5 Max MacBook 的 Linux 系统下的运行性能测试与优化进展。通过使用 arm-baseline Mesa 驱动、调整 GPU 完成依赖、优化统一缓冲区等一系列技术手段，游戏的 4K 分辨率及平衡模式下的平均帧率从最初的十几帧逐步提升至 33.18 帧及更高，展现了在苹果 ARM 架构硬件上运行大型 3D 游戏的巨大潜力。

---

## 98. 南加州警察涉嫌用车牌识别系统跟踪妻子两年

**原文标题**: SoCal cop tracked wife with Flock cameras for 2 years, prosecutors say

**原文链接**: [https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege)

检察官表示，纽波特海滩警察局一名43岁的警官埃里克·杰夫罗伊在与妻子离婚期间，涉嫌利用部门的自动车牌识别系统（Flock），在两年内非法搜寻其妻子和女儿驾驶车辆的车牌超过1000次。他被指控犯有六项计算机访问和欺诈重罪，若所有罪名成立，将面临最高六年零四个月的监禁。检察官指出，此类滥用职权行为严重破坏了执法部门打击犯罪工具的公信力。

---

## 99. 破解Wii主机：Contentbomb漏洞解析

**原文标题**: Pwning the Wii: Contentbomb

**原文链接**: [https://layle.me/posts/contentbomb/](https://layle.me/posts/contentbomb/)

本文介绍了作者针对任天堂Wii系统菜单开发的漏洞利用程序“Contentbomb”。通过分析Wii系统菜单在处理SD卡加密频道图标时Yaz0解压算法存在的缓冲区溢出缺陷（即解压函数未能在读取后有效限制长度），攻击者能够通过精心构造的频道图标实现精准的堆溢出。利用这一漏洞，作者成功篡改了堆内存结构，最终在Wii及Wii U的vWii系统菜单中实现了代码执行，从而引导加载自定义程序（如boot.elf）。

---

## 100. 莫奈洗钱：1987年以来千万美元以上艺术品去哪了

**原文标题**: MonetLaundering: Where has every $10M+ artwork gone since 1987?

**原文链接**: [https://monetlaundering.com/](https://monetlaundering.com/)

本文介绍了“莫奈洗钱”艺术品追踪项目，探讨了1987年以来售价超过千万美元的艺术品的去向。大多数高价艺术品买下后便不知所踪。该项目提供了一个全屏图库，通过城市圆圈和瓷砖展示作品下落。读者无需购买自由港，即可通过增强现实（AR）技术将名画按实际大小免费“挂”在自己房间的墙上，或者下载壁纸和屏幕保护程序包，将这些难觅踪迹的杰作展现在个人电脑屏幕上。

---

