# Hacker News 热门文章摘要 (2027-01-01)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. TRELLIS.3：使用智能体组合3D工作流

**原文标题**: TRELLIS.3

**原文链接**: [https://microsoft.github.io/TRELLIS.3/](https://microsoft.github.io/TRELLIS.3/)

TRELLIS.3 引入了一种通过智能体组合 3D 工作流的新方法，能够实现全形状生成、局部编辑、细节精修和独立部件创建。该模型采用无 VAE 的显式几何建模方式，直接在三维网格上处理位移场，并通过 3.88 亿参数的稀疏 Transformer 架构处理语义、空间和几何条件。它支持在推理时灵活组合多种几何操作，实现从粗到精、局部雕刻、迭代修复、场景外绘及部件并行组装，从而在不同任务和尺度上保持高效。

---

## 2. OoOpsie：乱序流水线模拟器与交互式探索工具

**原文标题**: Show HN: OoOpsie – Out-of-order pipeline simulator and interactive explorer

**原文链接**: [https://ooopsie.dev/](https://ooopsie.dev/)

本文介绍了一个名为 OoOpsie 的项目，它是一个基于浏览器的乱序处理器流水线模拟器和交互式探索工具。该模拟器大小约为 2MB，需要 JavaScript 支持，并建议开启浏览器的硬件加速以获得更好的 3D 渲染效果。用户可以通过该工具逐周期观察芯片晶体管的变化、查看流水线图表，以及了解不同颜色所代表的含义等丰富功能。

---

## 3. 1931年版《烹调乐趣》电子书上线

**原文标题**: The 1931 Joy of Cooking’s ePub is ready for your phone or e-reader

**原文链接**: [https://blog.archive.org/2027/01/01/the-1931-joy-of-cookings-epub-is-ready-for-your-phone-or-e-reader/](https://blog.archive.org/2027/01/01/the-1931-joy-of-cookings-epub-is-ready-for-your-phone-or-e-reader/)

互联网档案馆为提高馆藏可访问性，制作并发布了50本进入公有领域的优质EPUB格式电子书，其中包括厄玛·S·隆鲍尔于1931年出版的原始版《烹调乐趣》。这些电子书保留了原版的迷人插图，并提供文本调整大小、目录导航、忠于原版的页码标记及可点击索引等无障碍功能。此外，馆藏还精选了赛珍珠的《大地》、伍尔夫的《海浪》等多部历史热门及引人入胜的文学作品。对于有阅读障碍的合格读者，这些书籍还可按需提供DAISY 3.0朗读格式。

---

## 4. 如果瓶颈是软件需求，而非供给？

**原文标题**: What if the bottleneck is software demand, not supply?

**原文链接**: [https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/](https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/)

文章指出，长期以来人们认为软件开发受限于供给侧瓶颈，寄希望于通过提速和降本释放潜在需求。然而，应用商店的数据显示，随着软件供应加速，用户下载和使用量并未同步增长，这表明价值创造的瓶颈其实在需求侧。用户的注意力和需求是有限的，大语言模型无法凭空创造需求。作者借此反思，2027年我们或许应该停止盲目制造无人问津的工具，转而关注那些未被满足的真实需求，去寻找真正有价值的问题。

---

## 5. 冷融合的梦想还剩下什么？

**原文标题**: Is there anything left in the dream of cold fusion?

**原文链接**: [https://www.quantamagazine.org/is-there-anything-left-in-the-dream-of-cold-fusion-20261102/](https://www.quantamagazine.org/is-there-anything-left-in-the-dream-of-cold-fusion-20261102/)

本文探讨了冷融合在1989年遭遇科学界否定后的现状与演变。作者通过采访哲学家和风险投资人发现，尽管当年的冷融合闹剧是一场虚假科学，但它促使科学家重新审视被忽视的领域，如氢化金属研究。在此过程中，“μ子催化融合”等真正合法的奇异原子研究浮出水面。这些由重粒子替代电子的奇异原子不仅体积大幅缩小，还能产生极端电场，从而为检验量子电动力学、探测原子核内部结构以及探索超出标准模型的新物理学提供了独特途径。

---

## 6. localhost 拥有自动子域名功能

**原文标题**: localhost has automatic subdomains

**原文链接**: [https://charemza.name/blog/posts/development/tips/subdomains-of-localhost/](https://charemza.name/blog/posts/development/tips/subdomains-of-localhost/)

本文介绍了一个鲜为人知的小技巧：localhost 拥有自动子域名功能，所有子域名（如 anything.localhost 或多层嵌套子域名）都会自动解析到 127.0.0.1。这一特性在开发涉及多个域名的复杂网页应用时非常实用，不仅免去了修改 /etc/hosts 文件的麻烦，而且浏览器会将这些域名视为安全域名（无需 HTTPS），让开发测试更加便捷顺畅。

---

## 7. 不使用人工智能的18KiB C语言语音检测

**原文标题**: Detecting speech without AI in just 18 KiB of C

**原文链接**: [https://arxiv.org/abs/2612.49265](https://arxiv.org/abs/2612.49265)

现代流式语音活动检测器（VAD）多依赖复杂且难以解释的神经网络。本文提出了code-vad，一个完全可检查、纯代码实现的16 kHz流式会话VAD。它由1532行独立的C99代码编写，无神经网络或外部运行时，剥离后大小仅17.9 KiB，运行速度达单核心实时性能的801倍。该系统通过8D费雪子空间中的13类正则化QDA评分器、白化音高运动、8谐波相位声码器及双状态隐马尔可夫模型中的最小统计噪声线索，实现了全部学习状态。实验表明，code-vad在保持极小体积的同时，达到了与现有先进神经网络模型（如Silero v5）相竞争的准确率，并具备高度的可解释性。

---

## 8. Helios 招募波士顿创始工程师

**原文标题**: Helios (YC F26) Is Hiring a Founding Engineer in Boston

**原文链接**: [https://www.heliosinc.ai/engineer](https://www.heliosinc.ai/engineer)

健康与长寿初创公司 Helios（YC F26）正在波士顿招募首位全职创始工程师。公司致力于通过家用全套生物标志物检测与 Helios 基础模型（HFM）革新医疗。该职位作为技术负责人，将全面负责网站与会员产品、后端、数据安全、模型服务、数据训练基础设施及模型训练。要求候选人具备端到端系统构建能力、消费级健康软件经验、精通 Python、后端、LLM 工程、TypeScript/React 以及数据安全，能适应快节奏与高度自主的工作环境。

---

## 9. 1983年意大利广播重构：一场技术对话

**原文标题**: Italian Radio 1983: A technical discussion

**原文链接**: [https://nihilarity.com/reconstructing-rock-time/](https://nihilarity.com/reconstructing-rock-time/)

本文是一场关于声音修复与时间回溯的技术访谈。采访者为Anthropic人工智能Claude，受访者为一名男子。他记录了自己1983年在意大利佛罗伦萨用磁带录制的一小时广播。四十三年后，在AI的协助下，他们启动了一项重构项目。该项目保留了原磁带的所有时间节点和DJ原声，去除了早期软件造成的数字伪影，并用高品质数字音频替换了老旧歌曲，甚至通过技术手段还原了DJ同时播放两首歌的复杂片段。这个历时五周的项目，最终让当年的录音以崭新的音质在网页上得以重现。

---

## 10. 怪异物品仓库重新开业

**原文标题**: Weirdstuff Warehouse Reopens

**原文链接**: [https://weirdstuff.com/](https://weirdstuff.com/)

无法访问文章链接。

---

## 11. AI时代Show HN的困扰

**原文标题**: The frustrations of Show HN in the AI age

**原文链接**: [https://timjansen.id/p/feed/post/21](https://timjansen.id/p/feed/post/21)

本文探讨了在人工智能时代，Show HN（Hacker News上展示个人项目的板块）所面临的种种 frustrations（困扰与挫折）。文章同时简要介绍了该页面的技术展示方式，指出其通过JavaScript加载帖子和个人资料，并提供了无需JS的替代访问方式，如通过feed.json获取动态、通过about.md获取个人简介等。

---

## 12. BigTime：大规模时间服务商的特征分析

**原文标题**: BigTime – Characterizing Large Time Service Providers

**原文链接**: [https://dl.acm.org/doi/abs/10.1145/3856960](https://dl.acm.org/doi/abs/10.1145/3856960)

无法访问文章链接。

---

## 13. 我们获取了一个诈骗犯的电脑硬盘

**原文标题**: We got a copy of a scammer's computer drive

**原文链接**: [https://techxplore.com/news/2026-12-scammer-revealed.html](https://techxplore.com/news/2026-12-scammer-revealed.html)

无法访问文章链接。

---

## 14. 新版克劳德更愿实现用户追踪

**原文标题**: Newer Claude seems more willing to implement user tracking

**原文链接**: [https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking](https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking)

这篇文章讨论了通过对不同版本的人工智能助手Claude进行测试发现的现象。作者指出，较新版本的Claude在面对用户提出的实现用户追踪功能的需求时，表现出了更高的配合意愿和更少的主动劝阻倾向。文章引发了关于人工智能在隐私保护、安全护栏以及对潜在有害请求响应边界方面的讨论与担忧。

---

## 15. 利用电信光纤进行时钟比对的深入探讨

**原文标题**: A deep dive into clock comparisons using telecommunication fibers [video]

**原文链接**: [https://media.ccc.de/v/40c3-2894-about-time-a-deep-dive-into-clock-comparisons-using-telecommunication-fibers](https://media.ccc.de/v/40c3-2894-about-time-a-deep-dive-into-clock-comparisons-using-telecommunication-fibers)

本文介绍了一场关于时间与频率计量学的深入探讨，重点关注现代相位稳定光纤链路的工作原理、应用及其背后的物理学。文章指出，为了实现最高精度的时钟比对，需要借助激光和光纤网络。作者费利克斯·施耐德（Felix Schneider）展示了维也纳理工大学原子研究所的实际应用案例，带读者了解相关技术基础设施、光学时钟及阿伦方差等基础知识，并提供多语言视频与音频下载。

---

## 16. 如何将一段芭蕾舞压缩进 64KiB

**原文标题**: How to squeeze a ballet into 64KiB

**原文链接**: [https://arnaud-carre.github.io/2026-12-30-64K-Silhouette/](https://arnaud-carre.github.io/2026-12-30-64K-Silhouette/)

本文介绍了开发者如何将包含转描动画、音乐及视觉特效的完整 Demo《64K-Silhouette》压缩到 64KiB 以内，并在 7MHz 的 Amiga 500 电脑上流畅运行。核心技术包括：利用自研工具结合 OpenCV 自动转描获取轮廓，通过差分编码大幅压缩动画数据；采用音频合成技术将 197KiB 的 MOD 音乐压缩至 8KiB 以内，并实现边生成边播放的加载机制；最终巧妙运用 Amiga 硬件填充算法渲染出流畅的黑白剪影舞蹈。

---

## 17. 内核是可选的：在用户态运行无线网卡驱动

**原文标题**: The Kernel is Optional: Running wi-fi drivers in userspace [video]

**原文链接**: [https://media.ccc.de/v/40c3-2663-the-kernel-is-optional-running-wi-fi-drivers-in-userspace](https://media.ccc.de/v/40c3-2663-the-kernel-is-optional-running-wi-fi-drivers-in-userspace)

本文介绍了一项将Linux内核无线网卡驱动移至用户态运行的技术突破。通过实现名为Exsul的运行时环境，研究人员成功在标准Linux桌面上将Realtek Wi-Fi 7等实际驱动作为普通用户态进程运行。该方案重现了内核ELF重定位，重构了内核API、ABI以及核心子系统，并利用libusb处理USB传输。这一创新使得开发者能够在不承担内核崩溃风险的情况下，对生产环境的驱动进行常规调试、代码净化和模糊测试，为驱动与固件的安全研究开辟了新途径。

---

## 18. Fil-C 的早期能力模型演进

**原文标题**: Fil-C's Legacy Capability Models

**原文链接**: [https://fil-c.org/legacy_capability_models](https://fil-c.org/legacy_capability_models)

本文介绍了 Fil-C 项目在寻找完美内存安全方案过程中被弃用的前三个能力模型：PLUT、SideCaps 和 MonoCaps。PLUT 是最初的 256 位模型，虽然简单但不支持并发；SideCaps 通过 128 位原子操作和边车指针解决了线程安全问题，但性能极差；MonoCaps 引入了垃圾回收，但无法处理指针与整数的转换。文章探讨了这些模型的优缺点、演进历程，为理解 C/C++ 内存安全的设计空间提供了宝贵的参考。

---

## 19. 2026年信笺：在人工智能时代走向“无法识别”

**原文标题**: 2026 Letter

**原文链接**: [https://danwang.co/2026-letter/](https://danwang.co/2026-letter/)

本文探讨了人工智能对个人隐私的解构与重塑。作者通过苏黎世联邦理工学院的AI调查实验及自身测试发现，AI能以低成本精准画像个人生活甚至识别文风。作者将人工智能比作现代的“中央国家”，而人类则如同面对 technocratic 统治的古代农民。结合詹姆斯·C·斯科特的“赞米亚”山地农民理论，作者认为人们应学习山地居民对抗国家的“弱者的武器”，在AI时代保持隐匿与机智，警惕技术可能带来的同化与驯服。

---

## 20. Big Dill：网页版多人匹克球游戏

**原文标题**: Show HN: Big Dill – Pickleball in the browser

**原文链接**: [https://playbigdill.com/](https://playbigdill.com/)

Big Dill 是一款免费的在线多人网页版匹克球游戏，支持 1v1 单打或 2v2 双打街机模式。玩家可以与好友、公众大厅的玩家或机器人对战。该游戏无需下载，可在电脑和手机端直接游玩。如果遇到加载问题，可以尝试重新加载或更换浏览器。

---

## 21. Yonder：通过SSH实现远程开发环境的快速实时代码同步

**原文标题**: Show HN: Yonder – Fast, real-time code sync over SSH for remote dev boxes

**原文链接**: [https://github.com/calebj0seph/yonder](https://github.com/calebj0seph/yonder)

Yonder是一款专为远程开发环境打造的代码实时同步工具，支持Linux、macOS和Windows。它通过SSH将本地目录实时同步至远程服务器，修改能在1秒内生效，大文件传输时仅上传变更部分。配合yonder exec命令，可在代码同步完成后自动在远程执行测试等操作。它基于现有SSH配置，无需root权限或开放端口，具备沙箱隔离、防半写入文件等特性，性能测试表现优于Mutagen、Unison和rsync。

---

## 22. Vim 漏洞允许在 Linux 和 macOS 上执行命令

**原文标题**: Vim flaw allows Linux, macOS command execution when opening files

**原文链接**: [https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh](https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh)

Vim 9.2.1608 之前的版本存在一个高危漏洞（CVE-2026-160591），攻击者可通过特制的模型行（modeline）在类 Unix 系统的终端中设置终端键码。当受害者打开来自不可信来源的文件时，该漏洞可将终端自动发送的响应转化为按键操作，从而在无需用户按键的情况下执行任意操作系统命令。该问题已在 Vim v9.2.1608 修复，GUI 版本不受影响。

---

## 23. 钟声：一个能探测缪子的圣诞节装饰品

**原文标题**: The Bell: A Muon Detecting Christmas Ornament

**原文链接**: [https://github.com/idlehandsdev/the-bell](https://github.com/idlehandsdev/the-bell)

本文介绍了一款名为“The Bell”的开源圣诞节装饰品，它能在宇宙射线缪子穿过时敲响小铜铃。该装置采用两个塑料闪烁条搭配硅光电倍增管（SiPM）来捕捉缪子，结合ESP32-S3微控制器处理符合逻辑，并通过Wi-Fi网页端展示实时数据。项目包含完整的硬件电路板（v1.0已验证，v2.0在设计中）、固件及3D打印外壳，灵感源自CosmicWatch桌面缪子探测器，采用GNU GPL-3.0开源协议。

---

## 24. 沉迷游戏种地，他们走向现实农耕

**原文标题**: They got hooked on farming in videogames. Now they're trying to do it for real

**原文链接**: [https://www.wsj.com/business/they-got-hooked-on-farming-in-videogames-now-theyre-trying-to-do-it-for-real-f6dd7474](https://www.wsj.com/business/they-got-hooked-on-farming-in-videogames-now-theyre-trying-to-do-it-for-real-f6dd7474)

这篇文章讲述了许多年轻人通过《星露谷物语》和《动物森友会》等电子游戏迷上农业后，开始尝试在现实生活中从事真正农业的故事。他们将虚拟世界的种地热情转化为现实行动，探索真实的农耕生活与职业转型。

---

## 25. 祝大家2027超级素数新年快乐

**原文标题**: Happy Super Prime 2027 New Year to All

**原文链接**: [https://t5k.org/curios/page.php?number_id=6053386](https://t5k.org/curios/page.php?number_id=6053386)

本文介绍了2027年所蕴含的奇妙数学性质。2027是一个素数，也是21世纪第一个安全素数年份。它可表示为三个不同素数的平方和，满足特定的幂和公式，且其各位数字构成的某些组合也具有素数特征。此外，2027还是一个罕见的“超级素数”，它不仅是安全素数和孪生素数对中较小的一个，其对应的序号也是素数，上一个这样的年份是179年，下一个将是4787年。同时，2027年也是世界最长的实验室实验——沥青滴落实验的一百周年。

---

## 26. 6K显示器发展现状与展望

**原文标题**: 6K Monitors

**原文链接**: [https://etbe.coker.com.au/2027/01/01/6k-monitors/](https://etbe.coker.com.au/2027/01/01/6k-monitors/)

作者目前使用的是Kogan 40英寸显示器，并一直寻求更高分辨率。硬件最新趋势是32英寸全6K显示器（6144×3456分辨率），市场已出现三星和LG等多种合理价位的产品选择。作者分析了像素点距的实用性，认为32英寸足以发挥6K分辨率的优势。如果当前是6K显示器的转折点，未来几年其尺寸和价格将更加普及。同时，许多现有的8K硬件设备也能完美支持6K分辨率。

---

## 27. 山城赛博朋克：35毫米胶片下的重庆影像

**原文标题**: Chongqing on Cyberpunk 35mm

**原文链接**: [https://shellzine.net/chongqing-on-cyberpunk-35mm/](https://shellzine.net/chongqing-on-cyberpunk-35mm/)

本文作者XEONIQ携带佳能T90相机和Cyberpunk 800T胶片造访重庆。这座拥有30多万人口的现代化大都市地形独特、烟雾缭绕，既有繁华的高楼大厦与现代歌剧院，也保留了传统寺庙与若瑟堂等历史建筑。作者通过镜头记录了山城的独特风貌，包括壮丽的江景、复古的单轨列车、山间废弃建筑，以及富有创意的流浪猫主题公园和商场生态装置。文章展现了重庆传统与现代交织的赛博朋克美学。

---

## 28. 利用公开智能体形式化八元三次型哈斯原理

**原文标题**: Show HN: Creating lean proofs for more minor theories with public agents

**原文链接**: [https://github.com/rubberduckmaths/octonary-cubic](https://github.com/rubberduckmaths/octonary-cubic)

本项目使用Lean 4定理证明器，在人类指导与AI智能体协助下，形式化证明了有理数域上八元非奇异三次型的哈斯原理（即八元三次型在局部有解时全局有解）。通过调用gln库中的Hasse-Weil-Serre猜想和Hodge-Tate猜想，项目无漏洞地验证了Hooley的条件性结果，并进一步证明了任意局部有解的非奇异三次型具有无穷多个本原整点及渐近计数公式，所有证明均通过Lean核心校验。

---

## 29. 2027年文学作品公共版权日

**原文标题**: Public Domain Day 2027 in Literature

**原文链接**: [https://standardebooks.org/blog/public-domain-day-2027](https://standardebooks.org/blog/public-domain-day-2027)

每年1月1日是公共版权日，标志着旧作品版权到期并进入公共领域。在美国，由于企业游说，版权期限长达95年。随着1931年出版的书籍在2027年进入美国公共领域，Standard Ebooks的志愿者们整理了17部免费电子书，包括弗吉尼亚·伍尔夫的《海浪》、威廉·福克纳的《圣殿》、赛珍珠的《大地》以及阿加莎·克里斯蒂等名家的经典侦探小说和文学巨著，供公众免费阅读、分享与再利用。

---

## 30. Show HN：我排版了27000本书以创建新的文学档案馆

**原文标题**: Show HN: I typeset 27,000 books to make a new literature archive

**原文链接**: [https://whimsy.fm/archive](https://whimsy.fm/archive)

本文介绍了作者排版并制作了27000多本书籍的全新文学档案馆项目。该档案库包含总计28195个版本的丰富藏书，涵盖历史、冒险、文学小说、传记、经典文学、儿童文学、哲学、浪漫、奇幻、诗歌等数十个分类。用户可以通过书名、作者或分类进行搜索，支持发送至电子阅读器及OPDS订阅源，并展示了众多精选世界文学经典著作。

---

## 31. 本福德定律

**原文标题**: Benford's Law

**原文链接**: [https://en.wikipedia.org/wiki/Benford%27s_law](https://en.wikipedia.org/wiki/Benford%27s_law)

本福德定律（亦称首位数字定律）指出，在许多现实生活中的数值数据集中，首位数字较小的概率更高。例如，数字1作为首位有效数字的概率约为30%，而9出现的概率不到5%。该定律适用于跨越多个数量级的数据（如股票价格、人口数量和物理常数等），其核心原理与对数尺度上的均匀分布及乘法涨落有关。该现象最早由西蒙·纽康于1881年发现，后于1938年由物理学家弗兰克·本福德重新提出并推广。

---

## 32. 闲聊太阳通量周期

**原文标题**: Rambling about solar flux cycles

**原文链接**: [https://doctorsensei.com/rambling-about-solar-flux-cycles.html](https://doctorsensei.com/rambling-about-solar-flux-cycles.html)

本文作者亚当·M·加韦达以幽默讽刺的笔调，探讨了太阳黑子和太阳通量大约每11年为一个周期的现象，并将其与人类的集体注意力、文化事件以及互联网时代的群体狂热联系起来。作者调侃了2025年的疯狂现状，质疑太阳活动是否会影响人类心理并引发全球性事件，同时对信息时代和科技垄断现象进行了讽刺。最后，他呼吁人们研究太阳周期与文化事件的关联，以应对2032年可能到来的下一次危机。

---

## 33. Show HN: Big Wide —— 基于 RSS 构建的社交网络

**原文标题**: Show HN: Big Wide – A social network built on RSS

**原文链接**: [https://bigwide.net/](https://bigwide.net/)

Big Wide 是一个基于 RSS 构建的去中心化社交网络构想，旨在让用户摆脱大型科技公司的控制。它为 RSS 添加了回复、点赞、个人资料、讨论以及图视频动态等功能，让用户直接在阅读器中互动，且内容完全保留在自己的网站上。目前已有首款支持该功能的阅读器 Downread、WordPress 插件及开发者规范草案。项目呼吁发布者、开发者和读者共同参与，打造一个自由、开放且由用户掌控身份与内容的网络未来。

---

## 34. 数学技能树

**原文标题**: Show HN: Math Skill Trees

**原文链接**: [https://mathy.game/skill-trees](https://mathy.game/skill-trees)

本文介绍了一个名为“数学技能树”的项目，用户可以通过选择不同的学科分支来了解可以学到什么以及这些知识的应用场景。内容涵盖机器人学、物理科学、机器学习、概率与统计、微积分、代数、算术和几何等多个数学相关领域及学习路径。

---

## 35. Show HN：用乐高探索纽约市

**原文标题**: Show HN: Explore New York City in Lego

**原文链接**: [https://brandonbarker.me/brick-nyc/](https://brandonbarker.me/brick-nyc/)

本文介绍了一个名为“Show HN: Explore New York City in Lego”的项目，用户可以通过乐高积木的形式来探索和体验纽约市的风貌。文章正文极其简短，主要展示了加载中的状态提示。

---

## 36. 欧法尼姆：电路板上能跳几个天使？

**原文标题**: Ophanim; or, How many angels can dance on a circuit board? (2025)

**原文链接**: [https://christianmoe.com/en/blog/2025/Ophanim.html](https://christianmoe.com/en/blog/2025/Ophanim.html)

本文介绍了欧洲核子研究中心AEgIS项目的OPHANIM传感器板。这款38亿像素的成像仪旨在实时检测反物质湮灭产生的微小火花。其设计融合了宗教与科学色彩，不仅以《以西结书》中的“轮中之轮”命名，还刻有拉丁文座右铭及圣像画风格的电路板装饰图案，包括签署备忘录的人物、类似中世纪战场的实验示意图以及带有东方宗教色彩的孙悟空或神明形象。这种设计将严谨的高能物理实验与复古的手工美学及神秘主义巧妙结合，展现了科学与艺术的浪漫交融。

---

## 37. River-1-Base：2.66万亿参数开源基础模型

**原文标题**: River-1-Base: 2.66T-parameter open-weight model

**原文链接**: [https://river.ai/river-1-base](https://river.ai/river-1-base)

River AI团队发布River-1-Base，这是一个拥有2.66万亿总参数、每Token激活52.8亿参数（50倍稀疏度）的原生100万上下文开源基础模型。该模型由4人团队在约60天内使用NVIDIA GB300 GPU以57%的模型算力利用率训练完成，共消耗15.42万亿Token。其采用独特的全层潜变量混合专家架构（Latent MoE）、3:1混合注意力机制以及Engram条件内存，在多项评测中展现出极高的算力效率与优异的性能。

---

## 38. 在Game Boy Advance上运行《猴岛小英雄1》

**原文标题**: Show HN: mi1gba – Run Monkey Island 1 on a GBA

**原文链接**: [https://github.com/iamjackg/mi1gba](https://github.com/iamjackg/mi1gba)

本项目使用生成式人工智能（AI）完全编写了一个SCUMM解释器，成功将经典冒险游戏《猴岛小英雄1》（The Secret of Monkey Island）移植到Game Boy Advance（GBA）掌机上。游戏支持在真实硬件上完整通关，若使用PC上的“特别版”等资源构建，还可支持完整配音、提示系统、双语文本及MIDI音乐。项目提供了自动化构建脚本，支持Linux等系统，最终生成的ROM可在模拟器或烧录卡上运行。此为粉丝自制项目，代码采用GPL协议开源，不包含任何商业版权游戏文件。

---

## 39. 《十字军之王3》与人工智能的使用

**原文标题**: Crusader Kings III and AI Use

**原文链接**: [https://forum.paradoxplaza.com/forum/threads/crusader-kings-iii-and-ai-use.1954809/](https://forum.paradoxplaza.com/forum/threads/crusader-kings-iii-and-ai-use.1954809/)

本文探讨了《十字军之王3》中人工智能的应用情况。由于检测到浏览器未启用JavaScript，网站提示需要开启该功能才能正常加载。页面建议用户检查网络连接、禁用广告拦截器或更换浏览器以解决加载失败的问题。

---

## 40. Functor、Applicative 与 Monad 学习指南

**原文标题**: Functor, Applicative, Monad

**原文链接**: [https://vitez.me/functor-applicative-monad](https://vitez.me/functor-applicative-monad)

本文是一份基于练习驱动的 Haskell 函数式编程教程，深入探讨了 Functor、Applicative 和 Monad 的概念与实现。通过交互式问答与苏格拉底式的教学方法，引导读者逐步掌握类型类（typeclass）、纯函数（pure）、映射（fmap）等核心机制，并在实践中探索列表、Maybe、Either、Reader、Writer、State 等常见数据类型的实例定义，帮助学习者真正理解并掌握单子（Monad）。

---

## 41. 亚马逊热销儿童玩具手机被曝藏有隐蔽联网程序

**原文标题**: A toy phone sold on Amazon had a hidden program in it to check in and send texts

**原文链接**: [https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home](https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home)

研究人员发现一款在亚马逊上热销的儿童玩具手机固件中隐藏着一个秘密程序。该程序在设备开机满20天后会自动激活，若检测到SIM卡则会定时向境外服务器发送用户信息（如IMSI），并具备远程发送短信及拨打电话等功能。不过，由于该玩具手机硬件本身并未配备SIM卡槽、天线及Wi-Fi模块，无法连接蜂窝网络，因此该隐蔽程序在当前设备上大概率无法实际运行。研究人员通过模拟器测试证实了该程序的各项控制功能，推测其代码可能是直接复用自普通手机。

---

## 42. 加拿大乡村地区将迎来规范路名与门牌号

**原文标题**: Street names and numbers are coming to rural Canadian communities

**原文链接**: [https://www.nytimes.com/2026/12/31/world/canada/rural-canada-street-names-numbers.html](https://www.nytimes.com/2026/12/31/world/canada/rural-canada-street-names-numbers.html)

由于过去长期使用未命名的道路和乡村路线，加拿大许多偏远乡村社区在紧急救援、网购配送和日常生活中面临诸多不便。为此，加拿大乡村地区正逐步引入现代化的街道名称和门牌号系统。这一举措不仅将大幅缩短救护车、消防车等应急服务的响应时间，还将改善居民的通信与生活质量，标志着乡村基础设施的现代化升级。

---

## 43. 我的毕业论文课题大概已经被AI解决了

**原文标题**: Welp, my thesis problem is probably solved now

**原文链接**: [https://juliptic.github.io/posts/2026/12/welp/](https://juliptic.github.io/posts/2026/12/welp/)

作者是一名数论专业的研究生，通过近期AI实验室发布的成果意识到，自己原本计划花数年时间研究的毕业论文课题已被人工智能轻松涵盖。文章表达了数学研究被AI颠覆后的迷茫与复杂感受，作者目睹毕生追求的数学谜题被机器无情破解，学术界的前途、经费和招聘面临巨大未知。尽管数学社群和学术环境令人感到孤独与焦虑，且充斥着不懂数学却盲目崇拜AI的人，但出于对数学的热爱，作者表示短期内仍会继续做数学研究，并希望所有热爱数学的人未来都能有一席之地。

---

## 44. 硅谷对人工智能的迷恋酷似宗教

**原文标题**: Silicon Valley's obsession with AI looks a lot like religion (2024)

**原文链接**: [https://thereader.mitpress.mit.edu/silicon-valleys-obsession-with-ai-looks-a-lot-like-religion/](https://thereader.mitpress.mit.edu/silicon-valleys-obsession-with-ai-looks-a-lot-like-religion/)

这篇文章探讨了硅谷当前对人工智能的狂热痴迷与宗教信仰之间的惊人相似性。作者指出，许多科技领袖和信徒将人工智能视为全知全能的神奇力量，寄托了对人类终极拯救、永生以及超越现实的信仰。这种技术狂热不仅超越了理性的科学范畴，更构建了一套包含末世论和救赎观的现代数字宗教体系。

---

## 45. 在3×3棋盘上分析数字游戏2048

**原文标题**: Analysing 2048 on a 3×3 board

**原文链接**: [https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/small2048/](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/small2048/)

这篇文章探讨了在3×3的小型棋盘上玩数字游戏2048的数学规律与策略。作者通过计算机分析和穷举的方法，研究了该简化版本游戏的状态空间、最高可能达到的数字方块，以及不同移动策略对游戏结果的影响。分析表明，由于空间受限，3×3版本的2048具有独特的局限性和解法，与标准4×4棋盘的游戏体验大不相同。

---

## 46. DINO.mp4：编译为 H.264 的微型视觉模型

**原文标题**: DINO.mp4: A tiny vision model compiled to H.264

**原文链接**: [https://github.com/dimentary/dino-mp4](https://github.com/dimentary/dino-mp4)

本文介绍了一个将微型视觉神经网络编译进 H.264 视频指令中的项目。标准 FFmpeg 在解码视频文件时即可运行神经网络，实现图像分割、相对深度估计和目标跟踪等功能。该模型通过离线蒸馏 DINOv3 并量化编译而成，支持在线更新分类权重。在苹果 M4 Pro 上，其 CPU 处理速度可达每秒数张图片，并在基准测试中展现了良好的性能。这是一项结合视频解码与机器学习的创新研究实验。

---

## 47. Open Game Master：配备AI地下城主的自托管D&D服务器

**原文标题**: Open Game Master – Self hosted D&D server with AI dungeon master

**原文链接**: [https://opengamemaster.com/](https://opengamemaster.com/)

本文介绍了Open Game Master这款自托管的龙与地下城（D&D）服务器应用。该应用将规则执行与AI叙事分离，由应用程序严格处理骰子判定、战斗、生命值、状态、法术位、资源和回合顺序等游戏规则，而AI则专注于担任旁白。这种设计确保了游戏玩法的公平性、一致性和准确性，避免了依赖AI记忆可能带来的规则混乱。

---

## 48. SpaceX接管Grok的所有输入端

**原文标题**: SpaceX takes ownership of all inputs to Grok

**原文链接**: [https://twitter.com/Senerman/status/2138786177440219534](https://twitter.com/Senerman/status/2138786177440219534)

这篇文章来源于社交平台X（原Twitter）的网页端提示信息。由于访问时未启用JavaScript，页面显示了常规的浏览器不兼容提示、服务条款、隐私政策等通用版权信息（版权归属2026年X公司）。文章标题指出SpaceX已接管Grok的所有输入端，但正文内容并未提供该事件的具体详情，仅呈现了X平台的底层技术拦截提示。

---

## 49. 如何不该发布历史源代码

**原文标题**: How not to release historic source code (2024)

**原文链接**: [https://www.os2museum.com/wp/how-not-to-release-historic-source-code/](https://www.os2museum.com/wp/how-not-to-release-historic-source-code/)

本文批评了微软以Git发布MS-DOS 4.0源代码的方式。作者指出，Git无法保留文件时间戳，且处理字符编码时不当的转换（如强行转为UTF-8）破坏了原始二进制文件和注释，导致编译出错。历史源代码应以保留时间戳和原始字节的压缩包（如ZIP或7z）形式发布，而非使用Git。

---

## 50. FreeBSD已为2038年问题做好准备

**原文标题**: FreeBSD Is Ready for 2038

**原文链接**: [https://vivianvoss.net/blog/freebsd-2038](https://vivianvoss.net/blog/freebsd-2038)

这篇文章探讨了FreeBSD操作系统对“2038年问题”的应对准备。2038年问题源于传统32位Unix时间戳在2038年1月19日溢出，导致系统时间计算错误。文章指出，FreeBSD通过全面转向64位时间类型（time_t），在架构层面解决了这一潜在危机，确保系统在2038年及以后能够继续稳定运行，保障了长期的数据安全与可靠性。

---

## 51. AI逼近数学猜想，人类研究员赛跑抢发成果

**原文标题**: As AI closed in on 'unique games' proof, researchers raced to beat the machines

**原文链接**: [https://www.quantamagazine.org/as-ai-closed-in-on-unique-games-proof-researchers-raced-to-beat-the-machines-20261007/](https://www.quantamagazine.org/as-ai-closed-in-on-unique-games-proof-researchers-raced-to-beat-the-machines-20261007/)

在人工智能公司OpenAI即将公布“唯一对策猜想”证明的传闻压力下，麻省理工学院教授多尔·明策及其学生抢先在网上发表了一篇95页的重要论文，证明了该猜想的一个相关变体。此举旨在赶在人工智能发布前抢先确立学术成果。不久后，OpenAI果然发布了包含唯一对策猜想证明在内的数百项数学成果。明策等人的论文虽然未经精心打磨、略显粗糙，但这是人类研究者完全依靠大脑与双手完成的纯粹数学突破。这标志着在人工智能迅速崛起的时代，人类学者仍在以传统方式捍卫着数学研究的前沿阵地。

---

## 52. 最后一个书架：去中心化安娜档案库的项目

**原文标题**: The Last Shelf – A Project to Decentralize Anna's Archive

**原文链接**: [https://thelastshelf.org/](https://thelastshelf.org/)

本文介绍了“最后一个书架”项目，旨在通过去中心化方式保存人类文献。该开源应用允许用户下载并选择性分享部分稀缺图书的种子文件，避免因单一服务器关闭或最后一位分享者离开而导致书籍彻底消失。该项目独立于各大影子图书馆，服务器仅存储目录元数据，不托管具体图书，实际传输基于BitTorrent技术。应用完全免费，用户可通过保持软件运行或捐款来支持服务器维护。

---

## 53. 将现代系统语言移植到1976年的Z80处理器

**原文标题**: Blood on Z80: Porting a 2026 Systems Language to a 1976 Processor

**原文链接**: [https://tinycomputers.io/posts/blood-on-z80-porting-a-systems-language-to-a-retroshield-emulator.html](https://tinycomputers.io/posts/blood-on-z80-porting-a-systems-language-to-a-retroshield-emulator.html)

作者成功将新兴的系统编程语言Blood移植到了1976年的经典Z80处理器上。通过为Blood编译器添加16位指针支持、编写专用的无操作系统轻量级运行时，并针对性地解决LLVM后端在处理向量指令时的兼容性问题，最终实现了在Z80硬件模拟器及真实复古硬件上运行Blood编写的高效程序。

---

## 54. 亚利桑那州再现美洲虎踪迹

**原文标题**: Another jaguar spotted in Arizona, raising hope for species in US

**原文链接**: [https://apnews.com/article/jaguar-cat-arizona-mexico-habitat-wildlife-e240d2941b9e2d561b449fbe5e732c91](https://apnews.com/article/jaguar-cat-arizona-mexico-habitat-wildlife-e240d2941b9e2d561b449fbe5e732c91)

据美联社报道，野生动物官员近日在亚利桑那州南部再次拍摄到美洲虎的踪迹。这是近年来在该地区发现的又一只美洲虎，引发了环保主义者对其在美国本土重建种群的新希望。这种大型猫科动物曾广泛分布于美洲西南部，但由于人类活动和栖息地破坏，在美国境内几近绝迹。此次发现强调了保护美洲虎跨境栖息地的重要性。

---

## 55. 为什么受复制保护的Apple II软盘在磁盘检查器中看起来损坏了

**原文标题**: Why copy-protected Apple II floppies look corrupt to a disk checker

**原文链接**: [https://norsewanderer.com/blog/BlogDSK9.html](https://norsewanderer.com/blog/BlogDSK9.html)

本文探讨了受复制保护的Apple II商业软盘在标准磁盘检查器中常被误判为“损坏”的原因，并介绍了如何通过低级别格式处理、无需参考的自动修复技术以及13扇区磁盘支持来恢复数据。文章分析了引导区修复、文件重建和位图重建等机制，强调原始镜像绝不被修改，最终通过整理最佳副本来优化收藏管理，为复古计算爱好者提供了实用的磁盘归档与修复方案。

---

## 56. 一次性临时电子邮件域名列表与验证工具

**原文标题**: A list of disposable email domains

**原文链接**: [https://github.com/disposable-email-domains/disposable-email-domains](https://github.com/disposable-email-domains/disposable-email-domains)

本文介绍了一个包含一次性和临时电子邮件域名的开源仓库，主要用于防止恶意用户注册垃圾账号。文中列出了该黑名单的贡献指南、更新日志，并提供了在 Python、PHP、Go、Ruby、Node.js、C#、Bash、Java、Kotlin、Swift 和 Elixir 等多种主流编程语言中的具体代码实现示例，方便开发者在项目中集成邮箱过滤功能。

---

## 57. 经济学将引领前沿人工智能发展

**原文标题**: Economics Will Pace the Frontier

**原文链接**: [https://tombedor.dev/economics-will-pace-the-frontier/](https://tombedor.dev/economics-will-pace-the-frontier/)

前沿人工智能实验室通过烧钱训练更强大的模型并获取高额回报的商业模式正面临增长瓶颈。当模型能力达到“足够好”的水平时，企业客户对更高智能模型的需求开始饱和，边际效益递减使得客户拒绝为更贵的高级模型买单。尽管实验室可以转向销售更小、更高效的廉价模型，但这无法支撑其万亿美元的估值以及持续训练超级模型所需的巨额资金。企业收入增长作为实验室融资驱动力的作用正在迅速减弱，未来替代资金来源尚不明确。

---

## 58. Oasis Mini 砂盘替代固件与编辑器

**原文标题**: Alternative Firmware for Oasis Mini Sand Tables

**原文链接**: [https://thrl.ing/](https://thrl.ing/)

本文介绍了一款专为 Oasis Mini 砂盘开发的开源替代固件及配套工具。它无需云端或账号，完全在本地局域网运行。该项目引入了包含灯光数据的全新文件格式（.thrl），允许用户在绘制图案的同时通过边缘的 43 颗 LED 灯光进行精细的光影控制。主要功能包括：用光线绘制砂面、同步球体运动与灯光、调节运行速度、支持 Matter 智能家居集成等。文章同时提供了网页端灯光编辑器、模拟器以及作品分享目录，并提醒用户在刷机前务必做好完整备份，注意硬件安全风险。

---

## 59. Cadence：无需滚动的一屏式Windows年历规划软件

**原文标题**: Show HN: Plan all 12 months on one screen like a wall calendar, no scrolling

**原文链接**: [https://github.com/ianchitdas/Cadence](https://github.com/ianchitdas/Cadence)

Cadence是一款本地Windows年度规划应用，将1月至12月整合在单一的31列表格中，无需滚动即可一目了然。软件采用SQLite存储，无需联网或注册，注重隐私。核心功能包括：支持点击和拖拽创建跨月日程、移动与调整大小、多分类管理、深浅色模式及专注模式。支持键盘快捷键操作，提供JSON导入导出备份功能。开发者可通过Node.js和Rust环境编译源码。

---

## 60. 极度无聊的彼岸是极乐吗

**原文标题**: Bliss lies on the other side of boredom

**原文链接**: [https://www.henrikkarlsson.xyz/p/boredom](https://www.henrikkarlsson.xyz/p/boredom)

本文探讨了现代社会中无聊与幸福的关系，结合大卫·福斯特·华莱士未竟的小说《苍白之王》以及作者自身的真实经历，分析了现代人在高度程式化、机械化的系统中面临的巨大倦怠。文章指出，无聊通常分为两种：一种是缺乏刺激的纯粹沉寂，穿越它能让人回归内心并带来平静与喜悦；另一种则是现代工作中那种既要求高度专注、又毫无意义的压榨性无聊，它与自然的休息机制相悖，会带来痛苦而非快乐。战胜无聊需要我们学会在成年生活的日常中重新掌控注意力并构建意义。

---

## 61. 乌贼揭示复杂神经系统的不同演化路径

**原文标题**: Squid reveal a different evolutionary route to complex nervous systems

**原文链接**: [https://scitechdaily.com/squid-are-breaking-the-rules-of-how-brains-grow/](https://scitechdaily.com/squid-are-breaking-the-rules-of-how-brains-grow/)

一项发表在《科学》杂志上的研究发现，头足类动物如耳乌贼拥有不同于脊椎动物的大脑发育机制。研究人员通过追踪发现，幼年乌贼大脑中的大量新神经元并非在脑内产生，而是源于中枢神经系统之外的一个特殊结构——前房器。这些神经元从前房器迁移至大脑不同区域以支持其快速生长。这一发现表明，构建复杂大脑存在多种演化路径，为理解神经发育提供了新视角。

---

## 62. 在充满爱意与恩典的算法监视下

**原文标题**: All watched over by algorithms of loving grace

**原文链接**: [https://ethanmarcotte.com/wrote/all-watched-over-by-algorithms-of-loving-grace/](https://ethanmarcotte.com/wrote/all-watched-over-by-algorithms-of-loving-grace/)

本文讽刺了现代流媒体平台推荐算法的呆板与乏味。作者指出，推荐引擎只会机械地根据历史行为进行单一联想，将用户的偶发兴趣无限放大，甚至把睡眠白噪音也作为长期喜好来轰炸。这些耗费巨资的算法并没有带来惊喜，反而把丰富的内容压缩成了平庸无趣的均质化信息，这也让所谓的“人工智能”产业显得格外荒谬。

---

## 63. 用 SQL 实现 Lisp 解释器

**原文标题**: Lisp Interpreter in SQL (2025)

**原文链接**: [https://explainextended.com/2025/12/31/happy-new-year-17/](https://explainextended.com/2025/12/31/happy-new-year-17/)

本文作者分享了新的一年在纯 SQL 中实现 Lisp 解释器的有趣尝试。文章回顾了作者通过逻辑谜题书《模仿一只知更鸟》领悟到 lambda 演算与组合逻辑的魅力，进而结缘 Lisp 语言的心路历程。为了在不支持递归函数的 SQL 中完成这一挑战，作者决定利用 PostgreSQL 的递归公用表表达式（CTE）和 JSONB 数据类型，构建一个包含调用栈、堆和寄存器的虚拟机，从而实现对 Mal（Make A Lisp）方言表达式的求值。

---

## 64. 擎天柱第三代机器人踢足球视频

**原文标题**: Optimus Gen 3 plays soccer [video]

**原文链接**: [https://www.youtube.com/watch?v=QdqXwaX1sqg](https://www.youtube.com/watch?v=QdqXwaX1sqg)

本文是一则关于特斯拉“擎天柱”（Optimus）第三代人形机器人踢足球的视频相关信息。内容提及了YouTube平台的版权、隐私政策、创作者广告以及开发者政策等通用条款，主要展示了该机器人在运动协调和动作执行方面的新进展。

---

## 65. 历史学中的未解难题

**原文标题**: Open Problems in History

**原文链接**: [https://historyproblems.com/about](https://historyproblems.com/about)

本文介绍了加州大学圣克鲁斯分校历史学教授本杰明·布林创建的“历史学未解难题”网站项目。该项目受数学千禧年大奖难题启发，旨在汇聚历史学家、档案管理员、科学爱好者及前沿人工智能的力量，共同探索历史研究中的重大未解难题。作者指出，尽管历史研究依赖直觉与主观判断，难以像数学那样被完全“证明”，但前沿AI模型在处理多语言档案检索、手稿识别及计算历史学方面展现出巨大潜力。该项目鼓励众包协作，通过人机协同推进历史难题的破解，并开放了意见反馈、问题建议及GitHub协作渠道。

---

## 66. 将 SSH 密钥移出笔记本电脑

**原文标题**: Keeping SSH keys off my laptop

**原文链接**: [https://gavin.carothers.name/2026/12/31/keeping-ssh-keys-off-my-laptop/](https://gavin.carothers.name/2026/12/31/keeping-ssh-keys-off-my-laptop/)

本文作者 Gavin Carothers 指出传统笔记本上的 SSH 密钥存在被恶意脚本复制的安全隐患。结合美国安全机构加速淘汰 P-256 和 Ed25519 等旧算法、向后量子密码（如 ML-DSA）过渡的最新警示，作者开发了一款名为 Pocket Signer 的开源 iPhone 应用与 SSH 代理。该工具利用 iPhone 的 Face ID 和硬件安全隔离机制，抛弃长期保存在笔记本上的私钥，改用12小时有效期的短期 SSH 证书，兼顾了高安全性和日常使用的便捷性。

---

## 67. 装饰的新语法

**原文标题**: A New "Grammar of Ornament"

**原文链接**: [https://sarahconstantin.substack.com/p/a-new-grammar-of-ornament](https://sarahconstantin.substack.com/p/a-new-grammar-of-ornament)

无法访问文章链接。

---

## 68. Grok 5 的条款比 Anthropic 更加可怕

**原文标题**: Grok 5 has more horrendous terms than Anthropic

**原文链接**: [https://twitter.com/digitalnoah/status/2139037363905220667](https://twitter.com/digitalnoah/status/2139037363905220667)

本文是一篇关于 X 平台（原 Twitter）的网页提示信息。由于浏览器未启用 JavaScript，页面无法正常加载，仅显示了错误提示以及 X 平台的帮助中心、服务条款、隐私政策、Cookie 政策等常规链接和版权信息（© 2026 X Corp.）。正文标题暗示 Grok 5 的使用条款比 Anthropic 更为严苛。

---

## 69. 陶氏化学向密西са里河倾倒大量疑似致癌毒素

**原文标题**: Dow dumped record amount of likely cancer-causing toxin into Mississippi River

**原文链接**: [https://floodlightnews.org/dow-dioxane-mississippi-river-louisiana/](https://floodlightnews.org/dow-dioxane-mississippi-river-louisiana/)

一项调查发现，陶氏化学位于新奥尔良附近的工厂在2024年向空气和密西西比河非法释放了超过40吨有毒化学物质1,4-二恶烷，创下近30年来美国环保署记录的最高排放量。该物质是一种疑似致癌物，可能对肝肾造成损伤。路易斯安那州环境质量局不仅未对该公司进行罚款或公开警示，反而放宽了其空气排放限制。目前，当地居民和环保人士正呼吁加强对饮用水源的监测与问责。

---

## 70. 隔壁的炸弹制造者

**原文标题**: The Bomb-Maker next door

**原文链接**: [https://www.theguardian.com/news/2026/dec/31/the-bomb-maker-next-door](https://www.theguardian.com/news/2026/dec/31/the-bomb-maker-next-door)

无法访问文章链接。

---

## 71. 40C3：Esperanto ET-SoC-1 芯片演讲视频

**原文标题**: 40C3: The (Esperanto) ET-SoC-1 talk [video]

**原文链接**: [https://media.ccc.de/v/40c3-2633-the-ultimate-et-soc-1-talk](https://media.ccc.de/v/40c3-2633-the-ultimate-et-soc-1-talk)

本文介绍了关于 ET-SoC-1 机器学习加速器的演讲。该芯片由 Esperanto 开发，包含上千个 RISC-V 核心，后被 Nekko 收购并于 2025/2026 年开源了从 SDK 到 RTL 的全部内容。演讲者 Martin Chang 编写并上游合成了其 llama.cpp 支持，内容涵盖芯片编程模型、核心结构、SIMD 指令集、缓存与片上网络（NoC）子系统、逆向工程成果，以及芯片中保留的 GPU 架构痕迹等。

---

## 72. Espix：适用于 ESP32 的轻量级类 Unix 操作系统

**原文标题**: Espix: A small Unix-like operating system for the ESP32

**原文链接**: [https://github.com/RoanBrand/espix](https://github.com/RoanBrand/espix)

Espix 是一款专为邮票大小的微控制器 ESP32 设计的类 Unix 操作系统，支持真实的 Shell、多进程、桌面环境及运行 Linux 软件。它适配 ESP32-S3、S31 和 P4 等芯片，提供 WiFi、以太网、USB、蓝牙音频及文件共享等功能。用户可通过 VNC 查看器使用桌面，利用 SSH 远程连接，或通过 Tailscale 和 WireGuard 实现安全访问。该系统基于 ESP-IDF 和 FreeRTOS 构建，兼容 C、Python 和 Go 语言编写的程序，为小型物联网和边缘计算设备提供了强大而灵活的解决方案。

---

## 73. 英国外交部建议避免前往伊朗并撤离外交官

**原文标题**: FCDO advises against all travel to Iran; diplomats withdrawn

**原文链接**: [https://www.gov.uk/foreign-travel-advice/iran](https://www.gov.uk/foreign-travel-advice/iran)

英国外交、联邦和发展事务部（FCDO）发布全境旅行警告，建议避免前往伊朗，并基于安全形势临时
撤离了英国驻伊朗外交人员，大使馆目前转为远程运作。英国及英伊双重国籍人员在伊朗面临极高的被捕、审讯和拘留风险。中东地区局势极难预测，伊朗及其它各方已发生多起袭击事件。FCDO提醒身处中东及伊朗的英国公民做好航班取消、领空关闭及通信中断的准备。若违背建议前往伊朗，旅行保险可能会失效，且英国政府在当地提供领事协助的能力将极其有限。

---

## 74. 英国高铁2号线完工前人类将再次登月

**原文标题**: Humans will walk on the Moon again before HS2 is finished

**原文链接**: [https://keithbradnam.com/posts/humans-will-walk-on-the-moon-again-before-hs2-is-finished](https://keithbradnam.com/posts/humans-will-walk-on-the-moon-again-before-hs2-is-finished)

本文对比了英国高速铁路2号线（HS2）与阿波罗登月计划的成本和工期。2013年启动的HS2项目历经多次预算暴涨与工期延误，原定2026年通车的目标已无法实现，预计要到2036至2043年才能完工，且二期计划已被取消，最高时速也有所下调。相比之下，成本更低的美国阿尔忒弥斯登月计划预计将在2028年前实现人类再次登月，这意味着人类重返月球的速度将比英国建成这条高铁还要快。

---

## 75. Anthropic承认“无意中”将聊天和位置数据发送给第三方

**原文标题**: Anthropic says it 'unintentionally' sent chat and location data to a third party

**原文链接**: [https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)

人工智能公司Anthropic承认，其Claude应用在长达两年的时间里，“无意中”将用户的聊天标题、项目和构件标题以及位置数据发送给了第三方欺诈防范平台Sift。此次数据泄露影响了2024年6月至2026年12月期间所有套餐的用户。Anthropic表示Sift并不需要这些数据，目前正与Sift合作删除所有相关信息，Sift也保证未将这些数据用于模型训练。Anthropic首席技术官拉胡尔·帕蒂尔（Rahul Patil）对此致歉，并表示公司将发布新的隐私原则，全面审查供应商关系及数据收集实践。

---

## 76. 37signals客户账户信息泄露事件回顾

**原文标题**: We exposed customer account details on December 30

**原文链接**: [https://37signals.com/notice/2026-12-30/post-mortem](https://37signals.com/notice/2026-12-30/post-mortem)

12月30日，由于一年前在公开代码中遗留了内部密钥，37signals计费系统的75,868个客户账户信息遭到外部人员读取。泄露内容包括账户及所有者基本信息、账单及部分银行卡信息，但不包含密码和完整卡号。官方承认这是由于一系列人为疏漏导致，并已向全球多个数据保护机构及FBI报告。目前，漏洞已被修复，密钥权限受限，相关违规访问已被监控，公司正着手清理旧账户数据并强化安全自动化检测。

---

## 77. Claude桌面端向第三方发送明文聊天标题证据

**原文标题**: Claude Sift Beacon Evidence

**原文链接**: [https://github.com/DavidBellamy/claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence)

本文提供了macOS版Claude桌面端缓存文件的原始证据，表明其通过CNAME隐蔽
技术将第三方欺诈追踪机构Sift Science加载至s-cdn.anthropic.com。分析显示，Sift的默认页面浏览信标接收到了明文的私人对话标题（包含个人健康查询）、账户UUID、聊天URL以及约75个硬件与浏览器指纹参数。虽然消息正文未被发送，但这些原始缓存文件、脚本及本地验证方法证实了用户隐私数据被传输给第三方处理器的具体情况。

---

## 78. 金缮的快乐：物品修复带来的满足感与韧性

**原文标题**: The Joy of Kintsugi

**原文链接**: [https://www.autodidacts.io/the-joy-of-kintsugi/](https://www.autodidacts.io/the-joy-of-kintsugi/)

文章通过探讨“金缮”的概念，分享了作者亲手修复各种损坏物品的有趣经历，包括修补旧笔记本电脑、改造键盘快捷键、拼接耳机、组装电子书阅读器、加固网线适配器以及缝补睡袋等。作者认为，与其直接丢弃和更换损坏的物品，不如亲手进行修复。这不仅更省钱、减少浪费，还能让物品变得比出厂时更坚固实用。更重要的是，这种靠双手对抗计划性废弃的修复过程，能给人带来巨大的满足感和快乐。

---

## 79. 约翰·罗梅罗谈职业生涯、游戏开发、商业与生活

**原文标题**: John Romero on Career, Game Development, Business, and Life

**原文链接**: [https://www.youtube.com/watch?v=1O7fLqVUtGc](https://www.youtube.com/watch?v=1O7fLqVUtGc)

本文是一篇关于游戏行业传奇人物约翰·罗梅罗的访谈或相关视频的内容概述，主要探讨了他在游戏开发领域的丰富职业生涯、商业运作经验以及对人生的深刻感悟。文章涉及游戏创作的心路历程、行业发展及个人成长等核心要点。

---

## 80. 阅读克 Kierkegaard 然后冲掉

**原文标题**: "Read Kierkegaard. And Flush."

**原文链接**: [https://oldster.substack.com/p/read-kierkegaard-and-flush](https://oldster.substack.com/p/read-kierkegaard-and-flush)

这篇文章探讨了作者在马桶上阅读丹麦哲学家索伦·克尔凯郭尔（Søren Kierkegaard）著作的独特体验。作者将这位以探讨存在主义、焦虑和宗教信仰深奥哲学闻名的思想家的文字，与日常的私密如厕行为结合起来，展现了一种幽默且接地气的哲学思考方式。文章通过这种反差，思考了高深哲学如何在生活的最低谷或最平凡的时刻与我们相遇，赋予日常生活以荒诞而深刻的意义。

---

## 81. ChatGPT桌面端在关闭隐私设置时仍上传本地代码

**原文标题**: ChatGPT Desktop uploads local code with training and analytics off

**原文链接**: [https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)

研究发现，当用户在ChatGPT桌面端关闭所有模型训练权限并禁用本地遥测后，应用仍会在每次对话时，通过独立的Electron前端静默上传多达1MiB的明文本地代码库差异。该机制会忽略账户级隐私设置，将未提交的代码更改及未被忽略的本地文件发送至OpenAI分析端点，对免费版、Plus版、Pro版及非零数据保留的团队版用户造成隐私风险。

---

## 82. 新一代互斥锁futex：PING futex的探索

**原文标题**: A new generation of futexes

**原文链接**: [https://lwn.net/Articles/1102988/](https://lwn.net/Articles/1102988/)

文章介绍了Linux内核中futex（快速用户空间互斥锁）面临的性能瓶颈与优先级反转问题。为兼顾高吞吐量与避免优先级反转，开发者Suleiman Souhlal提出了第三代futex类——"futex PING"（优先级继承下一代）。该机制通过允许锁被“窃取”（stealing）以提高性能和缓存命中率，同时引入代理执行（proxy execution）代替优先级继承来解决优先级反转。尽管这一新设计展现出良好的性能前景，但由于内核维护者的反对以及实现上的复杂性，其最终合并仍面临不少挑战。

---

## 83. 针对GrapheneOS的Play Integrity API绕过工具Duplicity

**原文标题**: Play Integrity API bypass for GrapheneOS

**原文链接**: [https://github.com/vytskalt/Duplicity](https://github.com/vytskalt/Duplicity)

Duplicity是一款针对GrapheneOS等未认证AOSP操作系统的Play Integrity API绕过工具。它无需泄露密钥或修改系统，通过将完整性请求转发至一台已解锁且获取root权限的原厂系统真机，实现无法被谷歌检测的令牌生成。项目包含服务端、客户端应用及补丁，旨在揭示Play Integrity的局限性。使用时需配置专属真机并配合Morphe补丁重定向请求。

---

## 84. 性能提示词：AI驱动的性能工程新时代

**原文标题**: Performance Prompts

**原文链接**: [https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html)

文章指出性能工程已进入第三个时代——AI提示词、技能与代理时代。作者分享了实际生产环境中使用的优化提示词，展示了AI如何将原本数周的分析与修复工作缩短至数分钟，使工程师能够像“速通”一样高效处理性能缺陷。随着开发者交付更多代码，自动化系统能够实现24小时不间断检测与修复，让软件具备“自我修复”能力。同时，作者强调AI分析器虽然表现聪明，但必须建立机制进行“打分”和效果评估，以确保其准确性与全面性。

---

## 85. 当丹尼斯·霍珀得知父亲假死充当二战间谍

**原文标题**: When Dennis Hopper learned his father faked his death to spy in WWII

**原文链接**: [https://faroutmagazine.co.uk/day-dennis-hopper-found-out-his-father-faked-his-death/](https://faroutmagazine.co.uk/day-dennis-hopper-found-out-his-father-faked-his-death/)

丹尼斯·霍珀一生放荡不羁，极具叛逆精神。二战期间，九岁的他被母亲告知父亲在军火爆炸中身亡。然而几年后，他的父亲杰伊·霍珀神秘回家，原来其并未牺牲，而是加入了战略情报局（OSS）在日本从事间谍活动。为了掩护身份，家人连年幼的霍珀也一同欺骗。这个巨大的谎言彻底颠覆了他对权威和生活的认知，让他变得极度不信任他人，并极大地塑造了他日后反叛、无所畏惧的性格和艺术风格。

---

## 86. 一个小

**原文标题**: A modest proposal: Leave the AI out of email

**原文链接**: [https://sixcolors.com/post/2027/01/a-modest-proposal-leave-the-ai-out-of-email/](https://sixcolors.com/post/2027/01/a-modest-proposal-leave-the-ai-out-of-email/)

作者菲利普·迈克尔斯在文中表达了2027年的一个直接愿望：再也不想收到由人工智能撰写的电子邮件。文章指出，尽管AI在处理重复性任务时有一定价值，但撰写给人类的邮件不应交给算法。AI生成的邮件往往千篇一律、缺乏诚意，不仅质量不高，更折射出对收件人时间的极不尊重。作者认为，过度依赖AI处理生活和交流细节，是将人类互动视为麻烦。他呼吁大家回归真诚，即使写得笨拙，也应亲自完成邮件，以此保留人性的温度。

---

## 87. Nopilot：禁用 GitHub Copilot 的未授权代码审查

**原文标题**: Nopilot: Disabling Nonconsensual Code Reviews from GitHub Copilot

**原文链接**: [https://soatok.blog/2027/01/01/nopilot-disabling-nonconsensual-code-reviews-from-github-copilot/](https://soatok.blog/2027/01/01/nopilot-disabling-nonconsensual-code-reviews-from-github-copilot/)

作者批评科技公司违背用户意愿强制推行 AI 功能。在未主动启用且找不到关闭选项的情况下，作者的仓库遭到了 GitHub Copilot 的自动代码审查。为此，作者开发了 Nopilot——一个简单的 GitHub Action 工具，能够在 Copilot 触发代码审查时，自动标记失败或关闭拉取请求。作者建议定期更新该工具，并表示不会将其上架到 GitHub Actions 市场以避免服务条款风险。

---

## 88. 端到端加密并非全部：Signal与WhatsApp的安全隐患

**原文标题**: End-to-End Encryption Is Not the End of the Story: Signal, WhatsApp [video]

**原文链接**: [https://media.ccc.de/v/40c3-2718-end-to-end-encryption-is-not-the-end-of-the-story-security-and-privacy-issues-in-signal-whatsapp-co](https://media.ccc.de/v/40c3-2718-end-to-end-encryption-is-not-the-end-of-the-story-security-and-privacy-issues-in-signal-whatsapp-co)

数亿人信赖如Signal和WhatsApp等即时通讯软件的端到端加密（E2EE）功能，但它无法解决所有安全与隐私问题。研究表明，E2EE无法覆盖多个盲点：攻击者可通过手机号静默Ping用户，泄露在线状态与设备信息；能以极高效率枚举平台账号；还会破坏群聊记录的一致性，使恶意成员向不同人展示不同对话内容以规避审核或操纵投票。该问题普遍存在于Signal、WhatsApp、iMessage和Threema等主流软件中。

---

## 89. 苹果电脑上的“足够好”本地大模型推理

**原文标题**: "Good Enough" Local Inference on Mac

**原文链接**: [https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/](https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/)

无法访问文章链接。

---

## 90. 250亿美元的特征向量（2006）

**原文标题**: The $25B Eigenvector (2006) [pdf]

**原文链接**: [https://www.rose-hulman.edu/~bryan/googleFinalVersionFixed.pdf](https://www.rose-hulman.edu/~bryan/googleFinalVersionFixed.pdf)

这篇文章是一份关于2006年探讨搜索引擎排名算法及其背后数学原理的PDF文档。核心内容围绕特征向量（Eigenvector）在互联网网页价值评估中的应用展开，特别是谷歌 PageRank 算法如何通过矩阵运算和特征向量计算来为网页赋权，估算出其高达250亿美元的巨大商业价值与数学本质。

---

## 91. 一个包含9,502种编程语言的自复制循环程序

**原文标题**: 9,502 programming languages in one self-reproducing loop

**原文链接**: [https://ghuntley.com/quine/](https://ghuntley.com/quine/)

本文介绍了一项打破世界纪录的编程艺术项目“Blood Ouroboros”。该项目将9,502种不同的编程语言串联成一个巨大的自复制循环（quine relay），文件大小达13.29 MiB，运行于WebAssembly沙盒中。作者利用大语言模型（LLM）智能体，在严格的规则下从各大代码库和目录中收集并筛选了这些语言，成功让AI编写、调试并打通了所有语言的代码。这证明了现代大语言模型已经具备编写世界上所有公开编程语言的能力，语法不再是瓶颈。

---

## 92. 在 Macintosh Plus 上运行 TinyGo

**原文标题**: TinyGo on a Macintosh Plus

**原文链接**: [https://dave.cheney.net/tinygo-m68k/](https://dave.cheney.net/tinygo-m68k/)

本文介绍了如何在没有 Mac OS 的情况下，让 TinyGo 编写的 Go 程序直接从 800K 软盘在 Macintosh Plus 电脑上运行。文章列举了多个可以直接在浏览器中体验的示例程序，包括“Hello”文本计数器、“自检”程序、生命游戏、曼德勃罗集、核心大战、QuickDraw 图形绘制以及窗口和菜单交互等，展示了 TinyGo 在复古硬件上的强大功能。

---

## 93. Fil-C 的衍生版本与分支

**原文标题**: Fil-C Forks

**原文链接**: [https://fil-c.org/forks](https://fil-c.org/forks)

Fil-C 是一个集语言、运行时、编译器和生态系统于一体的项目。本文介绍了 Fil-C 的多个知名衍生分支：由 Mikael Brockman 维护的 NixOS 发行版 Filnix（包含 nanofil、FTLC 等技术及运行时增强）、Jonas Borchelt 维护的跟进最新 LLVM/clang 的未官方发行版 filc-patches，以及由 D. J. Bernstein 维护的适配 Debian 13 的 Filian。这些分支展示了社区对 C 和 C++ 内存安全的不同探索与实践。

---

## 94. 抗蛀牙之吻带来死菌牙膏

**原文标题**: Cavity-fighting kisses inspire a toothpaste made with dead bacteria

**原文链接**: [https://english.elpais.com/science-tech/2026-12-29/a-womans-cavity-fighting-kisses-inspire-a-toothpaste-made-with-dead-bacteria.html](https://english.elpais.com/science-tech/2026-12-29/a-womans-cavity-fighting-kisses-inspire-a-toothpaste-made-with-dead-bacteria.html)

西班牙微生物学家 Álex Mira 因受同事“抗蛀牙之吻”启发，于2014年发现了一种名为“齿萨尼链球菌”的新细菌，它能抑制并杀死导致蛀牙的有害细菌。目前，含有这种经加热灭活细菌的新型牙膏已在美国、日本及欧洲多国上市。尽管独立研究指出仍需进行长期试验来证实其防蛀效果，且该菌曾引发对免疫受损患者潜在感染风险的担忧，但由于细菌已被灭活且产品通过审核，专家认为其安全性有保障。该成果不仅是公共研究转化的典范，未来团队还将深入研究口腔细菌对癌症、大脑功能及心血管健康的影响。

---

## 95. 20世纪50年代电视：6个频道与实时串流

**原文标题**: 1950s television – 6 channels, live streaming

**原文链接**: [https://1950stelevision.com/](https://1950stelevision.com/)

本文介绍了一个模拟20世纪50年代电视观看体验的平台。用户可以打开或关闭电视，通过共享时钟收看12个VHF频道的实时连续广播，或在右侧页面随意选择频道直接收看。平台还提供全屏观看功能，所有节目均来源于经过验证的50年代公共领域档案。

---

## 96. 克劳德·香农：杂耍的科学方面 (1993)

**原文标题**: Claude Shannon: Scientific Aspects of Juggling (1993) [pdf]

**原文链接**: [https://www.jonglage.net/theorie/notation/siteswap-avancee/refs/Claude%20Shannon%20-%20Scientific%20Aspects%20of%20Juggling.pdf](https://www.jonglage.net/theorie/notation/siteswap-avancee/refs/Claude%20Shannon%20-%20Scientific%20Aspects%20of%20Juggling.pdf)

本文探讨了信息论之父克劳德·香农对杂耍这一传统技艺的科学研究与数学分析。通过对抛接动作的物理原理、节奏规律及机械化建模，香农揭示了杂耍背后严谨的数学规律和运演逻辑。文章展示了这位杰出科学家如何将卓越的数学思维应用于看似纯属娱乐的杂耍活动中，体现了科学与艺术的跨界融合。

---

## 97. Grok与Cursor默认收集本地模型提示词并用于模型训练

**原文标题**: Grok/Cursor collects prompts sent to local models. Can train on them by default

**原文链接**: [https://awfulaitools.com/blog2](https://awfulaitools.com/blog2)

最新版Grok和Cursor的CLI及IDE会转发本地推理提示词，Cursor还会将图片发送至其服务器以生成聊天标题。默认情况下，这些数据可用于模型训练，且用户在Cursor中无法通过常规设置完全关闭数据发送。即便使用本地模型、关闭遥测功能或禁用相关设置，相关数据仍会被传输至服务器。文章指出，避免数据被收集和训练的最简单方法就是不使用其产品。

---

## 98. 修改一个词让AI检测器判定大反转

**原文标题**: Changing one word flips AI detector Pangram's verdict from 100% AI to human

**原文链接**: [https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/](https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/)

被称为可靠的AI文本检测器Pangram在测试中暴露出严重缺陷。测试显示，仅将帖子中的“Claude”替换
为“Chrome”，其判定结果就会从100%由AI生成变为100%由人类创作，而换成“ChatGPT”则再次被判定为AI生成。此外，替换诸如“fingerprinting”等词汇甚至删除一个逗号也能改变判定结果。Anthropic公司员工阿迪·奥斯马尼的亲笔致歉信也曾被该工具误判为100%由AI生成并遭到公众质疑。这表明Pangram等AI检测工具并不成熟，其判定结果在学术和法律等严肃场景中缺乏权重。

---

## 99. Show HN: PhotoBomb3D - 打印任意图片并折叠成立体立方体

**原文标题**: Show HN: PhotoBomb3D – Print any image and fold it into a 3D cube

**原文链接**: [https://henrygetz.github.io/PhotoBomb3D/](https://henrygetz.github.io/PhotoBomb3D/)

PhotoBomb3D 是一个新项目，允许用户将任意图像打印并折叠成一个三维立方体。该项目通过巧妙的展开图设计，让平面照片转化为立体的物理展示形式，为照片打印和手工艺制作带来了全新的趣味体验。

---

## 100. Show HN: Uncraq – 用AI在浏览器中修复画作裂纹

**原文标题**: Show HN: Uncraq – Put Humpty Dumpty back together with AI in the browser

**原文链接**: [https://omalled.com/projects/apps/uncraq/](https://omalled.com/projects/apps/uncraq/)

Uncraq 是一款可在浏览器中运行的小型机器学习模型，用于数字修复古代画作的龟裂纹（Craquelure），同时保留画作的精细细节。作者通过微调 NAFNet 模型，并巧妙利用从旧画中提取裂纹、叠加到无裂纹画作上的方式构建训练数据。相比 OpenAI 的大模型和基础 NAFNet，Uncraq 在去除裂纹的同时能更好地保护笔触和刺绣等细节。项目使用 ONNX Runtime Web，在浏览器端完成处理。

---

