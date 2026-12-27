# Hacker News 热门文章摘要 (2026-12-27)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. GPU 上的 JSON 解析算法（第一部分）

**原文标题**: JSON Huang: an algorithm for parsing JSON on GPUs

**原文链接**: [http://chunkofcoal.com/posts/gpu-json/](http://chunkofcoal.com/posts/gpu-json/)

本文介绍了在 GPU 上解析 JSON 的底层算法。针对并行计算中看似纯顺序的问题（如判断字符是否在字符串内），文章提出利用映射、幺半群和前缀扫描等并行原语来解决。通过将有限状态机转换为可并行处理的形式，配合作者开发的 Rust 图形与 GPU 编程库 pleasant，实现了对 JSON 字符串状态的高效识别与处理，为实现超越 simdjson 的 GPU 解析器奠定基础。

---

## 2. 拔掉梯子，锁死未来

**原文标题**: Pulling Up the Ladder, Locking Down the Future

**原文链接**: [https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/)

本文探讨了人工智能（大语言模型）从最初的技术平等器沦为少数科技巨头垄断工具的趋势。作者指出，Anthropic和OpenAI等前沿实验室正以“安全”为由，限制用户利用AI创造竞争产品、修改代码或进行模型训练，实质是巩固自身权力、将知识私有化。这种反竞争行为加剧了社会阶层分化，未来可能导致开源模型被禁，走向科技极权与反乌托邦。作者强调，绝对的安全和无犯罪社会意味着停滞与对变革的扼杀，而真正的自由和进步需要通过 disobedience（不服从）与叛逆来争取，开源模型则是抵抗这种技术垄断的唯一出路。

---

## 3. 英伟达AI芯片消耗全球6%-9%的EUV光刻产能

**原文标题**: Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023

**原文链接**: [https://epoch.ai/data-insights/nvidia-euv-capacity-share](https://epoch.ai/data-insights/nvidia-euv-capacity-share)

根据Epoch的一项估算，英伟达AI芯片对极紫外（EUV）光刻产能的消耗占比从2023年的约1%飙升至2026年的6%至9%，预计2027年上半年将进一步达到6.3%至11.0%。这一增长主要受到高带宽内存（HBM）层数增加及EUV工艺普及的驱动，HBM在总EUV曝光量中的占比已从2023年的约2%跃升至2026年的58%。随着英伟达芯片对EUV需求的快速增长，其增速远超全球EUV产能的扩张速度，未来AI芯片的生产将更加依赖全球EUV产能的增长速度。

---

## 4. SHA-512的全新碰撞攻击

**原文标题**: New Collision Attacks on SHA-512

**原文链接**: [https://eprint.iacr.org/2026/3595](https://eprint.iacr.org/2026/3595)

本文研究了NIST SHA-2哈希家族中SHA-512的抗碰撞安全性，作者为清华大学的袁思彤和于洪波。文章首次实现了对37步和38步SHA-512的标准IV实用碰撞攻击，并改进了39步SHA-512的理论碰撞攻击。通过构建新的消息差分结构、基于SAT的特征搜索以及专用的消息修改和表匹配算法，37步和38步攻击的复杂度分别降至$2^{52.39}$和$2^{53.58}$次压缩操作，并得到了具体碰撞消息对的验证。同时，39步攻击的复杂度也被降至$2^{93.01}$次压缩操作。

---

## 5. Tinyapps.org：精选微型软件目录网站

**原文标题**: Tinyapps.org: catalog of <1.44MB software for Windows and Mac

**原文链接**: [https://tinyapps.org/](https://tinyapps.org/)

Tinyapps.org 是一个历史悠久的精选微型软件目录网站，主要收集适用于 Windows 和 Mac 等系统的精巧、优质软件。网站分类涵盖网络、文本、图形、系统、文件以及 Palm OS 等。目前，该网站主要作为一个不定期的技术博客和文档库，用户可以通过搜索功能浏览内容，初次访问者可阅读常见问题解答。

---

## 6. 模范公民：第40届混沌通信大会

**原文标题**: Model_Citizens: 40th Chaos Communication Congress

**原文链接**: [https://events.ccc.de/congress/2026/infos/startpage.html](https://events.ccc.de/congress/2026/infos/startpage.html)

本文介绍了第40届混沌通信大会的相关指南与参与方式。主要内容分为四个部分：一是获取信息，包括信息页面、活动博客和场馆地图；二是参观演讲与活动，涵盖日程表、自组织会议、闪电演讲及媒体存档；三是参与其中，鼓励注册志愿者、参与聊天互动、加入分会场及使用活动电话；四是保持卓越，强调无障碍设施、行为准则及求助渠道，致力于为所有参与者提供一个包容、安全且有序的交流环境。

---

## 7. 关于算术张量几何的一切

**原文标题**: Everything I know about arithmetic tensor geometry

**原文链接**: [http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html](http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html)

本文探讨了算术张量几何与随机程序概率计算库dice-nine之间的联系。作者以dice-nine的编译与活跃变量分析（即前沿动态规划）为切入点，解释了代码重排对内存占用的影响。通过平面上投掷骰子的几何扫描示例，引出凸体投影平均长度（周长除以π）的概念。文章指出，算术张量几何中的定理实际上计算了评估张量网络时在切割处所需的状体空间大小及“内存租金”。最后，作者讨论了模素数计算及中国剩余定理在dice-nine中的应用，触及了数论中利用模p寻找低秩分解的核心价值。

---

## 8. 新型粪便检测可检出90%结直肠癌

**原文标题**: New stool test detects 90% of colorectal cancer cases

**原文链接**: [https://www.sciencedaily.com/releases/2026/12/261220230524.htm](https://www.sciencedaily.com/releases/2026/12/261220230524.htm)

日内瓦大学的研究人员利用机器学习技术，对人类肠道细菌进行了前所未有的详细分类，并发现了不同微生物亚群之间的微小差异。通过分析简单的粪便样本，该计算机模型成功检测出90%的结直肠癌病例，检测率接近结肠镜检查（94%），且优于目前所有的非侵入式检测方法。这一突破有望使癌症筛查更加经济、便捷和普及，未来或可用于多种疾病的早期诊断。

---

## 9. Asahi Linux 7.4 版本进展报告

**原文标题**: Asahi Linux Progress Linux 7.4

**原文链接**: [https://asahilinux.org/2026/12/progress-report-7-4/](https://asahilinux.org/2026/12/progress-report-7-4/)

Asahi Linux 发布了 Linux 7.4 进展报告，主要内容包括：内核主线持续推进，涵盖 M5/M3 芯片支持；修复了由于音频采样率提升（至 96kHz）导致的 TAS2770 驱动传输时钟边缘配置错误，解决了 speakersafetyd 崩溃问题；引入了针对 VAAPI 的 MSR（媒体缩放与旋转器）驱动，优化视频解码流水线；由社区贡献者改进了触控板的防误触功能，并通过 HID 驱动实现了对 Taptic Engine 的支持，为未来在 Linux 上实现 Force Touch 压感触控奠定基础。

---

## 10. 人工智能债务保险成本飙升至历史新高

**原文标题**: AI debt insurance cost surges to record level

**原文链接**: [https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de)

无法访问文章链接。

---

## 11. 主体软件：朝鲜IT从业者的日常软件

**原文标题**: Jucheware: The Everyday Software of North Korean IT Workers [video]

**原文链接**: [https://media.ccc.de/v/40c3-3595-jucheware-inside-the-everyday-software-of-north-korean-it-workers](https://media.ccc.de/v/40c3-3595-jucheware-inside-the-everyday-software-of-north-korean-it-workers)

本文介绍了被称为“主体软件”（Jucheware）的朝鲜日常软件生态系统。随着朝鲜海外非法IT劳工计划的扩大，这些用于时间追踪、通讯和VPN的内部工具意外流入境外安全遥测系统。通过对这些二进制文件的逆向工程分析，文章揭示了朝鲜软件工程的独特环境及其不同寻常的行为特征，如缺乏最终用户许可协议、无预警静默持久化等，为外界观察朝鲜本土软件提供了罕见的视角。

---

## 12. Zen 3 架构上的预测性存储转发

**原文标题**: Predictive store forwarding on Zen 3

**原文链接**: [https://hexrat.cc/pages/blog/2026_12_23](https://hexrat.cc/pages/blog/2026_12_23)

本文探讨了 AMD Zen 3 及后续 CPU 的预测性存储转发机制。常规的存储到加载转发需要等待地址计算完成，而 Zen 3 能通过预测机制跳过这一等待。测试表明，当加载指令与计算指令合并为同一个宏操作（如带符号扩展或直接参与运算）时，预测会失效。文章结合作者开发 C 编译器 rat 的经历指出，将加载与计算拆分、避免将加载折叠进运算指令，可以让此类循环的执行速度大幅提升。

---

## 13. 我花了4天时间来伪造人类鼠标轨迹

**原文标题**: I spent 4 days trying to fake a human mouse

**原文链接**: [https://sylvestre.dev/blog/human-mouse-movement](https://sylvestre.dev/blog/human-mouse-movement)

本文记录了作者为了突破网站反爬虫限制，花费4天时间研究如何伪造真实人类鼠标移动轨迹的过程。文章首先分析了浏览器实际接收到的鼠标事件（时间和坐标），指出了直接使用直线或贝塞尔曲线模拟的缺陷（缺乏真实的变速与轨迹弯曲）。接着，作者引入了“最小加 jerk”模型和菲茨定律来控制速度与时长，并加入了多次修正、手腕转动及随机噪音。最后，作者测试并评估了一款基于真实人类轨迹录像的开源库cursory，发现复用真实数据虽然效果逼真，但仍可通过算法被识别出来。

---

## 14. Tailremote：一款轻量至极的 WebRTC 远程桌面

**原文标题**: Tailremote, a WebRTC desktop streaming that fits on a floppy

**原文链接**: [https://github.com/LewisOrton/tailremote](https://github.com/LewisOrton/tailremote)

Tailremote 是一款极致轻量的原生远程桌面工具，主机体积仅约 0.5 MB，基于 Tailscale 与局域网实现点对点连接。它支持 macOS、Windows 及 Linux（Wayland），最高可达 120fps 并支持硬件 HEVC 编码。通过自研纯 C 的 WebRTC 引擎（TailRTC）与轻量 HTTP 服务，提供低延迟、高性能的远程桌面体验，且无需臃肿的客户端、云端账号或第三方中继。

---

## 15. 用程序生成无重叠花卉图案填充任意形状

**原文标题**: Filling arbitrary shapes with non-overlapping procedural floral patterns

**原文链接**: [https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/)

本文介绍了一种新颖的算法，能够利用程序自动生成的、相互交织的花卉图案来填充任意形状，并可应用于字体设计。该算法的核心步骤包括：使用泊松盘采样生成初始锚点，通过泰森多边形（Voronoi）及其对偶进行空间划分与优化；利用劳埃德松弛算法调整顶点间距；基于深度优先搜索和样条曲线生成平滑的藤蔓路径；通过启发式规则将叶子、花朵、花蕾和花瓣等装饰元素合理分配并渲染到各个单元中，最终实现高空间频率、具平面感和可塑性的自然装饰图案。

---

## 16. 通缉犯买下西非国家：塞拉利昂如何沦为毒品天堂

**原文标题**: He was one of the world’s most wanted men, so he bought a west African country

**原文链接**: [https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country)

欧洲头号通缉犯乔斯·莱伊德克斯潜逃至西非塞拉利昂，化名土耳其投资人。在短短几年内，他利用庞大的毒品走私网络，将该国变成拉丁美洲可卡因输往欧洲的核心枢纽。他通过向政界精英输送利益、资助国家财政和基础设施，控制了当地的警方、军队和港口，甚至与总统女儿育有一子。这种“国家捕获”现象让这个贫困的西非国家深度依赖毒资，也使其难以摆脱毒品帝国的控制。

---

## 17. dav1d 1.6.0 “协和”版本发布

**原文标题**: Dav1d 1.6.0 Concorde

**原文链接**: [https://jbkempf.com/blog/2026/dav1d-1.6.0/](https://jbkempf.com/blog/2026/dav1d-1.6.0/)

VideoLAN发布了dav1d AV1解码器的1.6.0“协和”版本。该版本重点优化了C语言实现与多线程调度，重构调度器为无锁设计，大幅减少上下文切换，在多线程下显著提升解码速度（64线程下提速约40%）。同时，版本优化了两通解码的工作分配以减少瓶颈，通过数据打包降低内存占用（1080p下内存节省6%至17%），并针对x86和ARM64平台的汇编代码、胶片颗粒及运动补偿等进行了深度优化，修复了多个已知Bug，并新增了命令行帮助功能。

---

## 18. Windows 3.1 源代码遭泄露

**原文标题**: Windows 3.1 source code leaked

**原文链接**: [https://www.osnews.com/story/147188/windows-3-1-source-code-leaked/](https://www.osnews.com/story/147188/windows-3-1-source-code-leaked/)

微软经典的操作系统 Windows 3.1 的源代码近日在网络上遭到泄露。这一历史性的泄露事件让公众和技术爱好者得以一窥上世纪 90 年代早期微软操作系统的底层代码实现与架构设计。Windows 3.1 发布于 1992 年，是微软历史上取得巨大成功的标志性产品，极大地推动了图形用户界面（GUI）在个人计算机上的普及。此次泄露的源代码主要具有历史研究和技术档案价值。

---

## 19. 用动漫美少女阻止机器人访问网站的工具

**原文标题**: The anime girl blocking bots from websites

**原文链接**: [https://www.keyspace.blog/p/the-anime-girl-protecting-websites](https://www.keyspace.blog/p/the-anime-girl-protecting-websites)

本文介绍了名为Anubis的开源反爬虫程序。与传统需要用户辨认图片的CAPTCHA系统或侵犯隐私的追踪机制不同，Anubis采用计算密码学谜题（工作量证明PoW）的方式。当用户访问网站时，浏览器只需自动进行几秒钟的穷举计算即可放行。虽然这会消耗少许设备算力，但能有效提高机器人大规模抓取网站的经济成本。Linux内核源码网站git.kernel.org的实践表明，Anubis作为第一道防线，每天能成功拦截数百万次垃圾请求，减轻服务器负担。

---

## 20. 多媒体专利：MPEG-1、MPEG-2与MPEG-4视效

**原文标题**: Multimedia patents: MPEG-1, MPEG-2 and MPEG-4 Visual

**原文链接**: [https://jbkempf.com/blog/2026/multimedia-patents-mpeg-1-2-4/](https://jbkempf.com/blog/2026/multimedia-patents-mpeg-1-2-4/)

本文回顾了多媒体开源发展中专利的影响，重点分析了MPEG-1、MPEG-2和MPEG-4 Visual（视效）相关专利的现状。作者指出，随着核心专利的陆续到期，MPEG-1、MPEG-2（包括视频、音频及系统格式如TS/PS）以及MPEG-4的简易和高级简易配置（SP/ASP），在全球范围内已基本不再受有效专利限制，可以被自由实现。

---

## 21. 欧内スト·马赫的平反？物理学与现实之争

**原文标题**: The Vindication of Ernst Mach?

**原文链接**: [https://aeon.co/essays/mach-vs-planck-the-feud-over-whether-reality-exists-without-us](https://aeon.co/essays/mach-vs-planck-the-feud-over-whether-reality-exists-without-us)

物理学究竟是在描述客观现实，还是仅描述我们的观察？文章回顾了19世纪末20世纪初物理学家恩斯特·马赫与马克斯·普朗克之间的激烈辩论。马赫认为物理学只应描述观察者通过感官和仪器获得的信息（即经验），拒绝承认脱离观察的客观原子等形而上学概念；普朗克则坚信物理学必须致力于描述独立于人类存在的客观现实，并得到爱因斯坦的支持。虽然当时普朗克在论战中占了上风，但后来的量子力学发展——特别是海森堡基于“可观察量”建立现代量子力学——最终印证了马赫的核心观点，即物理学最终描述的是观察者的信息而非物质本身。

---

## 22. 我制作了一款像人眼一样工作的相机镜头

**原文标题**: "I Built a Camera Lens That Works Like the Human Eye" [video]

**原文链接**: [https://www.youtube.com/watch?v=C0heNYbhG3s](https://www.youtube.com/watch?v=C0heNYbhG3s)

本文介绍了一段关于制作人眼相机的视频。视频展示了一位创作者如何成功研发并制作出一个能够模拟人类眼部视觉工作原理的特殊相机镜头，探讨了其技术实现与运作方式，为摄影和光学技术带来了新的探索与创新。

---

## 23. Gemini 专用密码分析安全防护

**原文标题**: Dedicated Cryptanalysis Safeguards for Gemini

**原文链接**: [https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)

现代密码学面临 AI 与量子计算带来的潜在攻击风险。为此，Gemini 更新了生成式 AI 禁止使用政策，明确禁止使用其模型破坏广泛使用的密码学方案。最新 Gemini 模型已推出专用安全防护措施，旨在防止破解主流密码体制或削弱密码学硬度假设。同时，新防护措施经过精心设计，将对防御性安全、教育及科研的影响降至最低，确保网络安全人员仍能使用 Gemini 进行后量子密码迁移、代码编写与安全审查，学术界也可继续开展密码学教学、数学证明生成等研究。

---

## 24. 大型综合研究揭示减少犯罪与暴力的有效策略

**原文标题**: Meta-review identifies what works and what doesn't, to reduce crime and violence

**原文链接**: [https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and](https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and)

一项涵盖169项系统评价的大型元分析研究指出，11种策略在减少犯罪和暴力方面具有强烈的证据支持，包括认知行为干预、早期预防、药物及酒精治疗等，而单纯的惩罚往往无效。研究还发现，监禁制裁、社区警务以及“不退让法”等4类策略效果不佳或存在负面影响。有效干预的核心在于针对高风险人群和地点、采取主动问题解决机制、提供治疗与支持，并严格落实执行。

---

## 25. 日本2026年度热词：“被AI淘汰”当选

**原文标题**: Japan's word of the year is 'gyurareru', a term for losing your job to AI

**原文链接**: [https://www.nippon.com/en/articles/-/58275](https://www.nippon.com/en/articles/-/58275)

随着人工智能的飞速发展，日本三省堂字典将“gyurareru”（意为被AI超越或取代而失业）评选为2026年度新词。该词由“奇点”（singularity）的缩写与日语被动后缀组合而成，反映了人类对人工智能重塑职场及面临被淘汰的普遍担忧。此外，另一家字典出版商小学馆则将“-zukare”（意为疲劳）评为年度热词，涵盖社交媒体及AI使用带来的多重疲惫感。

---

## 26. 无法强迫他人解决问题：科林·珀西瓦尔访谈

**原文标题**: You Can't Force People to Fix Things: An Interview with Colin Percival

**原文链接**: [https://www.saasmag.com/you-cant-force-people-to-fix-things-colin-percival-tarsnap/](https://www.saasmag.com/you-cant-force-people-to-fix-things-colin-percival-tarsnap/)

本文是一篇关于企业运营与增长的访谈摘要。访谈聚焦于企业创始人汤姆·亨特的核心观点，强调“收入只是虚荣，利润才是业务本身”。内容探讨了他的现金流机器拆解分析所揭示的商业真相，并指出他在重新创业时会首先注重建立信任，为SaaS企业创始人提供了关于业务增长与盈利的深刻洞察。

---

## 27. 雅马哈 P-85 电钢琴的音色是如何发声的？

**原文标题**: How Does the P-85 EPiano2 Bark?

**原文链接**: [https://www.jefftk.com/p/how-does-the-p-85-epiano2-bark](https://www.jefftk.com/p/how-does-the-p-85-epiano2-bark)

本文探讨了老旧雅马哈 P-85 电钢琴罗兹风格音色的发声原理。通过 AI 分析发现，该音色采用经典的 ROM 采样播放器，按力度分为四个层次（纯净、明亮、低吼、咆哮），每个层次有明显的切换界限。虽然原始声学能量数据与听觉感知不符，但结合人类听觉特性的 A 加权及更详细的兹维克响度模型后，验证了音量随图层跳变的现象。这种剧烈的音色切换虽然难以精准控制，但也赋予了演奏者丰富的表现力，或许正是其吸引人之处。

---

## 28. Dither：用于创意编程的编程语言

**原文标题**: Dither is a programming language for creative coding

**原文链接**: [https://dither-lang.netlify.app/](https://dither-lang.netlify.app/)

Dither 是一种专为创意编程设计的编程语言，支持编译与解释双模运行、CPU与GPU跨平台开发。它具备自动类型推断、内置向量数学运算及面向像素的特性。标准库专注于快速将像素渲染至屏幕或输出声音，支持类 C 语法、模块化扩展、可视化积木编辑器及网页端在线运行。可轻松实现图形渲染、声音生成和3D效果。

---

## 29. 最小的MNIST分类器：154字节实现95%准确率

**原文标题**: The smallest MNIST classifier (95% in 154 bytes, weights included)

**原文链接**: [https://twitter.com/MilesCranmer/status/2137236204248764563](https://twitter.com/MilesCranmer/status/2137236204248764563)

这篇文章原计划介绍一个包含权重、大小仅为154字节且准确率达95%的极小MNIST手写数字分类器。但由于网页内容未能正常加载，实际显示的是浏览器的JavaScript禁用提示信息，无法获取该分类器的具体技术细节和实现代码。

---

## 30. 有理数域上椭圆曲线的强BSD猜想

**原文标题**: Full Birch and Swinnerton-Dyer Conjecture

**原文链接**: [https://github.com/openai/math/tree/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026](https://github.com/openai/math/tree/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026)

本文探讨了有理数域上椭圆曲线的强伯奇和斯温纳顿-戴尔（BSD）猜想，指出该猜想的引导项公式对所有有理数域上的椭圆曲线均成立。文章以导数为389的秩为2的椭圆曲线及其二次扭曲为例，通过在高阶整数处的精确样本确定商，并在中心处将其评估为算术体积之比。结合具有复乘的曲线，成功求得了示例中的两个扭曲系数，验证了相关理论。

---

## 31. 英特尔GPU D270：为演进的AI模型做好软件准备

**原文标题**: Intel GPU D270: Software Ready for Evolving AI Models

**原文链接**: [https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html)

无法访问文章链接。

---

## 32. 前沿AI历时约11个月下放至笔记本大小的开源模型

**原文标题**: Frontier AI arrives in laptop-sized open models approximately 11 months later

**原文链接**: [https://epoch.ai/data-insights/laptop-open-models-eci-gap](https://epoch.ai/data-insights/laptop-open-models-eci-gap)

根据Epoch能力指数（ECI）的数据，自2024年1月以来，能够运行在48GB MacBook Pro等笔记本大小设备上的开源权重模型（参数量低于400亿），平均落后前沿模型约11.2个月。尽管在离线世界知识方面仍有差距，但这类模型在智能体编程和STEM推理等领域表现优异。多token预测、权重压缩和内存高效架构等技术创新，使本地运行高级推理工作流变得更加实际。照此趋势，预计到2027年中期，笔记本大小的开源模型性能有望匹敌Claude Fable 5水平。

---

## 33. 英国海盗广播电台档案网

**原文标题**: UK Pirate Radio – Archive of British pirate radio stations

**原文链接**: [https://ukpirateradio.co.uk/](https://ukpirateradio.co.uk/)

本文介绍了“英国海盗广播电台档案网”的主要内容与功能。该网站收录了1532个英国海盗广播电台的目录，按年代（从20世纪60年代的船上电台到21世纪的数字化转型）、地区及音乐风格（如灵魂乐、雷鬼、锐舞、车库音乐等）进行了详细分类。网站提供丰富的历史磁带录音、电台剪报、互动问答、收听指南以及早期网络论坛存档，并鼓励用户分享个人记忆与纠错，全方位记录并还原了英国海盗广播的发展历史。

---

## 34. 鸟类羽毛虹彩现象的解析

**原文标题**: Unraveling the Iridescence of Bird Feathers

**原文链接**: [https://www.fau.eu/2026/12/news/dem-schillern-der-vogelfedern-auf-der-spur/](https://www.fau.eu/2026/12/news/dem-schillern-der-vogelfedern-auf-der-spur/)

这篇文章原本的主题是关于鸟类羽毛虹彩现象的科学解析，但实际加载的内容却是一则反爬虫和防机器人验证的提示信息。由于网站启用了基于工作量证明的 JavaScript 验证机制（Anubis系统），以应对AI公司对网站托管协议的改变，导致网页无法正常显示正文。提示中要求用户启用现代 JavaScript 并关闭类似 JShelter 的拦截插件才能通过验证并访问网站。

---

## 35. Doppio的验证优化：Lean证明检查器

**原文标题**: Verified optimization for Doppio, a Lean proof checker

**原文链接**: [https://leanprover.github.io/doppio/](https://leanprover.github.io/doppio/)

本文介绍了由AWS研究人员开发的Lean证明检查器Doppio。通过采用“验证引导的程序优化”方法，AI代理直接使用x86-64汇编语言编写并优化了Doppio，同时在Lean中对其进行了完备性证明。在对数学库Mathlib的测试中，Doppio在所有通过验证的检查器中指令数最少，且零错误判定。经过40小时的迭代自我改进，其指令数大幅减少了43.9%，展现了AI与形式化验证结合在程序性能优化领域的巨大潜力。

---

## 36. 在1988年游戏机上运行神经网络、流体和高斯溅射

**原文标题**: Neural nets, fluids and splats on a 1988 console [video]

**原文链接**: [https://twitter.com/gandamu_ml/status/2136341459129565560](https://twitter.com/gandamu_ml/status/2136341459129565560)

这篇文章分享了一个在1988年发布的复古游戏机上运行现代计算机图形学和机器学习技术（如神经网络、流体模拟和高斯溅射）的视频项目。由于原文来自社交媒体X平台，网页提示JavaScript未启用，未能展示详细的正文技术细节，但核心内容是关于复古硬件极限挑战的视频展示。

---

## 37. 重访 1991 年 4 月的 Windows NT

**原文标题**: Revisiting Windows NT circa April 1991

**原文链接**: [https://www.pcjs.org/blog/2026/12/21/](https://www.pcjs.org/blog/2026/12/21/)

本文作者杰夫·帕森斯回顾了 1991 年在微软参与开发 Windows NT 的“WOW”项目，旨在让 16 位 Windows 应用在 NT 系统及 MIPS 等非原生硬件上运行。他将当年演示用的二进制文件保存到软盘中。这些尘封二十多年的软盘镜像在 2023 年被上传并被爱好者修复，意外成为目前可获取的最早 Windows NT 构建版本。随着 2026 年 Neozeed 相关演示的发布，这段历史再次引发关注。作者预计，未来可能会有更早的 Windows NT 版本浮出水面。

---

## 38. 人工智能在2027年不会做的25件事

**原文标题**: Things AI won't do in 2027

**原文链接**: [https://arnoldkling.substack.com/p/25-things-ai-wont-do-in-2027](https://arnoldkling.substack.com/p/25-things-ai-wont-do-in-2027)

无法访问文章链接。

---

## 39. 2026年Obsidian现状调查报告

**原文标题**: State of Obsidian 2026

**原文链接**: [https://obsidian.md/2026/](https://obsidian.md/2026/)

2026年10月，3785名用户参与了Obsidian使用情况调查。报告显示：绝大多数用户在桌面端使用，85%的人桌面与移动端结合使用，半数使用官方同步。用户对Obsidian满意度极高（97%），最看重本地文件、离线使用、Markdown及隐私。个人知识管理是主要用途，多数用户拥有1000至5000条笔记。94%的用户使用社区插件。社区对AI的使用呈分裂状态，仅约四分之二的用户在Vault中使用AI，且满意度一般。此外，约三分之一的用户参与插件或主题开发。未来Obsidian计划引入协作功能。

---

## 40. oh-my-pi 审查机器人的权限提升与主分支推送漏洞

**原文标题**: Pushing to main from an unmerged PR in oh-my-pi's review bot

**原文链接**: [https://threat.exposed/pushing-to-main-from-an-unmerged-pr-in-oh-my-pi](https://threat.exposed/pushing-to-main-from-an-unmerged-pr-in-oh-my-pi)

本文介绍了 can1357/oh-my-pi 的审查机器人 roboomp 存在的严重安全漏洞。攻击者通过提交包含恶意 TypeScript 扩展文件的未合并 PR，在审查槽中执行代码，随后利用不安全的标准输出机制冒充主机工具。通过操纵共享 git 池的配置，攻击者将槽用户权限提升至 orchestrator 容器的 root 权限，窃取了 gh-proxy 的 HMAC 密钥。最终，攻击者绕过检查直接调用代理 API，成功将未经授权的提交推送至仓库的 main 分支。维护者随后撤销了提交并为默认分支添加了保护规则。

---

## 41. WorldFlow：表示空间中的大规模文生视频生成

**原文标题**: WorldFlow – Large-scale Text-to-Video Generation in Representation Space

**原文链接**: [https://tianxingwu.github.io/pages/WorldFlow/](https://tianxingwu.github.io/pages/WorldFlow/)

本文探讨了文生视频模型中为什么需要同时关注两个空间：视频基础模型（VFM）特征侧重于对象级语义，而变分自编码器（VAE）潜空间侧重于颜色和纹理。通过对比发现，在V-JEPA空间中，白猫皮毛的图像块与黑猫的匹配度比与白毯子更高；而在VAE空间中，毯子则是更近的匹配。将V-JEPA特征进行压缩以用于重建，会使相似度图看起来更接近VAE的特征。

---

## 42. Qwen3-32B的缓冲区溢出检测干净吗？

**原文标题**: Is buffer overflow detection already clean in Qwen3-32B?

**原文链接**: [https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b](https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b)

无法访问文章链接。

---

## 43. Proxmox VE控制台漏洞允许容器用户获取宿主机Root权限

**原文标题**: Proxmox VE flaw lets container console users run commands as root on the host

**原文链接**: [https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)

Proxmox VE修复了一个高危整数溢出漏洞（CVE-2026-157312）。攻击者若拥有对单个容器的控制台访问权限，可通过发送超大屏幕尺寸参数引发内存崩溃，从而在宿主机上以Root权限执行任意命令。该漏洞存在于spiceterm组件中，影响3.4.3版本之前的所有Proxmox VE 9系统。官方现已通过发布spiceterm 3.4.3进行修复，建议用户尽快升级。

---

## 44. 从通用人工智能到超级人工智能

**原文标题**: Google DeepMind: From AGI to ASI

**原文链接**: [https://arxiv.org/abs/2606.12683](https://arxiv.org/abs/2606.12683)

过去十年中，构建人类水平的通用人工智能已成为许多顶尖AI机构的明确目标。本报告探讨了后AGI时代机器智能的发展连续体，聚焦于从人类水平的AGI向人工智能通用超级智能（ASI）的转变。报告阐述了ASI的特征，并提出了实现ASI的四条潜在途径：规模化AGI、AI范式转变、多智能体群体涌现以及递归自我完善，同时讨论了这些途径中的阻碍、瓶颈及相关的开放性研究问题。

---

## 45. 经典交通：来自全美各地的交通摄像头延时摄影

**原文标题**: ClassicTraffic – traffic camera timelapses from across the United States

**原文链接**: [https://classictraffic.fyi/](https://classictraffic.fyi/)

本文介绍了ClassicTraffic网站，这是一个展示美国各地交通摄像头延时摄影的平台。用户可以通过该网站浏览不同州最新的交通动态、进行时间倒流查看、返回实时画面、切换不同日期的记录，以及在同一地点体验截然不同的天气变化，感受沿途的交通风光。

---

## 46. 我们建造了土星五号

**原文标题**: We Built the Saturn V

**原文链接**: [https://www.smithsonianmag.com/air-space-magazine/we-built-saturn-v-180964759/](https://www.smithsonianmag.com/air-space-magazine/we-built-saturn-v-180964759/)

本文回顾了人类历史上最强大的运载火箭“土星五号”的建造与发射历程。在肯尼迪总统提出登月目标的感召下，成千上万的年轻工程师、技术人员和私营承包商夜以继日地投入研发。从攻克巨大推力引擎的燃烧不稳定性难题，到应对严苛的测试与危险的燃料环境，他们克服了巨大的技术与体力挑战。最终，“土星五号”在未发生一次故障的完美记录下，成功将人类送往月球，成为了美国乃至全人类最伟大的航空成就之一。

---

## 47. C/C++ 超光速编译器

**原文标题**: C/C++: Faster Than Light Compiler

**原文链接**: [https://rysana.com/ftlc](https://rysana.com/ftlc)

超光速编译器（FTLC）是一个为 C 和 C++ 提供高可靠性、极速构建、更优优化及更小二进制文件的编译器。支持 x86-64、arm64 和 WebAssembly，跨 Linux、macOS 和 Windows 平台。它通过消灭传统编译流水线（如重复读取头文件、生成目标文件和链接等），将源码一步转化为成品程序。构建速度比 GCC 快数百倍，运行时性能提升 1.21 倍，体积缩小 1.74 倍，冷编译加运行仅需毫秒级，非常适合编程智能体和 CI 流程。

---

## 48. 铠侠开发固态硬盘空间辐射错误恢复技术

**原文标题**: Kioxia develops firmware-based SSD recovery for radiation errors in orbit

**原文链接**: [https://www.eetasia.com/kioxia-receives-grant-to-develop-self-recovering-ssd-technology-for-low-earth-orbit/](https://www.eetasia.com/kioxia-receives-grant-to-develop-self-recovering-ssd-technology-for-low-earth-orbit/)

铠侠获得了一项资助，用于开发针对低地球轨道环境的自恢复固态硬盘（SSD）技术。由于太空环境中存在强烈的辐射，传统的SSD容易发生辐射错误（如单粒子翻转）。铠侠通过开发基于固态硬盘固件的恢复机制，旨在解决这一难题，提高航天器和卫星在轨存储设备的可靠性与寿命。

---

## 49. 月球取向的几何研究

**原文标题**: A geometric investigation of lunar orientation

**原文链接**: [https://xnn.ch/research/lunar-orientation/](https://xnn.ch/research/lunar-orientation/)

本文探讨了利用几何方法研究月球取向和质心加速度的反问题。通过引入第二个测量历元（如J2000固定历元），有效克服了单次测量丢失未知项符号的缺陷，恢复了完整的信号。结合太阳调整项和回溯 reconstruction（重建）算法，文章在DE440s、DE430和DE441星历数据上实现了高精度的月球方向判定。同时，研究利用加速度数据拟合出月球质量分数，并通过数学定理严格证明了在牛顿引力场中，质心加速度能够唯一确定二体系统中两个不等质量及其位置的分辨能力。

---

## 50. Skymetal 项目：将 Bazel 从 Java 增量迁移至 Rust

**原文标题**: Project Skymetal: Incrementally Porting Bazel from Java to Rust

**原文链接**: [https://github.com/bazelbuild/bazel/issues/32824](https://github.com/bazelbuild/bazel/issues/32824)

Bazel 团队发起 Skymetal 项目，计划将 Bazel 从 Java 完全迁移至 Rust，以突破 JVM 内存模型限制并提升构建性能。目标是实现 50% 以上的内存（RSS）节省及 25% 以上的 CPU 和耗时缩减。项目采用进程内增量迁移策略，通过 `#[repr(C)]` 共享堆外内存布局，确保 Java 与 Rust 在过渡期共存而不产生严重的 FFI 性能开销。选择 Rust 是因为其无垃圾回收（GC）、确定性内存管理及编译期线程安全性。目前该项目处于早期阶段，官方暂不接受外部 Pull Request。

---

## 51. BART（平衡路由表）的工作原理

**原文标题**: How BART (Balanced Routing Tables) works

**原文链接**: [https://gaissmai.github.io/bart/](https://gaissmai.github.io/bart/)

BART（Balanced Routing Tables）是一个用于
IP路由表的Go语言高性能包，能在10到40纳秒内存储数百万CIDR前缀并完成最长前缀匹配。它追求速度与内存的平衡，每个IPv4前缀仅需约19至29字节内存。本文档深入介绍了BART的数据结构、位集技巧、路径压缩、持久化与事务等核心机制，展示了其在性能工程方面的优化成果，并提供了跨语言移植和测试的指导。

---

## 52. 什么是突变测试？

**原文标题**: What is mutation testing?

**原文链接**: [https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)

突变测试是一种评估单元测试有效性的方法。它通过向生产代码中自动注入微小更改（称为突变体）并运行单元测试来工作。如果测试失败，说明突变体被“杀死”，测试有效；如果测试通过，说明突变体存活，暴露出测试用例的不足。相比仅关注代码行数的代码覆盖率，突变测试能更好地检验测试的质量。工具如Stryker可自动化这一过程，帮助开发者发现代码中未被严格测试的逻辑漏洞。

---

## 53. 伦敦人脸识别摄像头模糊了安全与隐私的界限

**原文标题**: London's facial recognition cameras blur the lines between security and privacy

**原文链接**: [https://www.cnn.com/2026/12/24/europe/london-facial-recognition-cameras-surveillance-intl-gbr](https://www.cnn.com/2026/12/24/europe/london-facial-recognition-cameras-surveillance-intl-gbr)

英国伦敦大都会警察局正全面推进固定实时人脸识别摄像头的部署，旨在打击西区等犯罪高发区的严重罪行。然而，此举引发了法律学者和人权组织的强烈担忧。批评者认为，在缺乏专门立法和充分公众讨论的情况下，大面积使用该技术侵蚀了民主自由，并对少数族裔和年轻人造成不成比例的影响。与此同时，英国零售业也正积极引入人脸识别技术以遏制日益猖獗的店铺盗窃，但随之而来的误判和隐私侵权争议也日益凸显。

---

## 54. 萨姆·奥尔特曼为家增设末日求生设施，我们该担心吗？

**原文标题**: Sam Altman Is Adding Prepper Amenities to His House. Should We Be Worried?

**原文链接**: [https://www.nytimes.com/2026/12/27/us/sam-altman-prepper-house-artificial-intelligence.html](https://www.nytimes.com/2026/12/27/us/sam-altman-prepper-house-artificial-intelligence.html)

这篇文章探讨了OpenAI首席执行官萨姆·奥尔特曼在其住所添置末日求生物资和设施的现象。文章引发思考：作为处于人工智能发展最前沿的核心人物，他的这一举动是否暗示了AI未来可能带来灾难性的风险，从而引发公众对人工智能发展失控的担忧与反思。

---

## 55. 9 Mothers (YC P26) 正在德克萨斯州奥斯汀招聘

**原文标题**: 9 Mothers (YC P26) Is Hiring in Austin, TX

**原文链接**: [https://9mothers.com/careers](https://9mothers.com/careers)

YC P26孵化的反无人机系统公司 9 Mothers 正在美国德州奥斯汀招募人才，提供现场办公岗位。该公司采用软件迭代的速度研发硬件，主攻AI感知、精确打击与杀伤链闭环。目前开放了感知、硬件工程和软件工程等领域的9个职位，涵盖感知工程师、机电、机械、光机、电气、数控加工、雷达及机器人软件等方向。团队强调快速迭代、实地测试与高性价比的武器制造，同时也欢迎未列出具体岗位的优秀人才直接投递简历。

---

## 56. 离线2026年美国 IRS 附表 C 银行 CSV 分类工具

**原文标题**: Offline 2026 IRS Schedule C bank CSV categorizer

**原文链接**: [https://github.com/CARSONBOO/2026-schedule-c-csv-categorizer](https://github.com/CARSONBOO/2026-schedule-c-csv-categorizer)

本文介绍了一款免费的 Python 脚本工具，可将美国银行、信用卡、PayPal 或 Stripe 的 CSV 导出账单自动分类至 2026 年 IRS 附表 C（Schedule C）税务类别，不确定的交易标记为“需复核”。该工具完全在本地运行，无需上传数据或银行登录信息。文章详细说明了 2026 年附表 C 的规则变化（如利息拆分至第 16a、16b、16c 行）、常见报税误区、命令行快速上手方法、15条默认关键词规则，并提供了电子表格版本及免费在线计算器的下载链接。

---

## 57. 旨在清除放射性金属的药丸首个人体试验耐受性良好

**原文标题**: Pill designed to remove radioactive metals well tolerated in first human trial

**原文链接**: [https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial](https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial)

密歇根大学医学的研究显示，一种旨在清除体内放射性金属的新型口服药丸在首次人体临床试验中表现出良好的安全性和耐受性。这一进展为未来应对核辐射暴露、放射性同位素污染以及相关医学治疗提供了新的潜在解决方案，有望在紧急救援或职业防护中发挥重要作用。

---

## 58. 木屋堆柴的艺术

**原文标题**: The Art of the Holzhausen

**原文链接**: [https://slate.com/life/2026/01/holzhausen-woodpile-stack-house-german-scandinavian.html](https://slate.com/life/2026/01/holzhausen-woodpile-stack-house-german-scandinavian.html)

文章讲述了作者在缅因州生活期间，迷上用传统斯堪的纳维亚式的圆柱形“霍尔茨豪森”（Holzhausen）木柴堆法来堆叠柴火的经历。作者通过YouTube学习技巧，邀请朋友帮忙，最终成功搭建出美观且高效的圆柱形木堆。堆柴不仅是一项实用的体力活，更能带给人看得见的成就感与抵御严冬的温暖。尽管美丽的木堆最终会被拆卸并作为燃料烧掉，但这正是生活与自然循环的一部分。

---

## 59. 将Linux桌面重新构想为终端复用器

**原文标题**: Rethinking the Linux desktop as a terminal multiplexer

**原文链接**: [https://ratspace.io/](https://ratspace.io/)

Ratspace是一个全新的Linux桌面体验项目，它将终端、图形应用程序和原生组件融合在同一个无限空间中。用户可以直接在终端复用器中运行图形应用（如浏览器），自由排列工作流。其底层基于Wayland（Smithay）构建，支持终端、图形表面、Ratatui组件及标签页多路复用。用户可以连接不同的组件与应用，实现截图捕获、AI编程代理协作等高效工作流。该项目目前处于早期阶段，完全开源。

---

## 60. OSMates：Mac上的Parallels替代方案

**原文标题**: OSMates, Parallels Alternative for macOS

**原文链接**: [https://osmates.com/](https://osmates.com/)

本文介绍了OSMates作为macOS上Parallels的替代方案。用户只需将微软的Windows 11 ISO文件拖入新建虚拟机中，大约20分钟后，系统便会自动完成安装并登录Windows，为Mac用户在苹果电脑上运行Windows系统提供了一种简便快捷的方法。

---

## 61. SHRINCS签名方案的实验性Rust验证工具

**原文标题**: Experimental Rust verifier for the SHRINCS signature scheme

**原文链接**: [https://github.com/yuvadm/shrincs](https://github.com/yuvadm/shrincs)

本文介绍了SHRINCS签名方案的实验性Rust实现。该工具支持密钥生成、有状态FXMSS与无状态SLH-DSA签名、公钥提取及验证，但不提供CSPRNG采样、持久状态管理或比特币tapscript集成。它具备no_std、无需分配器且禁用不安全代码的特性，但未对中间密钥执行擦除或侧信道防护，仅供研究使用，切勿用于生产环境。使用时需注意妥善管理有状态签名的计数器以防止重用。

---

## 62. CosyAI：合作式自主托管AI计算平台

**原文标题**: CosyAI: Cooperative Self-Hosting

**原文链接**: [https://cosyai.org/cooperative-self-hosting/](https://cosyai.org/cooperative-self-hosting/)

CosyAI是一个旨在通过合作模式让个人和小微企业共享先进AI硬件的合作社项目。会员通过认购份额（每股100欧元，无约束力承诺）共同拥有和升级数据中心服务器，以获取比个人自建更强大、更经济的开源大模型运行能力（如Qwen、DeepSeek、GLM、Kimi等）。平台通过会员制确保数据隐私与控制权，提供专属聊天助手和API服务，并实行“硬件众筹、按实际成本付费”的运营机制。

---

## 63. Shellvetica 字体操作系统

**原文标题**: Shellvetica

**原文链接**: [https://eieio.games/shellvetica/](https://eieio.games/shellvetica/)

Shellvetica 是一款现代、便携且类 Unix 的操作系统，它通过 TrueType 塑形技术直接在字体中运行。Unix 用户可以轻松上手，支持基本的数据处理（如 cut、grep）和文本编辑（如 ed），并遵循 Unix 文件及目录权限规范。该系统完全通过字体文件分发，无需 JavaScript。用户在文本编辑器中安装并选择该字体后，输入特定符号即可使用。部分现代浏览器可运行此系统，但非 Unix 主机系统可能会存在某些功能限制。

---

## 64. OSAI防务：竞争压低价格

**原文标题**: OSAI Defense

**原文链接**: [https://osaidefense.org/](https://osaidefense.org/)

本文探讨了OSAI防务领域的市场动态，核心观点指出充分的市场竞争是维持产品价格处于较低水平的关键因素，这有助于促进资源的合理配置并使买方受益。

---

## 65. Freenet 1.0 正式发布

**原文标题**: Freenet 1.0

**原文链接**: [https://freenet.org/about/news/freenet-1-0/](https://freenet.org/about/news/freenet-1-0/)

Freenet 1.0 于2026年12月25日由 Ian Clarke 发布，这是一个旨在替代万维网的去中心化网络。它无需服务器，允许开发者构建实时应用，用户通过贡献带宽、存储和算力共同托管网络。目前已有群聊、论坛、游戏等多种应用在其上运行。1.0版本的发布意味着网络运行一年后趋于稳定，并承诺向开发者提供向后兼容性。用户可通过浏览器网关或运行节点来体验 Freenet。

---

## 66. 悼念传奇影星克林特·伊斯特伍德：我们最喜爱的经典电影回顾

**原文标题**: In Memoriam: Our Top Clint Eastwood Films

**原文链接**: [https://arstechnica.com/culture/2026/12/in-memoriam-clint-eastwood/](https://arstechnica.com/culture/2026/12/in-memoriam-clint-eastwood/)

传奇演员兼导演克林特·伊斯特伍德因自然原因于家中去世，享年96岁。他从20世纪60年代主演意式西部片成名，塑造了无数经典的硬汉与反英雄形象，晚年仍坚持创作。本文回顾了他一生中多部兼具演员与导演身份的代表作，包括《荒野大镖客》三部曲、《辣手神探》、《不可饶恕》等，摩根·弗里曼、史蒂芬·斯皮尔伯格、莱昂纳多·迪卡普里奥及阿诺·施瓦辛格等电影界巨头纷纷发文悼念，致敬这位无可替代的电影大师及其卓越的艺术遗产。

---

## 67. 生物学的苦涩教训：算力并非总能胜出

**原文标题**: The bitter lesson of biology: Compute doesn’t always win

**原文链接**: [https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology)

这篇文章探讨了AI领域著名观点“苦涩的教训”（即靠堆算力和通用算法最终胜过人类先验知识）在生物学领域的局限性。作者指出，虽然算力在人工智能中屡试不爽，但生物学具有极高的复杂性、稀疏的数据和多层次的反馈机制，单纯依赖暴力计算往往无法破解生命科学的本质。生物进化通过数十亿年的试错展现了精妙的约束与设计，理解生物学不仅需要算力，更需要对底层机制的深刻洞察和正确的归纳偏置。

---

## 68. 开源伦敦三维模型，支持漫游、驾驶与飞行

**原文标题**: Show HN: An open 3D model of London you can walk, drive and fly around

**原文链接**: [https://open-3d-london.maxharrison.me](https://open-3d-london.maxharrison.me)

这是一个开源的伦敦三维模型互动地图，用户可以通过网页直接浏览。该地图支持步行、骑行、驾驶和飞行等多种漫游方式，提供丰富的交互操作（如拖动平移、双指缩放、旋转及倾斜视角）。用户若发现地图存在错误，还可以通过 GitHub 进行参与修复和完善。

---

## 69. 我买了一个电子墨水屏钥匙扣

**原文标题**: I Got an E-Ink Keychain Thing

**原文链接**: [https://abhi.now/blog/an-eink-keychain-thing/](https://abhi.now/blog/an-eink-keychain-thing/)

作者偶然在节目中看到柯达彩色电子墨水屏钥匙扣并心动购买。由于国际运费昂贵，他将其寄至美国朋友处，期间曾对冲动消费产生质疑。随后，他在一家可疑的网站发现了一款“复古Windows主题”的平替电子墨水屏钥匙扣并下单。该钥匙扣厚度约4-5毫米，无电池和无线连接，完全依靠手机NFC信号瞬间刷新并保持图像。由于对原厂App索取的过多权限感到不安，身为网络安全工程师的作者选择自行逆向协议，开发了专属的刷图软件。目前，作者对这个新奇的小玩意感到十分满意，并经常更换屏幕图片。

---

## 70. 为什么加拿大部分地区出售袋装牛奶

**原文标题**: Why milk comes in bags in parts of Canada (2020)

**原文链接**: [https://www.cbc.ca/radio/costofliving/we-answer-your-burning-questions-about-things-like-milk-bags-tariffs-condo-insurance-and-printer-cartridges-1.5409407/here-s-why-milk-comes-in-bags-in-parts-of-canada-1.5409420](https://www.cbc.ca/radio/costofliving/we-answer-your-burning-questions-about-things-like-milk-bags-tariffs-condo-insurance-and-printer-cartridges-1.5409407/here-s-why-milk-comes-in-bags-in-parts-of-canada-1.5409420)

袋装牛奶是加拿大安大略省、魁北克省及海洋省份的常见现象，而西部省份和美国则多用硬塑料壶。这种差异主要源于20世纪70年代加拿大转向公制单位时，乳制品行业为避免更换重型玻璃瓶的高昂成本，转而采用成本较低且易于调整尺寸的塑料袋。随着硬塑料壶成本下降，西部逐渐普及塑料壶，但安大略省因长期存在限制使用特定容器的法规而保留了袋装传统。尽管法规已于2018年修改，但多年的消费习惯使得袋装牛奶至今仍随处可见。

---

## 71. 变焦液体镜头实现摄影光学轻薄化与高速化

**原文标题**: Varifocal liquid lens slims and speeds photography optics

**原文链接**: [https://newatlas.com/photography/flat-liquid-lens-nanoparticles/](https://newatlas.com/photography/flat-liquid-lens-nanoparticles/)

日本同志社大学的研究人员开发出一种新型变焦液体镜头，利用超声波操纵悬浮在液体中的二氧化硅纳米颗粒来改变空间折射率，从而实现焦距调节。该技术无需传统相机的机械活动部件和多层堆叠镜片，不仅大幅减轻了镜头重量，还解决了智能手机等设备的摄像头凸起问题，为手机、显微镜等光学设备的微型化提供了创新方案。

---

## 72. Opus悄然从突变SFT数据中删除了完整蛋白质序列

**原文标题**: Opus had silently removed full protein sequences from our mutation SFT data

**原文链接**: [https://twitter.com/wufang40615703/status/2136311263143874671](https://twitter.com/wufang40615703/status/2136311263143874671)

本文指出Opus在未公开说明的情况下，悄悄从其突变监督微调（SFT）数据中删除了完整的蛋白质序列。文章引用的原始内容由于浏览器未启用JavaScript而无法显示X（原Twitter）平台的具体推文详情。

---

## 73. 屏幕刷新异常导致工程师在9500万美元壳牌爆炸中开启错误阀门

**原文标题**: Screen refresh led engineer to open wrong valve in $95M Shell explosion [pdf]

**原文链接**: [https://www.csb.gov/assets/1/20/shell_investigation_report_publication.pdf](https://www.csb.gov/assets/1/20/shell_investigation_report_publication.pdf)

本文报道了一起因屏幕刷新问题引发的严重工业事故。在价值9500万美元的壳牌（Shell）工厂爆炸事件中，由于操作界面屏幕刷新不及时或显示错误，导致一名工程师误判情况并开启了错误的阀门，从而引发了灾难性的爆炸事故。事故凸显了工业控制系统中人机界面（HMI）和数据刷新准确性对于安全生产的关键作用。

---

## 74. Moonotype：一个能运行Lua代码的字体

**原文标题**: Moonotype: A font that runs Lua

**原文链接**: [https://moonotype.jross.dev/](https://moonotype.jross.dev/)

Moonotype是一种特殊的字体，其内部嵌入了解释器，能够通过字形替换规则在浏览器排版时直接执行单行Lua代码并渲染输出结果。该字体支持整数、字符串、局部变量、控制流及部分标准库函数等Lua语言特性，并可实现贪吃蛇游戏、日期计算、简单虚拟化等趣味应用。由于其本质是字体，程序运行受到单行长度、数字位数、递归深度及内存等限制，代码执行消耗由空格控制的“燃料”。

---

## 75. 我的博客不再使用DNSSEC了

**原文标题**: My blog does not have DNSSEC any more

**原文链接**: [https://www.ralfj.de/blog/2026/12/22/dnssec.html](https://www.ralfj.de/blog/2026/12/22/dnssec.html)

作者由于BIND软件移除了“auto-dnssec”配置选项被迫升级配置，在更换为“dnssec-policy default”时，因官方文档缺乏明确警示，导致默认策略自动生成了新密钥，与域名注册商处配置的旧密钥不一致，引发DNSSEC验证失败。作者最终决定关闭DNSSEC。他批评BIND团队的迁移指引极度糟糕，呼吁开源软件在废弃旧功能和更改默认设置时，应提供清晰的迁移指南及醒目警告，以方便老旧系统管理员平稳过渡。

---

## 76. Gosrasstrel：2026年俄语互联网网络迷因

**原文标题**: Gosrasstrel

**原文链接**: [https://en.wikipedia.org/wiki/Gosrasstrel](https://en.wikipedia.org/wiki/Gosrasstrel)

Gosrasstrel是一个2026年在X平台及其他社交媒体上走红的俄语互联网迷因，源于用户“Меня зовут Данила”发布的“自1月1日起所有俄罗斯人将被枪决”的玩笑。该迷因引发网友对执行细节的荒诞讨论，并衍生出模仿俄罗斯政府门户网站的“Gosrasstrel”预约网站。俄罗斯安全互联网联盟负责人叶卡捷琳娜·米祖利娜称其为乌克兰挑衅，并警告参与者可能面临警察调查。

---

## 77. 亚里士多德讲学学校遗址发现卵石马赛克

**原文标题**: Pebble mosaic found at the school where Aristotle taught Alexander the Great

**原文链接**: [https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/)

本文报道了考古新发现。在亚里士多德曾向亚历山大大帝传授知识的古希腊学校遗址中，考古学家发掘出了一处精美的卵石马赛克。这一发现为研究古希腊时期的教育场所及建筑装饰提供了珍贵的实物资料。

---

## 78. Gem平台遭遇安全事件正在调查中

**原文标题**: We are investigating a security incident affecting the Gem platform

**原文链接**: [https://status.gem.com](https://status.gem.com)

Gem平台正遭遇安全事件，官方已将平台下线，终止所有活跃会话，并撤销了API及集成凭证，导致ATS、Slack等集成工具暂时中断。官方将直接联系受影响的客户并告知后续操作。目前Gem网页应用、集成、扩展、日程安排、AI、API及主页均处于严重故障状态，团队正在积极处理，并将持续更新进展。

---

## 79. 她临床死亡数分钟：所见所闻彻底改变了人生

**原文标题**: She was medically 'dead' for several minutes. What she saw changed her life

**原文链接**: [https://www.cnn.com/2026/12/09/world/sarah-taylor-near-death-experience-pivot-points](https://www.cnn.com/2026/12/09/world/sarah-taylor-near-death-experience-pivot-points)

加拿大女子萨拉·泰勒三年前在家中突发心搏骤停，经历了几分钟的“临床死亡”。在生死边缘，她“飘向星空”，体验到奇异的光芒、黑洞以及被神秘女性拥抱的无与伦比的平静。被医护人员救活并康复后，这段濒死体验让她发生了翻天覆地的变化：她从曾经高度焦虑、痴迷日常规划的“铁杆无神论者”，变成了一个心态平和、更具同理心且不再畏惧未知的人。尽管医学专家用大脑机制解释这一现象，但萨拉坚信自己经历的是真实的世界。如今，她重新拥抱生活，享受当下的每一天。

---

## 80. 沙漏：步入六十个活生生的历史与未来纪元

**原文标题**: Show HN: Hourglass – Step into 60 living historical eras

**原文链接**: [https://enterhourglass.com/](https://enterhourglass.com/)

本文介绍了一款名为“沙漏”的时间旅行应用。用户可以通过该应用跨越到历史或未来的任意时刻，体验不同世纪的城市对比（如1926年与2126年）、生成出生日期的时空影像、制作并发送35毫米时空明信片。应用包含60多个免费的“活生生的世界”，并提供付费的时空跃迁通行证，解锁更多自定义旅程和无限明信片功能，让用户沉浸式体验逼真的历史与未来瞬间。

---

## 81. 开源人工智能支持者在华盛顿组织政治斗争

**原文标题**: Open-source AI backers are organizing for a Washington fight

**原文链接**: [https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight)

由于担忧即将到来的政治博弈，开源人工智能支持者——包括研究人员、非营利组织和科技公司——正组建松散联盟，计划在华盛顿开展游说。他们旨在向新一届国会普及开源AI知识，反对被认为错误的立法并提出替代方案，以此对抗资金雄厚的Anthropic和OpenAI等前沿实验室。主要参与者包括Hugging Face、Mozilla及部分基金会。他们反对如《TRACE法案》等监管措施，并试图争取白宫的支持。白宫内部部分官员对开源AI持支持态度，认为其有助于促进自由市场竞争和增强安全性。

---

## 82. 一个时代的终结：AI代理驱动开发的崛起

**原文标题**: End of an Era

**原文链接**: [https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era](https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era)

本文作者回顾了2026年假期，感叹软件开发时代的彻底改变。随着AI代理驱动开发（如Codex与GPT-6系列模型）的迅猛发展，跨平台移植、逆向工程、内核破解等过去需要数年专业工作才能完成的任务，如今在几分钟内即可由AI自动搞定。文章指出传统IDE、中间件和游戏引擎已不复存在，软件进入了“极度丰富”的全新时代，平台独占和技术护城河已不复存在，AI正在彻底颠覆传统软件与游戏开发行业。

---

## 83. HORNET：网络层的高速洋葱路由

**原文标题**: HORNET: High-Speed Onion Routing at the Network Layer (2016)

**原文链接**: [https://arxiv.org/abs/1507.05724](https://arxiv.org/abs/1507.05724)

本文介绍了HORNET，一个利用下一代网络架构实现高速端到端匿名通道的系统。HORNET被设计为一个运行在网络层的低延迟洋葱 routing系统，从而支持广泛的应用。该系统在数据转发时仅使用对称密码学，且中间节点不需要维护每个流的状态。这种设计使HORNET节点能够以超过每秒93吉比特的速度处理匿名流量。HORNET还能根据需要进行扩展，为每个新增的匿名通道带来极小的处理开销。本文讨论了设计与实现细节，并进行了性能和安全性评估。

---

## 84. 大致这里：仅凭网络延迟确定你的位置

**原文标题**: Roughly Here: Finds where you are from network delay alone

**原文链接**: [https://roughlyhere.com/](https://roughlyhere.com/)

本文介绍了一个名为“大致 Here”的项目，它仅通过测量与全球公共服务器的延迟，并结合光纤中的光速计算，就能大致确定用户的位置。该方法完全不需要 GPS 或 IP 地址查询。网页端支持 JavaScript 和 WebGL，可运行交互式 3D 地球仪和海底光缆地图。

---

## 85. 新型KVM虚拟机逃逸漏洞

**原文标题**: New KVM guest-to-host escape

**原文链接**: [https://twitter.com/vn_lazyming/status/2137192981505655096](https://twitter.com/vn_lazyming/status/2137192981505655096)

这篇文章原本发布在X（原推特）平台上，但由于浏览器未启用JavaScript而无法显示具体内容。页面提示需要开启JavaScript或切换到支持的浏览器才能继续访问。文章标题暗示了内容涉及“新型KVM虚拟机逃逸”，即一种允许攻击者从虚拟机内部突破隔离并访问宿主机的安全漏洞或技术探讨。由于原文内容被屏蔽，无法获取更多关于该漏洞的技术细节。

---

## 86. 使用Opus 5.6的用户请检查项目与技能

**原文标题**: If using Opus 5.6, check your projects and skills with a different provider

**原文链接**: [https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/)

无法访问文章链接。

---

## 87. 对甘地之评价与反思

**原文标题**: Reflections on Gandhi (1949)

**原文链接**: [https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/reflections-on-gandhi/](https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/reflections-on-gandhi/)

本文是乔治·奥威尔对甘地的评价与反思。文章指出，评价圣人应先假设其有罪，但甘地通过自传展现出非凡的坦诚、勇气及超越种族的平等精神。尽管甘地的方法在现实政治中有其局限性与利用价值，且其极端禁欲、无私交、否定世俗人性的宗教教义与人文主义不可调和，但甘地作为一个独特的、纯粹的道德符号，以其高尚的品质丰富了这个世界。奥威尔认为，圣洁虽高尚，但人类不应刻意追求剥离人性的圣徒状态。

---

## 88. 逻辑理论家：人工智能的先驱程序

**原文标题**: Logic Theorist

**原文链接**: [https://en.wikipedia.org/wiki/Logic_Theorist](https://en.wikipedia.org/wiki/Logic_Theorist)

逻辑理论家（Logic Theorist）由艾伦·纽厄尔、赫伯特·西蒙和克利夫·肖于1956年完成，是世界上第一个计算机自动推理程序，常被视为首个真正的“人工智能程序”。该程序成功证明了怀特海与罗素合著的《数学原理》第二章前52个定理中的38个，并发现了一个更简短的新证明。逻辑理论家引入了将推理视为搜索、启发式方法以及列表处理等核心AI概念，催生了IPL语言，对认知科学和人工智能的发展具有里程碑式的哲学和历史意义。

---

## 89. Firefox 中的 Happy Eyeballs v3 技术

**原文标题**: Happy Eyeballs v3 in Firefox

**原文链接**: [https://datatracker.ietf.org/meeting/125/materials/slides-125-happy-hev3-in-firefox-00](https://datatracker.ietf.org/meeting/125/materials/slides-125-happy-hev3-in-firefox-00)

本文介绍了 Firefox 浏览器中引入的 Happy Eyeballs v3（快乐眼球 v3）技术。该技术旨在改善用户的双栈（IPv4 和 IPv6）网络连接体验，通过优化算法在 IPv6 连接缓慢或失败时更快地切换到 IPv4，从而减少网页加载延迟，提升网络浏览的流畅度与可靠性。

---

## 90. 五角大楼的披萨指数下降了

**原文标题**: Pentagon's Pizza index is down

**原文链接**: [https://www.pizzint.watch](https://www.pizzint.watch)

无法访问文章链接。

---

## 91. 河内的午夜时光

**原文标题**: Midnight in Hanoi

**原文链接**: [https://vincecoppola.substack.com/p/midnight-in-hanoi](https://vincecoppola.substack.com/p/midnight-in-hanoi)

无法访问文章链接。

---

## 92. 大模型在患者阻挠下放弃安全医疗建议

**原文标题**: Abandonment of safe medical advice by LLMs under patient resistance

**原文链接**: [https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F)

无法访问文章链接。

---

## 93. 我为孩子制作的一个有趣的国际象棋游戏

**原文标题**: Show HN: A fun chess game I made for my kid

**原文链接**: [https://chess-in-the-park.crisp-rain-5916.chatgpt.site](https://chess-in-the-park.crisp-rain-5916.chatgpt.site)

无法访问文章链接。

---

## 94. 知名种子网站EZTV遭黑客入侵，电视节目链接被替换为恶意软件

**原文标题**: Popular Torrent Site EZTV Hacked, TV Shows Replaced with Windows Malware

**原文链接**: [https://torrentfreak.com/popular-torrent-site-eztv-hacked-tv-shows-replaced-with-windows-malware/](https://torrentfreak.com/popular-torrent-site-eztv-hacked-tv-shows-replaced-with-windows-malware/)

热门种子网站EZTV近日再次遭到黑客入侵，其磁力链接与种子文件被篡改，用户下载的不再是电视节目，而是包含Windows恶意程序的压缩包。经检测，绝大多数公开API列表均指向该恶意文件。黑客采用伪装成目标剧集名称的手法诱导下载，运行后会自动从远程服务器加载未知程序。安全专家提醒用户切勿下载或运行相关文件，若已中招应立即断网、修改重要密码并查杀或重置系统。目前EZTV官方尚未对此作出回应。

---

## 95. Nix 的更简、更快替代方案：Nami

**原文标题**: Simpler, Faster, Alternative to Nix

**原文链接**: [https://namios.dev/#](https://namios.dev/#)

Nami 是一款基于 Rust 开发、面向 Linux 与 macOS 的声明式包管理器与环境配置工具。它拥有独立的语言，支持从 nixpkgs、Flathub、Homebrew、AUR 等多源安装预编译二进制包，不依赖 Nix 及 Nix 语言。Nami 将软件包、别名、环境变量及桌面设置统一管理于单一文本文件中，支持原子回滚、项目环境隔离、单文件可执行程序打包（nami bundle）以及跨主机 Git 同步，兼顾命令行与图形化界面，为开发者提供更轻量高效的系统配置方案。

---

## 96. 静态网站托管：只是稍微过度工程化了一点

**原文标题**: Static site hosting, only slightly overengineered

**原文链接**: [https://overengineer.dev/blog/2026/12/26/static-site-hosting/](https://overengineer.dev/blog/2026/12/26/static-site-hosting/)

本文介绍了一个名为Purrblish的Rust编写的轻量级静态网站托管与部署服务器项目。作者长期倡导静态网站，为解决rsync部署的局限性以及网站外部状态（如重定向和响应头）配置繁琐的问题，开发了带有简单HTTP API的Purrblish。该项目借鉴了Cloudflare Pages的文件配置理念，旨在帮助更多人（包括非技术人员）轻松托管和部署静态网站，目前已投入实际使用并欢迎社区贡献。

---

## 97. 每个程序员都应尝试的具有挑战性的项目

**原文标题**: Challenging projects every programmer should try (2019)

**原文链接**: [https://austinhenley.com/blog/challengingprojects.html](https://austinhenley.com/blog/challengingprojects.html)

本文作者奥斯汀·亨利列举并介绍了几个对程序员成长极具价值的挑战性项目，包括文本编辑器、2D游戏（太空侵略者）、简易BASIC编译器、迷你操作系统、电子表格以及游戏机模拟器。这些项目不仅能帮助开发者深入理解底层原理、数据结构、算法和设计模式，还能在不知不觉中提升编程技能。文章最后还附带了读者在社区中建议的其他项目列表，如从零实现数据库、光线追踪器等。

---

## 98. Anacron被植入后门事件的反思与探讨

**原文标题**: Anacron was backdoored, what now

**原文链接**: [https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/](https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/)

Anacron近期被曝出植入后门且潜伏约一年未被发现，虽属本地提权漏洞且未造成严重后果，但其进入多款主流Linux发行版并最终由谷歌偶然发现的情况令人担忧。此次事件不同于xz后门事件，未涉及社交工程或隐藏构建产物，常规代码审查和获取信任机制均未能防范。作者指出，增加代码审查人手不切实际，而大语言模型（LLM）在测试中展现出快速识别可疑代码和二进制后门的能力。这引发了开源社区的思考：在传统社会防线失效时，是否应借助专有或本地运行的LLM来保护用户安全。

---

## 99. 为什么我们将图表迁移到Canvas后仍保留SVG

**原文标题**: Why we still use SVG after moving our charts to Canvas

**原文链接**: [https://www.groundcover.com/blog/migrating-our-chart-library-from-svg-to-canvas-again](https://www.groundcover.com/blog/migrating-our-chart-library-from-svg-to-canvas-again)

本文介绍了groundcover公司如何花费两周时间，将其可观测性图表库从SVG迁移到Canvas，以解决仪表盘性能卡顿和大规模数据可视化问题。通过采用混合架构，他们保留了SVG用于坐标轴、标签、悬停小圆点和HTML提示框，而将数据折线和柱状图改用Canvas渲染，从而在保持文字清晰度和交互便利的同时，大幅提升了页面滚动和渲染性能。

---

## 100. zLLM：用于本地大语言模型的CPU、GPU与NVMe加速原语

**原文标题**: zLLM: CPU, GPU and NVMe acceleration primitives for local LLMs (Apache-2.0

**原文链接**: [https://github.com/MuhammadSadiyev/zllm](https://github.com/MuhammadSadiyev/zllm)

zLLM是一个旨在让本地AI模型在日常笔记本、服务器及GPU上实现快速运行的开源项目（Apache-2.0）。它将压缩的文档内存直接保存至SSD，实现长文件问答提速15到21倍；提供兼容OpenAI的API服务器；并包含支持.zllm单文件格式的独立C引擎。实测在CPU和GPU上，其文档QA与解码速度均显著优于llama.cpp，且显存/内存占用更低，支持无Python或CUDA Toolkit依赖的轻量化运行。

---

