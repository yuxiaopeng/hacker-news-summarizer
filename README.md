# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-27.md)

*最后自动更新时间: 2026-12-27 21:34:45*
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

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-27](output/hacker_news_summary_2026-12-27.md) |
| 2 | [2026-12-24](output/hacker_news_summary_2026-12-24.md) |
| 3 | [2026-12-25](output/hacker_news_summary_2026-12-25.md) |
| 4 | [2026-12-26](output/hacker_news_summary_2026-12-26.md) |
| 5 | [2026-12-23](output/hacker_news_summary_2026-12-23.md) |
| 6 | [2026-12-22](output/hacker_news_summary_2026-12-22.md) |
| 7 | [2026-12-20](output/hacker_news_summary_2026-12-20.md) |
| 8 | [2026-12-19](output/hacker_news_summary_2026-12-19.md) |
| 9 | [2026-12-21](output/hacker_news_summary_2026-12-21.md) |
| 10 | [2026-12-17](output/hacker_news_summary_2026-12-17.md) |
| 11 | [2026-12-18](output/hacker_news_summary_2026-12-18.md) |
| 12 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 13 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 14 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 15 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 16 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 17 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 18 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 19 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 20 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 21 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 22 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 23 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 24 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 25 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 26 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 27 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 28 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 29 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 30 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 31 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 32 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 33 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 34 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 35 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 36 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 37 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 38 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 39 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 40 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 41 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 42 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 43 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 44 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 45 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 46 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 47 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 48 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 49 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 50 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 51 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 52 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 53 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 54 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 55 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 56 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 57 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 58 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 59 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 60 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 61 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 62 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 63 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 64 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 65 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 66 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 67 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 68 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 69 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 70 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 71 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 72 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 73 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 74 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 75 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 76 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 77 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 78 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 79 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 80 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 81 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 82 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 83 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 84 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 85 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 86 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 87 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 88 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 89 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 90 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 91 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 92 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 93 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 94 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 95 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 96 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 97 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 98 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 99 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 100 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 101 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 102 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 103 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 104 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 105 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 106 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 107 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 108 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 109 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 110 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 111 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 112 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 113 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 114 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 115 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 116 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 117 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 118 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 119 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 120 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 121 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 122 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 123 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 124 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 125 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 126 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 127 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 128 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 129 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 130 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 131 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 132 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 133 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 134 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 135 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 136 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 137 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 138 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 139 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 140 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 141 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 142 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 143 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 144 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 145 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 146 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 147 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 148 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 149 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 150 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 151 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 152 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 153 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 154 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 155 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 156 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 157 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 158 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 159 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 160 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 161 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 162 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 163 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 164 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 165 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 166 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 167 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 168 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 169 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 170 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 171 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 172 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 173 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 174 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 175 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 176 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 177 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 178 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 179 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 180 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 181 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 182 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 183 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 184 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 185 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 186 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 187 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 188 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 189 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 190 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 191 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 192 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 193 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 194 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 195 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 196 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 197 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 198 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 199 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 200 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 201 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 202 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 203 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 204 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 205 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 206 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 207 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 208 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 209 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 210 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 211 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 212 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 213 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 214 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 215 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 216 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 217 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 218 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 219 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 220 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 221 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 222 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 223 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 224 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 225 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 226 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 227 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 228 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 229 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 230 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 231 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 232 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 233 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 234 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 235 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 236 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 237 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 238 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 239 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 240 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 241 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 242 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 243 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 244 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 245 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 246 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 247 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 248 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 249 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 250 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 251 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 252 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 253 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 254 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 255 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 256 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 257 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 258 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 259 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 260 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 261 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 262 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 263 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 264 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 265 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 266 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 267 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 268 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 269 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 270 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 271 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 272 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 273 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 274 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 275 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 276 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 277 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 278 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 279 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 280 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 281 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 282 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 283 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 284 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 285 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 286 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 287 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 288 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 289 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 290 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 291 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 292 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 293 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 294 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 295 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 296 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 297 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 298 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 299 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 300 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 301 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 302 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 303 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 304 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 305 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 306 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 307 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 308 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 309 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 310 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 311 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 312 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 313 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 314 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 315 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 316 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 317 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 318 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 319 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 320 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 321 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 322 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 323 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 324 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 325 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 326 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 327 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 328 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 329 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 330 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 331 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 332 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 333 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 334 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 335 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 336 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 337 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 338 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 339 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 340 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 341 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 342 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 343 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 344 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 345 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 346 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 347 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 348 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 349 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 350 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 351 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 352 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 353 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 354 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 355 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 356 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 357 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 358 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 359 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 360 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 361 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 362 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 363 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 364 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 365 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 366 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 367 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 368 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 369 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 370 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 371 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 372 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 373 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 374 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 375 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 376 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 377 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 378 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 379 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 380 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 381 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 382 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 383 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 384 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 385 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 386 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 387 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 388 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 389 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 390 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 391 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 392 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 393 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 394 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 395 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 396 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 397 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 398 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 399 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 400 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 401 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 402 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 403 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 404 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 405 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 406 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 407 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 408 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 409 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 410 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 411 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 412 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 413 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 414 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 415 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 416 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 417 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 418 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 419 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 420 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 421 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 422 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 423 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 424 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 425 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 426 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 427 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 428 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 429 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 430 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 431 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 432 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 433 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 434 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 435 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 436 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 437 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 438 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 439 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 440 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 441 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 442 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 443 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 444 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 445 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 446 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 447 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 448 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 449 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 450 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 451 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 452 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 453 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 454 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 455 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 456 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 457 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 458 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 459 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 460 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 461 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 462 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 463 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 464 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 465 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 466 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 467 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 468 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 469 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 470 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 471 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 472 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 473 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 474 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 475 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 476 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 477 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 478 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 479 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 480 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 481 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 482 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 483 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 484 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 485 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 486 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 487 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 488 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 489 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 490 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 491 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 492 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 493 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 494 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 495 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 496 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 497 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 498 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 499 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 500 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 501 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 502 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 503 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 504 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 505 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 506 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 507 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 508 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 509 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 510 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 511 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 512 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 513 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 514 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 515 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 516 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 517 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 518 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 519 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 520 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 521 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 522 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 523 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 524 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 525 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 526 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 527 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 528 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 529 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 530 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 531 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 532 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 533 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 534 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 535 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 536 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 537 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 538 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 539 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 540 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 541 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 542 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 543 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 544 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 545 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 546 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 547 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 548 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 549 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 550 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 551 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 552 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 553 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 554 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 555 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 556 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 557 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 558 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 559 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 560 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 561 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 562 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 563 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 564 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 565 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 566 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 567 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 568 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 569 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 570 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 571 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 572 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 573 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 574 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 575 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 576 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 577 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 578 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 579 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 580 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 581 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 582 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 583 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 584 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 585 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 586 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 587 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 588 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 589 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 590 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 591 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 592 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 593 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 594 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 595 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 596 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 597 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 598 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 599 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 600 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 601 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 602 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 603 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 604 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 605 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 606 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 607 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 608 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 609 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 610 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 611 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 612 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 613 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 614 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 615 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 616 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 617 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 618 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 619 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 620 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 621 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 622 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 623 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 624 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 625 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 626 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 627 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 628 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 629 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 630 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 631 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 632 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 633 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 634 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 635 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 636 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 637 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 638 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
