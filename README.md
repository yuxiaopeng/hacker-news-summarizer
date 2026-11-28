# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-11-28.md)

*最后自动更新时间: 2026-11-28 23:05:19*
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

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 2 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 3 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 4 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 5 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 6 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 7 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 8 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 9 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 10 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 11 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 12 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 13 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 14 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 15 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 16 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 17 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 18 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 19 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 20 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 21 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 22 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 23 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 24 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 25 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 26 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 27 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 28 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 29 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 30 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 31 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 32 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 33 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 34 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 35 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 36 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 37 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 38 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 39 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 40 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 41 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 42 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 43 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 44 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 45 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 46 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 47 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 48 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 49 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 50 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 51 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 52 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 53 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 54 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 55 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 56 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 57 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 58 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 59 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 60 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 61 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 62 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 63 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 64 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 65 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 66 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 67 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 68 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 69 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 70 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 71 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 72 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 73 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 74 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 75 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 76 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 77 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 78 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 79 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 80 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 81 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 82 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 83 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 84 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 85 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 86 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 87 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 88 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 89 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 90 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 91 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 92 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 93 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 94 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 95 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 96 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 97 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 98 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 99 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 100 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 101 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 102 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 103 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 104 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 105 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 106 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 107 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 108 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 109 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 110 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 111 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 112 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 113 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 114 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 115 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 116 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 117 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 118 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 119 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 120 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 121 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 122 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 123 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 124 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 125 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 126 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 127 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 128 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 129 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 130 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 131 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 132 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 133 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 134 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 135 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 136 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 137 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 138 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 139 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 140 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 141 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 142 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 143 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 144 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 145 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 146 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 147 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 148 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 149 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 150 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 151 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 152 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 153 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 154 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 155 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 156 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 157 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 158 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 159 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 160 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 161 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 162 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 163 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 164 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 165 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 166 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 167 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 168 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 169 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 170 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 171 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 172 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 173 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 174 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 175 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 176 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 177 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 178 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 179 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 180 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 181 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 182 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 183 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 184 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 185 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 186 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 187 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 188 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 189 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 190 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 191 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 192 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 193 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 194 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 195 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 196 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 197 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 198 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 199 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 200 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 201 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 202 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 203 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 204 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 205 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 206 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 207 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 208 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 209 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 210 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 211 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 212 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 213 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 214 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 215 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 216 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 217 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 218 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 219 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 220 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 221 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 222 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 223 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 224 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 225 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 226 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 227 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 228 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 229 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 230 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 231 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 232 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 233 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 234 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 235 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 236 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 237 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 238 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 239 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 240 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 241 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 242 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 243 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 244 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 245 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 246 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 247 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 248 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 249 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 250 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 251 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 252 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 253 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 254 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 255 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 256 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 257 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 258 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 259 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 260 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 261 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 262 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 263 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 264 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 265 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 266 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 267 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 268 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 269 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 270 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 271 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 272 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 273 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 274 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 275 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 276 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 277 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 278 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 279 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 280 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 281 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 282 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 283 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 284 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 285 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 286 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 287 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 288 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 289 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 290 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 291 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 292 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 293 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 294 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 295 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 296 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 297 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 298 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 299 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 300 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 301 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 302 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 303 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 304 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 305 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 306 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 307 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 308 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 309 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 310 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 311 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 312 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 313 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 314 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 315 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 316 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 317 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 318 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 319 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 320 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 321 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 322 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 323 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 324 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 325 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 326 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 327 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 328 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 329 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 330 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 331 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 332 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 333 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 334 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 335 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 336 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 337 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 338 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 339 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 340 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 341 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 342 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 343 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 344 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 345 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 346 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 347 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 348 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 349 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 350 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 351 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 352 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 353 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 354 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 355 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 356 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 357 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 358 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 359 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 360 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 361 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 362 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 363 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 364 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 365 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 366 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 367 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 368 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 369 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 370 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 371 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 372 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 373 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 374 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 375 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 376 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 377 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 378 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 379 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 380 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 381 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 382 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 383 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 384 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 385 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 386 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 387 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 388 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 389 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 390 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 391 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 392 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 393 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 394 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 395 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 396 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 397 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 398 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 399 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 400 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 401 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 402 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 403 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 404 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 405 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 406 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 407 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 408 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 409 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 410 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 411 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 412 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 413 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 414 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 415 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 416 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 417 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 418 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 419 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 420 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 421 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 422 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 423 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 424 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 425 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 426 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 427 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 428 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 429 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 430 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 431 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 432 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 433 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 434 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 435 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 436 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 437 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 438 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 439 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 440 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 441 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 442 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 443 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 444 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 445 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 446 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 447 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 448 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 449 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 450 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 451 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 452 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 453 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 454 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 455 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 456 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 457 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 458 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 459 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 460 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 461 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 462 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 463 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 464 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 465 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 466 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 467 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 468 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 469 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 470 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 471 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 472 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 473 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 474 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 475 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 476 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 477 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 478 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 479 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 480 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 481 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 482 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 483 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 484 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 485 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 486 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 487 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 488 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 489 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 490 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 491 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 492 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 493 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 494 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 495 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 496 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 497 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 498 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 499 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 500 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 501 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 502 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 503 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 504 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 505 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 506 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 507 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 508 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 509 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 510 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 511 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 512 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 513 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 514 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 515 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 516 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 517 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 518 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 519 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 520 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 521 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 522 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 523 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 524 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 525 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 526 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 527 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 528 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 529 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 530 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 531 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 532 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 533 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 534 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 535 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 536 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 537 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 538 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 539 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 540 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 541 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 542 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 543 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 544 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 545 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 546 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 547 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 548 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 549 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 550 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 551 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 552 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 553 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 554 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 555 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 556 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 557 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 558 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 559 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 560 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 561 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 562 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 563 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 564 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 565 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 566 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 567 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 568 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 569 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 570 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 571 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 572 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 573 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 574 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 575 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 576 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 577 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 578 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 579 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 580 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 581 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 582 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 583 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 584 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 585 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 586 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 587 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 588 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 589 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 590 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 591 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 592 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 593 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 594 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 595 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 596 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 597 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 598 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 599 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 600 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 601 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 602 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 603 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 604 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 605 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 606 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 607 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 608 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 609 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 610 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 611 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 612 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
