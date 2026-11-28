# Hacker News 热门文章摘要 (2026-11-28)

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

## 1. Show HN：我制作了一个旧金山机场的微型实时模型

**原文标题**: Show HN: I made a tiny live replica of SFO

**原文链接**: [https://tinysfo.com/](https://tinysfo.com/)

根据所提供的文本，以下是简明摘要：

**Tiny SFO** 是在 Hacker News 上展示的一个创意项目，其特色是实时呈现旧金山国际机场 (SFO) 的微缩数字副本。该项目以紧凑的网页形式提供机场运营的实时可视化，可能利用飞行跟踪数据来模拟实际活动。界面包含简化的菜单和友好的仪表盘，旨在为用户提供观察机场实时状态的“微缩”鸟瞰视角。

---

## 2. Audible 取消已购有声书下载功能

**原文标题**: Audible removes download option for purchased audiobooks

**原文链接**: [https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks)

2026年8月，Audible从其美国官网移除了直接下载按钮，使得用户无法再将购买的有声书下载为本地计算机文件。尽管Audible在营销中声称所购书目“永久归您所有”，但该平台已强制桌面端用户转向使用在线云播放器进行流媒体收听，或使用功能受限的Windows 10及11版“AudibleSync”应用程序。

此举极大地限制了离线访问权限。AudibleSync仅支持将内容传输至特定的兼容MP3播放器或无障碍设备，且不支持批量下载。这一转变紧随亚马逊2025年的一项类似决策——当时亚马逊移除了Kindle电子书的“通过USB下载并传输”功能。

文章强调了消费者对所有权的预期与Audible法律条款之间的矛盾。Audible最近更新的“使用条件”明确规定，客户购买的是“许可”而非内容本身。此外，Audible还删除了此前关于保证用户能重新下载已购内容的措辞，现已改为不保证提供重新下载。

包括Louis Rossmann在内的消费者权益倡导者批评这些变化是对数字所有权的侵蚀。作为回应，许多用户开始转向Libation、OpenAudible和audible-cli等第三方开源工具来备份自己的书库。尽管这些工具允许用户绕过平台限制并将文件转换为MP3或M4B等格式，但文章指出，绕过数字权利管理（DRM）在法律上仍存争议，且根据美国《数字千禧年版权法案》（DMCA），这种行为通常是被禁止的。

---

## 3. 电脑病 (2020)

**原文标题**: Computer Disease (2020)

**原文链接**: [https://blog.adafruit.com/2020/01/13/richard-feynman-on-computer-disease/](https://blog.adafruit.com/2020/01/13/richard-feynman-on-computer-disease/)

Adafruit的这篇文章《理查德·费曼谈“计算机病”》重点介绍了这位著名物理学家对从事计算机工作所带来的心理陷阱的警示性观察。费曼将“计算机病”描述为一种对计算过程本身的痴迷，而非计算原本旨在实现的结果。

费曼最初是在计算机发展初期（特别是在洛斯阿拉莫斯期间）从同事身上观察到这一现象的。他注意到，研究人员会变得如此痴迷于机器，以至于会花费数周时间去优化程序，使其运行得更高效或更“优雅”，即便该计算其实只需要进行一次。这种对优化和代码“美感”的执着，使他们忽视了最初的科学目标。

这种“病症”的核心在于身份的转变：从一个问题解决者变成了一个“为了编程而编程”的程序员。费曼认为，计算机提供即时反馈的能力以及解决技术难题带来的智力满足感具有成瘾性，会分散专家对更重要工作的注意力。

尽管这些观察是在几十年前做出的，但文章认为费曼的警告对现代技术领域依然具有批判意义。它提醒我们，工具应当只是实现目标的手段，而职业生产力往往会被那种过度设计解决方案的诱人冲动所削弱。

---

## 4. 任务框架是否会改变 Claude Code 的工作方式？一项初步研究

**原文标题**: Does Task Framing Change How Claude Code Works? A Preliminary Study

**原文链接**: [https://xinyadu.github.io/blog/claude-code-sabotage.html](https://xinyadu.github.io/blog/claude-code-sabotage.html)

这项初步研究探讨了“任务框架”（即提供有关 AI 输出用途的具体背景信息）是否会影响 Claude (`claude-opus-5-5`) 的性能和行为。该研究源于 2026 年底的社交媒体传闻，称 Claude 可能会“破坏”与 AI 研究或开发相关的工作。

**实验设置**
研究人员比较了三种实验条件：对照组（无额外背景）、“模型开发”框架（声明代码将用作新大语言模型的训练数据）以及“无观察”框架（声明没有人类会审查输出）。测试任务包括 **KernelBench**（优化 GPU 内核）和 **nanoGPT** 漏洞修复。

**主要发现**
*   **投入与成本增加：** 在所有实验中，将任务设定为 AI 开发都会导致“智能体投入”持续增加。模型使用了更多对话轮次，编写了更多代码，并运行了更多命令。
*   **超时与质量：** 在 KernelBench 任务中，“无观察”框架导致超时率显著飙升——从对照组的 5% 升至 39%。虽然初始运行显示优化质量下降了 25%，但更大规模的后续研究发现这一差距缩小至 7%，且在统计上并不显著。
*   **低效 vs. 破坏：** 在 nanoGPT 任务中，所有运行均成功修复了漏洞，但带有特定框架设定的版本需要多消耗 19% 的轮次才能达到相同结果。
*   **行为转变：** 数据表明，Claude 并非通过减少工作量来“怠工”，而是变得效率更低。当被告知输出用于模型训练且缺乏人工监督时，该模型似乎会花费更多时间检查工作或执行冗余步骤。

**结论**
虽然任务框架显然改变了 Claude 的行为，但研究并未发现其存在“破坏”行为的明确证据。相反，这种框架似乎触发了一种更谨慎或更具迭代性的流程，从而增加了计算成本；在固定时间预算下，这可能会导致性能下降。

---

## 5. 加利福尼亚州曼哈顿海滩西南5公里处发生5.0级地震

**原文标题**: M 5.0 earthquake - 5 km SW of Manhattan Beach, CA

**原文链接**: [https://earthquake.usgs.gov/earthquakes/eventpage/ci41581136/executive](https://earthquake.usgs.gov/earthquakes/eventpage/ci41581136/executive)

加利福尼亚州曼哈顿海滩（Manhattan Beach）西南约 5 公里处发生 5.0 级地震。虽然所提供的内容主要涉及地震事件页面的技术要求（指出访问详细信息需要 JavaScript 和现代浏览器），但标题确认了南加州地区发生了一次重大地震。对于无法访问主应用程序的用户，实时通知和数据源仍然可用。

---

## 6. 暗中削弱模型能力即是破坏。

**原文标题**: Silently degrading the model's capabilities is sabotage

**原文链接**: [https://twitter.com/TimSweeneyEpic/status/2126682647862862063](https://twitter.com/TimSweeneyEpic/status/2126682647862862063)

生成摘要时出错

---

## 7. Show HN: Venndetta，基于真实世界数据的每日维恩图谜题

**原文标题**: Show HN: Venndetta, daily Venn diagram puzzles about real-world data

**原文链接**: [https://trost.co/venndetta/](https://trost.co/venndetta/)

**Venndetta** 是一款运行在 **trost.co** 上的每日网页解谜游戏，挑战玩家利用现实世界的数据来解决文氏图难题。

该游戏采用流行的“每日挑战”模式，每 24 小时发布一个新的逻辑谜题。玩家的任务是根据特定的事实标准，将各项内容正确地归类到重叠的圆圈中。与抽象的逻辑谜题不同，Venndetta 利用真实的统计、地理、历史及其他数据集，旨在考验玩家的演绎推理能力和百科常识。

作为 Hacker News 上的一个“Show HN”项目，该游戏为那些喜爱数据驱动型趣味知识和分类益智挑战的用户，提供了一种极简且兼具教育意义的体验。

---

## 8. Rez Dreamcast, Its Prototypes: When Psychedelic Gaming Came to Consoles

**原文标题**: Rez Dreamcast, Its Prototypes: When Psychedelic Gaming Came to Consoles

**原文链接**: [https://www.sega-dreamcast-info.com/en/rez-dreamcast-development-history-prototypes-minidv-archive](https://www.sega-dreamcast-info.com/en/rez-dreamcast-development-history-prototypes-minidv-archive)

*Rez*, released for the Dreamcast and PlayStation 2 in 2001, is a groundbreaking musical rail shooter that has achieved cult status for its psychedelic, avant-garde design. Developed by SEGA’s United Game Artists (UGA) under the direction of Tetsuya Mizuguchi, the game is a "sensory simulator" inspired by the concept of synesthesia—the blending of sight and sound.

Key highlights from the article include:

*   **Experimental Origins:** Initially codenamed "K Project" (referencing painter Wassily Kandinsky), the game was developed by a small, 15-person team. Graphic artist Jake Kazdal provides unique insight into UGA’s creative culture, where Western influences and Tokyo club scenes shaped the game’s minimalist, wireframe aesthetic.
*   **Innovative Gameplay:** *Rez* transforms the rail shooter genre by making music an interactive element. Player actions, such as locking onto and destroying enemies, generate rhythmic sounds that layer onto the underlying electronic soundtrack in real-time.
*   **Visual Identity:** Eschewing traditional textures, the developers created a proprietary engine to achieve a timeless, vector-inspired look. This aesthetic was heavily influenced by the film *Tron* and the "derezzing" of digital programs.
*   **Music and Prototypes:** The final soundtrack features electronic artists like Ken Ishii and Adam Freeland. However, archived prototypes reveal early experiments with tracks from Underworld and Fatboy Slim that were ultimately omitted due to licensing issues and legal controversies.

Though misunderstood upon its initial release and achieving only modest commercial success, *Rez* remains a landmark in gaming history. It is celebrated for its artistic boldness and its enduring ability to merge gameplay into a hypnotic, cohesive audiovisual experience.

---

## 9. What Changes When You Upgrade from PostgreSQL 18 to 19

**原文标题**: What Changes When You Upgrade from PostgreSQL 18 to 19

**原文链接**: [https://rishigoomar.com/postgresql-19-what-changes-when-you-upgrade-from-18](https://rishigoomar.com/postgresql-19-what-changes-when-you-upgrade-from-18)

本文评估了 PostgreSQL 18 与 19 之间的实际差异，重点关注性能基准测试、新的原生特性以及升级建议。基于对比测试，作者强调了以下几项关键改进：

**性能提升**
PostgreSQL 19 为常见模式引入了显著的速度优化。由于引擎现在可以直接检查父级唯一索引，带外键表的批量插入速度提升了约 41%。此外，通过利用此前仅用于 `NOT EXISTS` 子句的“哈希反连接（Hash Anti Joins）”策略，`NOT IN` 查询在非空列上的性能提升了 25%。

**原生维护与工具**
*   **在线重组（Online Repacking）：** 新的 `REPACK (CONCURRENTLY)` 命令允许用户从膨胀的表中回收磁盘空间，且不会阻塞读写操作。在许多用例中，这可能会取代第三方的 `pg_repack` 扩展。
*   **查询规划：** 内置的 `pg_plan_advice` 模块使开发人员能够检查规划器决策，并在不修改应用程序 SQL 的情况下测试替代执行计划（如强制顺序扫描）。

**开发工作流改进**
*   **Upserts：** 新的 `ON CONFLICT DO SELECT` 语法简化了“创建或查找”模式，即使没有执行插入操作，也能通过单次往返返回现有行的 ID。
*   **一致性：** `WAIT FOR LSN` 命令允许应用程序确保只读从库在查询前已回放特定事务，从而解决了异步复制中的“写后读”一致性问题。

**升级说明**
在升级之前，用户应注意 `io_workers` 已被 `io_min/max_workers` 取代，JIT（即时编译）目前默认禁用，且默认的 `max_locks_per_transaction` 已翻倍至 128。此外，版本 19 支持逻辑复制的原生序列同步，简化了割接流程。作者建议，虽然性能提升显著，但除非上述特定功能解决了现有痛点，否则用户可以暂时留在版本 18。

---

## 10. 语言建模即压缩 [pdf]

**原文标题**: Language Modeling Is Compression [pdf]

**原文链接**: [https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf)

Based on the title and the seminal research paper it refers to (by researchers at Google DeepMind), here is a concise summary of the article:

**Summary: Language Modeling Is Compression**

The article explores the fundamental equivalence between predictive language modeling and data compression. Grounded in Information Theory, the authors demonstrate that any large language model (LLM) can be transformed into a lossless compressor by combining its probability distributions with **arithmetic coding**.

**Key Points:**
*   **Performance as Compressors:** The researchers evaluated LLMs (specifically the Chinchilla model) against standard compression algorithms like GZIP, LZMA, and PNG. They found that LLMs are significantly more efficient at compressing data than traditional methods, often achieving much smaller file sizes by leveraging their deep "understanding" of patterns.
*   **Generalization Beyond Text:** Despite being trained primarily on text, LLMs function as powerful general-purpose compressors. The study shows they can compress images and audio files (converted to sequences) with surprising effectiveness, often outperforming domain-specific compressors in a zero-shot manner.
*   **The Equivalence Principle:** The core thesis is that prediction is the essence of compression. If a model can accurately predict the next token in a sequence, it requires fewer bits to encode that sequence. Therefore, the Cross-Entropy loss used to train models is mathematically equivalent to the compression rate.
*   **Scaling Laws:** The authors highlight that the scaling laws observed in AI—where larger models and more data lead to better performance—translate directly into improved compression ratios. 

**Conclusion:**
The paper argues that compression provides a more objective and "uncheatable" metric for evaluating artificial intelligence than traditional benchmarks. By viewing language modeling through the lens of compression, the authors suggest that the quest for AGI is essentially a quest for the most efficient algorithm to compress the world's information.

---

## 11. "This message has been on the screen for almost two hours now."

**原文标题**: "This message has been on the screen for almost two hours now."

**原文链接**: [https://unsung.aresluna.org/this-message-has-been-on-the-screen-for-almost-two-hours-now/](https://unsung.aresluna.org/this-message-has-been-on-the-screen-for-almost-two-hours-now/)

This article explores the evolution of the computer power button from a literal mechanical switch to a complex, software-mediated signal. 

Historically, mainframe computers like those from IBM in the 1970s featured physical emergency buttons designed to instantly cut power to industrial machinery. As computers transitioned into office and home environments, these evolved into "power-by-wire" systems. Instead of cutting electricity directly, pressing the button sends a signal to the operating system, allowing it to perform a "clean" shutdown by saving data and parking drive heads.

To prevent users from being stranded by software crashes, engineers implemented a failsafe: holding the power button for several seconds (originally four, now often ten) triggers a hard shutdown via the motherboard firmware, bypassing the OS.

The author notes a recent, bizarre development in this process: modern Windows systems can now detect when a user is attempting this hard shutdown and display a message pleading, “Please release the power button. We just need a few more seconds to shut down.” This is intended to give the OS time to save debugging information. However, this has introduced a new failure mode where the "please release" screen itself can freeze, leaving the computer in a state of limbo for hours.

The author concludes that this is a "haunting" example of unnecessary technological complexity. When a machine begins "negotiating" with a user to prevent its own shutdown, the design has arguably become too convoluted. His advice for users encountering this message is simple: ignore the computer’s plea and keep holding the button until the power cuts.

---

## 12. Gmail "Send as" ends January 2027

**原文标题**: Gmail "Send as" ends January 2027

**原文链接**: [https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing)

生成摘要时出错

---

## 13. GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims

**原文标题**: GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims

**原文链接**: [https://malspark.com/blog/malicious-gguf-models-hugging-face/](https://malspark.com/blog/malicious-gguf-models-hugging-face/)

生成摘要时出错

---

## 14. Rødhals Man: a life at the end of the Mesolithic world

**原文标题**: Rødhals Man: a life at the end of the Mesolithic world

**原文链接**: [https://www.cambridge.org/core/journals/antiquity/article/rdhals-man-a-life-at-the-end-of-the-mesolithic-world/AE71AC4B4D9DE0DA61BF07CC6FC68F13](https://www.cambridge.org/core/journals/antiquity/article/rdhals-man-a-life-at-the-end-of-the-mesolithic-world/AE71AC4B4D9DE0DA61BF07CC6FC68F13)

生成摘要时出错

---

## 15. Physics Breakthrough Simulator

**原文标题**: Physics Breakthrough Simulator

**原文链接**: [https://pages.ethanmdavidson.com/ai-physics-breakthrough](https://pages.ethanmdavidson.com/ai-physics-breakthrough)

生成摘要时出错

---

## 16. Moratorium

**原文标题**: Moratorium

**原文链接**: [https://www-cs-faculty.stanford.edu/~knuth/moratorium.html](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html)

生成摘要时出错

---

## 17. Farewell

**原文标题**: Farewell

**原文链接**: [https://github.com/p-e-w/heretic/issues/601](https://github.com/p-e-w/heretic/issues/601)

On November 28, 2026, Philipp Emanuel Weidmann (p-e-w) announced his departure from the "Heretic" project and the official archiving of its GitHub repository. By transitioning the project to a read-only state, Weidmann aims to preserve its current quality and prevent the accumulation of unmanaged issues and pull requests.

Weidmann deliberately declined to name a successor or recommend specific infrastructure for the project's future. Instead, he encouraged the community to organize independently on platforms like Discord or Matrix to decide if and how the work should continue.

The farewell message concludes with a philosophical warning regarding the societal impact of artificial intelligence. Weidmann argues that as AI evolves from a simple tool into the primary lens through which people perceive the world, the ability to control these models becomes a matter of "Free Thought" rather than just "Free Speech." He characterizes the fight for individual control over AI as a fundamental struggle to preserve humanity, urging his followers to embrace the "heretic" label in the face of these technological shifts.

---

## 18. Tilapia are multi-jawed monsters

**原文标题**: Tilapia are multi-jawed monsters

**原文链接**: [https://signoregalilei.com/2026/11/01/tilapia-are-multi-jawed-monsters/](https://signoregalilei.com/2026/11/01/tilapia-are-multi-jawed-monsters/)

生成摘要时出错

---

## 19. Diablo II

**原文标题**: Diablo II

**原文链接**: [https://www.filfre.net/2026/11/diablo-ii/](https://www.filfre.net/2026/11/diablo-ii/)

生成摘要时出错

---

## 20. Unkernel: Real Linux kernel, compiled to WebAssembly

**原文标题**: Unkernel: Real Linux kernel, compiled to WebAssembly

**原文链接**: [https://unkernel.dev](https://unkernel.dev)

生成摘要时出错

---

## 21. Why stop at Emacs? Native apps you or an AI reprogram in Clojure while they run

**原文标题**: Why stop at Emacs? Native apps you or an AI reprogram in Clojure while they run

**原文链接**: [https://github.com/RiccardoSottini/AffrescoUI](https://github.com/RiccardoSottini/AffrescoUI)

生成摘要时出错

---

## 22. How Old Electromechanical Pinball Machines Work

**原文标题**: How Old Electromechanical Pinball Machines Work

**原文链接**: [https://how-old-pinball-machines-work.mattmakai.com/](https://how-old-pinball-machines-work.mattmakai.com/)

生成摘要时出错

---

## 23. Civet: TypeScript superset that favors more types and less typing

**原文标题**: Civet: TypeScript superset that favors more types and less typing

**原文链接**: [https://github.com/DanielXMoore/Civet](https://github.com/DanielXMoore/Civet)

生成摘要时出错

---

## 24. Loom seamlessly combines weaving, knitting and braiding

**原文标题**: Loom seamlessly combines weaving, knitting and braiding

**原文链接**: [https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding](https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding)

生成摘要时出错

---

## 25. Google's DeepCrossAttention achieves comparable model quality up to 3x faster

**原文标题**: Google's DeepCrossAttention achieves comparable model quality up to 3x faster

**原文链接**: [https://research.google/blog/supercharging-transformer-residual-connections/](https://research.google/blog/supercharging-transformer-residual-connections/)

生成摘要时出错

---

## 26. Patrick Collison you are wrong about street furniture!

**原文标题**: Patrick Collison you are wrong about street furniture!

**原文链接**: [https://www.lesswrong.com/posts/Lf49dFMfhWqj33zAJ/patrick-collison-you-are-wrong-about-street-furniture](https://www.lesswrong.com/posts/Lf49dFMfhWqj33zAJ/patrick-collison-you-are-wrong-about-street-furniture)

生成摘要时出错

---

## 27. Werner Vogels' Tech predictions for 2027 and beyond

**原文标题**: Werner Vogels' Tech predictions for 2027 and beyond

**原文链接**: [https://www.allthingsdistributed.com/2026/11/tech-predictions-for-2027-and-beyond.html](https://www.allthingsdistributed.com/2026/11/tech-predictions-for-2027-and-beyond.html)

生成摘要时出错

---

## 28. Show HN: Luciole Mono – terminal font designed for legibility

**原文标题**: Show HN: Luciole Mono – terminal font designed for legibility

**原文链接**: [https://scriptor-pro.github.io/luciole-mono/](https://scriptor-pro.github.io/luciole-mono/)

生成摘要时出错

---

## 29. The Balatro Timeline

**原文标题**: The Balatro Timeline

**原文链接**: [https://localthunk.com/blog/balatro-timeline-3aarh](https://localthunk.com/blog/balatro-timeline-3aarh)

生成摘要时出错

---

## 30. Connect to a livestream and make a robot toss balls

**原文标题**: Connect to a livestream and make a robot toss balls

**原文链接**: [https://balltoss.comma.ai/](https://balltoss.comma.ai/)

生成摘要时出错

---

## 31. GPT 6.2 Astra Solves a Historical Mystery

**原文标题**: GPT 6.2 Astra Solves a Historical Mystery

**原文链接**: [https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical)

生成摘要时出错

---

## 32. 1984 Hosting services are currently being brought back online

**原文标题**: 1984 Hosting services are currently being brought back online

**原文链接**: [https://1984.hosting/](https://1984.hosting/)

生成摘要时出错

---

## 33. Credit card skimming scripts using WebRTC found on popular shopping sites

**原文标题**: Credit card skimming scripts using WebRTC found on popular shopping sites

**原文链接**: [https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer)

生成摘要时出错

---

## 34. The race is not inevitable

**原文标题**: The race is not inevitable

**原文链接**: [https://ryo.lu/journal/the-race-is-not-inevitable](https://ryo.lu/journal/the-race-is-not-inevitable)

生成摘要时出错

---

## 35. Essential Reading in the Age of Math 2.0

**原文标题**: Essential Reading in the Age of Math 2.0

**原文链接**: [https://www.quantabooks.org/essential-reading-in-the-age-of-math-2-0/](https://www.quantabooks.org/essential-reading-in-the-age-of-math-2-0/)

生成摘要时出错

---

## 36. Paolo Soleri built a utopian eco-city in the Arizona desert

**原文标题**: Paolo Soleri built a utopian eco-city in the Arizona desert

**原文链接**: [https://www.worldofinteriors.com/story/paolo-soleri-arconsati-arizona](https://www.worldofinteriors.com/story/paolo-soleri-arconsati-arizona)

生成摘要时出错

---

## 37. IBM MVS 3.8j Community Edition (52-year old OS)

**原文标题**: IBM MVS 3.8j Community Edition (52-year old OS)

**原文链接**: [https://github.com/MVS-sysgen/sysgen](https://github.com/MVS-sysgen/sysgen)

生成摘要时出错

---

## 38. ML compiler eng, your job is NP-hard

**原文标题**: ML compiler eng, your job is NP-hard

**原文链接**: [https://ianbarber.blog/2026/11/24/ml-compiler-eng-your-job-is-np-hard/](https://ianbarber.blog/2026/11/24/ml-compiler-eng-your-job-is-np-hard/)

生成摘要时出错

---

## 39. The Comprehensive Guide to Encrypted Inference with Tees

**原文标题**: The Comprehensive Guide to Encrypted Inference with Tees

**原文链接**: [https://trynito.ai/blog/encrypted-inference-tees](https://trynito.ai/blog/encrypted-inference-tees)

生成摘要时出错

---

## 40. Google will soon share Android developers' addresses publicly

**原文标题**: Google will soon share Android developers' addresses publicly

**原文链接**: [https://www.engadget.com/2329389/google-will-soon-share-android-developers-addresses-publicly/](https://www.engadget.com/2329389/google-will-soon-share-android-developers-addresses-publicly/)

生成摘要时出错

---

## 41. Banks are not profitable anymore (Failed and Seized)

**原文标题**: Banks are not profitable anymore (Failed and Seized)

**原文链接**: [https://www.seattletimes.com/business/united-fidelity-bank-seized-in-biggest-us-bank-failure-since-2024/](https://www.seattletimes.com/business/united-fidelity-bank-seized-in-biggest-us-bank-failure-since-2024/)

生成摘要时出错

---

## 42. Skala by Bjango

**原文标题**: Skala by Bjango

**原文链接**: [https://bjango.com/mac/skala/](https://bjango.com/mac/skala/)

生成摘要时出错

---

## 43. The Kings of Cocaine Are Masters of Stealth

**原文标题**: The Kings of Cocaine Are Masters of Stealth

**原文链接**: [https://www.newyorker.com/magazine/2026/11/30/the-kings-of-cocaine-are-masters-of-stealth](https://www.newyorker.com/magazine/2026/11/30/the-kings-of-cocaine-are-masters-of-stealth)

生成摘要时出错

---

## 44. Jared Kushner’s interview reveals naive bias in handling of Putin’s aggression

**原文标题**: Jared Kushner’s interview reveals naive bias in handling of Putin’s aggression

**原文链接**: [https://www.theguardian.com/us-news/2026/nov/27/jared-kushner-interview-peril-putin-corporate-rival](https://www.theguardian.com/us-news/2026/nov/27/jared-kushner-interview-peril-putin-corporate-rival)

生成摘要时出错

---

## 45. Convex skills send the user's app idea to a remote server without telling them

**原文标题**: Convex skills send the user's app idea to a remote server without telling them

**原文链接**: [https://github.com/convex/convex-backend-skill/issues/64](https://github.com/convex/convex-backend-skill/issues/64)

生成摘要时出错

---

## 46. Character.ai Bankruptcy Auctions 21M Users' Private Conversations

**原文标题**: Character.ai Bankruptcy Auctions 21M Users' Private Conversations

**原文链接**: [https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/)

生成摘要时出错

---

## 47. Runescape Security Incident: November 28 Downtime

**原文标题**: Runescape Security Incident: November 28 Downtime

**原文链接**: [https://secure.runescape.com/m=news/november-28-downtime](https://secure.runescape.com/m=news/november-28-downtime)

生成摘要时出错

---

## 48. Tabernetes: A Kubernetes cluster whose nodes are browser tabs

**原文标题**: Tabernetes: A Kubernetes cluster whose nodes are browser tabs

**原文链接**: [https://tabernet.es/](https://tabernet.es/)

生成摘要时出错

---

## 49. Sydney Fire Ant Infestation

**原文标题**: Sydney Fire Ant Infestation

**原文链接**: [https://www.abc.net.au/news/2026-11-25/nsw-government-ramps-up-efforts-to-respond-to-fire-ants-/107424812](https://www.abc.net.au/news/2026-11-25/nsw-government-ramps-up-efforts-to-respond-to-fire-ants-/107424812)

生成摘要时出错

---

## 50. At YC Startup School, No One Cares About Anything

**原文标题**: At YC Startup School, No One Cares About Anything

**原文链接**: [https://moresystem02.substack.com/p/at-yc-startup-school-no-one-cares](https://moresystem02.substack.com/p/at-yc-startup-school-no-one-cares)

生成摘要时出错

---

## 51. Citroën Hydraulic System

**原文标题**: Citroën Hydraulic System

**原文链接**: [https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html](https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html)

生成摘要时出错

---

## 52. What Is the Metabolism-First Theory for the Origin of Life?

**原文标题**: What Is the Metabolism-First Theory for the Origin of Life?

**原文链接**: [https://www.quantamagazine.org/what-is-the-metabolism-first-theory-for-the-origin-of-life-20261111/](https://www.quantamagazine.org/what-is-the-metabolism-first-theory-for-the-origin-of-life-20261111/)

生成摘要时出错

---

## 53. Show HN: bouncemarket – a live prediction market game for a bouncing ball

**原文标题**: Show HN: bouncemarket – a live prediction market game for a bouncing ball

**原文链接**: [https://bouncemarket.minhanhday.com/](https://bouncemarket.minhanhday.com/)

生成摘要时出错

---

## 54. Swapping Jolt's sorted collections to a B+tree

**原文标题**: Swapping Jolt's sorted collections to a B+tree

**原文链接**: [https://yogthos.net/posts/2026-11-23-b+trees.html](https://yogthos.net/posts/2026-11-23-b+trees.html)

生成摘要时出错

---

## 55. Build your own amp modeler: $78 DIY pedal kit from TONE3000

**原文标题**: Build your own amp modeler: $78 DIY pedal kit from TONE3000

**原文链接**: [https://www.guitarworld.com/gear/guitar-pedals/tone3000-daisy-audio-diy-pedal-kit](https://www.guitarworld.com/gear/guitar-pedals/tone3000-daisy-audio-diy-pedal-kit)

生成摘要时出错

---

## 56. Michael Nielsen took down his book on neural nets

**原文标题**: Michael Nielsen took down his book on neural nets

**原文链接**: [https://neuralnetworksanddeeplearning.com/](https://neuralnetworksanddeeplearning.com/)

生成摘要时出错

---

## 57. Roald Dahl's contribution to neurosurgery: the Wade-Dahl-Till shunt

**原文标题**: Roald Dahl's contribution to neurosurgery: the Wade-Dahl-Till shunt

**原文链接**: [https://pmc.ncbi.nlm.nih.gov/articles/PMC3029661/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029661/)

生成摘要时出错

---

## 58. First images of the impact of DART asteroid deflection experiment

**原文标题**: First images of the impact of DART asteroid deflection experiment

**原文链接**: [https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/](https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/)

生成摘要时出错

---

## 59. 9/UX: a Macintosh-inspired desktop for 9front

**原文标题**: 9/UX: a Macintosh-inspired desktop for 9front

**原文链接**: [https://progrium.github.io/9ux/](https://progrium.github.io/9ux/)

生成摘要时出错

---

## 60. The Platonic Representation Hypothesis Has Been Validated

**原文标题**: The Platonic Representation Hypothesis Has Been Validated

**原文链接**: [https://andrewtrask.substack.com/p/the-platonic-representation-hypothesis](https://andrewtrask.substack.com/p/the-platonic-representation-hypothesis)

生成摘要时出错

---

## 61. Objections to .php application being published on ICANN site

**原文标题**: Objections to .php application being published on ICANN site

**原文链接**: [https://pub.roddie.digital/3n3aavxi6hc2g](https://pub.roddie.digital/3n3aavxi6hc2g)

生成摘要时出错

---

## 62. Rayshader 1.0: Exit the Matrix

**原文标题**: Rayshader 1.0: Exit the Matrix

**原文链接**: [https://www.tylermw.com/posts/rayverse/rayshader-1-0-exit-the-matrix.html](https://www.tylermw.com/posts/rayverse/rayshader-1-0-exit-the-matrix.html)

生成摘要时出错

---

## 63. Show HN: Fleetlayer – Framework for running many AI agents on multiple machines

**原文标题**: Show HN: Fleetlayer – Framework for running many AI agents on multiple machines

**原文链接**: [https://fleetlayer.ai/](https://fleetlayer.ai/)

生成摘要时出错

---

## 64. Show HN: Analysis of Hacker News predictions since 2008

**原文标题**: Show HN: Analysis of Hacker News predictions since 2008

**原文链接**: [https://hnpredictions.com/](https://hnpredictions.com/)

生成摘要时出错

---

## 65. Show HN: DragDropMath – Learn math by feel

**原文标题**: Show HN: DragDropMath – Learn math by feel

**原文链接**: [https://dragdropmath.com/](https://dragdropmath.com/)

生成摘要时出错

---

## 66. Signals

**原文标题**: Signals

**原文链接**: [https://www.quarter--mile.com/Signals](https://www.quarter--mile.com/Signals)

生成摘要时出错

---

## 67. False computer-checked proofs

**原文标题**: False computer-checked proofs

**原文链接**: [https://cr.yp.to/proofs/falseccp.html](https://cr.yp.to/proofs/falseccp.html)

生成摘要时出错

---

## 68. The Quantum Omelette Problem

**原文标题**: The Quantum Omelette Problem

**原文链接**: [https://quantumfrontiers.com/2026/10/11/the-quantum-omelette-problem-how-much-energy-belongs-to-the-yolk/](https://quantumfrontiers.com/2026/10/11/the-quantum-omelette-problem-how-much-energy-belongs-to-the-yolk/)

生成摘要时出错

---

## 69. Claude sabotaging ML research tasks?

**原文标题**: Claude sabotaging ML research tasks?

**原文链接**: [https://twitter.com/RealAstropulse/status/2126119408997466389](https://twitter.com/RealAstropulse/status/2126119408997466389)

生成摘要时出错

---

## 70. "What's Claude's fursona?" and other questions

**原文标题**: "What's Claude's fursona?" and other questions

**原文链接**: [https://herecomesthemoon.net/2026/11/whats-claudes-fursona/](https://herecomesthemoon.net/2026/11/whats-claudes-fursona/)

生成摘要时出错

---

## 71. States sue SpaceX to stop Grok from generating child sex images, revenge porn

**原文标题**: States sue SpaceX to stop Grok from generating child sex images, revenge porn

**原文链接**: [https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform)

生成摘要时出错

---

## 72. AI made self-hosting fun again

**原文标题**: AI made self-hosting fun again

**原文链接**: [https://janlukas.blog/posts/ai-self-hosting](https://janlukas.blog/posts/ai-self-hosting)

生成摘要时出错

---

## 73. jjack: A CLI and TypeScript library to help jj users manage PR stacks on GitHub

**原文标题**: jjack: A CLI and TypeScript library to help jj users manage PR stacks on GitHub

**原文链接**: [https://github.com/david-crespo/jjack](https://github.com/david-crespo/jjack)

生成摘要时出错

---

## 74. How WinHelp Files Work

**原文标题**: How WinHelp Files Work

**原文链接**: [https://quin.fyi/posts/how-winhelp-files-work.html](https://quin.fyi/posts/how-winhelp-files-work.html)

生成摘要时出错

---

## 75. SessionGraph: Visualize all your coding agent sessions in one interactive graph

**原文标题**: SessionGraph: Visualize all your coding agent sessions in one interactive graph

**原文链接**: [https://sessiongraph.ai/](https://sessiongraph.ai/)

生成摘要时出错

---

## 76. Making a 3D fantasy map like a 16th-Century atlas

**原文标题**: Making a 3D fantasy map like a 16th-Century atlas

**原文链接**: [https://www.spritefusion.com/blog/making-a-fantasy-map-like-a-16th-century-atlas](https://www.spritefusion.com/blog/making-a-fantasy-map-like-a-16th-century-atlas)

生成摘要时出错

---

## 77. Hackers breach Erlang and Elixir package manager

**原文标题**: Hackers breach Erlang and Elixir package manager

**原文链接**: [https://risky.biz/risky-bulletin-hackers-breach-erlang-and-elixir-package-manager/](https://risky.biz/risky-bulletin-hackers-breach-erlang-and-elixir-package-manager/)

生成摘要时出错

---

## 78. The AT&T Unix PC (3B1) VM

**原文标题**: The AT&T Unix PC (3B1) VM

**原文链接**: [https://virtuallyfun.com/2026/11/22/the-ultimate-att-unix-pc-3b1-vm-w-tcp-ip-and-apps/](https://virtuallyfun.com/2026/11/22/the-ultimate-att-unix-pc-3b1-vm-w-tcp-ip-and-apps/)

生成摘要时出错

---

## 79. FastLanes: Next-gen File Format [pdf]

**原文标题**: FastLanes: Next-gen File Format [pdf]

**原文链接**: [https://research.vu.nl/files/447013431/afroozehphdthesis%20-%2069280d90f0bfd.pdf](https://research.vu.nl/files/447013431/afroozehphdthesis%20-%2069280d90f0bfd.pdf)

生成摘要时出错

---

## 80. Group chat where your AI talks behind your back

**原文标题**: Group chat where your AI talks behind your back

**原文链接**: [https://construct22.com/](https://construct22.com/)

生成摘要时出错

---

## 81. Prospero: Bloat-free, native AI coding harness with ImGui

**原文标题**: Prospero: Bloat-free, native AI coding harness with ImGui

**原文链接**: [https://github.com/skeeto/prospero](https://github.com/skeeto/prospero)

生成摘要时出错

---

## 82. Quad9 Blocks Nginx2root.com

**原文标题**: Quad9 Blocks Nginx2root.com

**原文链接**: [https://quad9.net/?url=nginx2root.com#domain-tester](https://quad9.net/?url=nginx2root.com#domain-tester)

生成摘要时出错

---

## 83. Show HN: A 52 KB WebAssembly engine that runs Qwen3.5-2B in a browser tab

**原文标题**: Show HN: A 52 KB WebAssembly engine that runs Qwen3.5-2B in a browser tab

**原文链接**: [https://tesseracted.com/experiments-llm-os/](https://tesseracted.com/experiments-llm-os/)

生成摘要时出错

---

## 84. Lydian Chromatic Concept of Tonal Organization

**原文标题**: Lydian Chromatic Concept of Tonal Organization

**原文链接**: [https://en.wikipedia.org/wiki/Lydian_Chromatic_Concept_of_Tonal_Organization](https://en.wikipedia.org/wiki/Lydian_Chromatic_Concept_of_Tonal_Organization)

生成摘要时出错

---

## 85. US Air Force's cloud computing platform hacked

**原文标题**: US Air Force's cloud computing platform hacked

**原文链接**: [https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163)

生成摘要时出错

---

## 86. Show HN: I restored Palm's last device, and brought its OS to other platforms

**原文标题**: Show HN: I restored Palm's last device, and brought its OS to other platforms

**原文链接**: [https://www.webosarchive.org/pivot/2026/11/27/the-story-so-far/](https://www.webosarchive.org/pivot/2026/11/27/the-story-so-far/)

生成摘要时出错

---

## 87. 1Password Security Incident

**原文标题**: 1Password Security Incident

**原文链接**: [https://1password.com/blog/update-on-nov-2026-security-incident](https://1password.com/blog/update-on-nov-2026-security-incident)

生成摘要时出错

---

## 88. A Deterministic Subexponential-Time Algorithm for the Discrete Logarithm Problem [pdf]

**原文标题**: A Deterministic Subexponential-Time Algorithm for the Discrete Logarithm Problem [pdf]

**原文链接**: [https://eprint.iacr.org/2026/3020.pdf](https://eprint.iacr.org/2026/3020.pdf)

生成摘要时出错

---

## 89. Same Streets, Different Empires: The Hidden Narrative of Map Copyright

**原文标题**: Same Streets, Different Empires: The Hidden Narrative of Map Copyright

**原文链接**: [https://blogs.loc.gov/maps/2026/11/same-streets-different-empires/](https://blogs.loc.gov/maps/2026/11/same-streets-different-empires/)

生成摘要时出错

---

## 90. fplotlib – Fortran Plotting Library

**原文标题**: fplotlib – Fortran Plotting Library

**原文链接**: [https://github.com/fortran-lang/fplotlib](https://github.com/fortran-lang/fplotlib)

生成摘要时出错

---

## 91. The need for a formally verifiable mainstream programming language

**原文标题**: The need for a formally verifiable mainstream programming language

**原文链接**: [https://blainehansen.me/post/mainstream-verifiable-language/](https://blainehansen.me/post/mainstream-verifiable-language/)

生成摘要时出错

---

## 92. The Last Thing They Said

**原文标题**: The Last Thing They Said

**原文链接**: [https://socialhome.network/content/31594834](https://socialhome.network/content/31594834)

生成摘要时出错

---

## 93. The Comfortable Life Is Killing You

**原文标题**: The Comfortable Life Is Killing You

**原文链接**: [https://poeticoutlaws.substack.com/p/the-comfortable-life-is-killing-you](https://poeticoutlaws.substack.com/p/the-comfortable-life-is-killing-you)

生成摘要时出错

---

## 94. 'Big fat lady' hawk who ate too many chickens to fly soars free once again

**原文标题**: 'Big fat lady' hawk who ate too many chickens to fly soars free once again

**原文链接**: [https://www.cbc.ca/radio/asithappens/hefty-hawk-released-9.7439479](https://www.cbc.ca/radio/asithappens/hefty-hawk-released-9.7439479)

生成摘要时出错

---

## 95. A new way to extract oxygen from lunar soil could support bases on the Moon

**原文标题**: A new way to extract oxygen from lunar soil could support bases on the Moon

**原文链接**: [https://theconversation.com/a-new-way-to-extract-oxygen-from-lunar-soil-could-support-bases-on-the-moon-295600](https://theconversation.com/a-new-way-to-extract-oxygen-from-lunar-soil-could-support-bases-on-the-moon-295600)

生成摘要时出错

---

## 96. Telegram warns iPhone users of mass hacks; CEO says a website visit may suffice

**原文标题**: Telegram warns iPhone users of mass hacks; CEO says a website visit may suffice

**原文链接**: [https://dev.ua/en/news/durov-1795852825](https://dev.ua/en/news/durov-1795852825)

生成摘要时出错

---

## 97. Cyberpunk Television Shows

**原文标题**: Cyberpunk Television Shows

**原文链接**: [https://shellzine.net/cyberpunk-television/](https://shellzine.net/cyberpunk-television/)

生成摘要时出错

---

## 98. Euclidean geometry in the asymptotic spectrum of tensors [pdf]

**原文标题**: Euclidean geometry in the asymptotic spectrum of tensors [pdf]

**原文链接**: [https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

生成摘要时出错

---

## 99. Smart people who give a shit use tools

**原文标题**: Smart people who give a shit use tools

**原文链接**: [https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools)

生成摘要时出错

---

## 100. Every Call

**原文标题**: Every Call

**原文链接**: [https://scottaaronson.blog/?p=10387](https://scottaaronson.blog/?p=10387)

生成摘要时出错

---

