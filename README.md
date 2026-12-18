# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-18.md)

*最后自动更新时间: 2026-12-18 21:18:54*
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

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-18](output/hacker_news_summary_2026-12-18.md) |
| 2 | [2026-12-17](output/hacker_news_summary_2026-12-17.md) |
| 3 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 4 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 5 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 6 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 7 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 8 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 9 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 10 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 11 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 12 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 13 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 14 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 15 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 16 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 17 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 18 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 19 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 20 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 21 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 22 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 23 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 24 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 25 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 26 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 27 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 28 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 29 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 30 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 31 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 32 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 33 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 34 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 35 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 36 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 37 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 38 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 39 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 40 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 41 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 42 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 43 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 44 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 45 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 46 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 47 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 48 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 49 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 50 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 51 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 52 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 53 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 54 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 55 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 56 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 57 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 58 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 59 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 60 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 61 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 62 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 63 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 64 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 65 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 66 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 67 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 68 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 69 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 70 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 71 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 72 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 73 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 74 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 75 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 76 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 77 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 78 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 79 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 80 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 81 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 82 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 83 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 84 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 85 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 86 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 87 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 88 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 89 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 90 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 91 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 92 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 93 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 94 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 95 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 96 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 97 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 98 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 99 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 100 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 101 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 102 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 103 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 104 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 105 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 106 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 107 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 108 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 109 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 110 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 111 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 112 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 113 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 114 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 115 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 116 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 117 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 118 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 119 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 120 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 121 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 122 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 123 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 124 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 125 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 126 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 127 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 128 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 129 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 130 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 131 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 132 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 133 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 134 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 135 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 136 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 137 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 138 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 139 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 140 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 141 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 142 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 143 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 144 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 145 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 146 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 147 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 148 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 149 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 150 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 151 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 152 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 153 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 154 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 155 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 156 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 157 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 158 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 159 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 160 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 161 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 162 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 163 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 164 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 165 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 166 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 167 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 168 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 169 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 170 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 171 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 172 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 173 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 174 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 175 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 176 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 177 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 178 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 179 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 180 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 181 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 182 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 183 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 184 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 185 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 186 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 187 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 188 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 189 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 190 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 191 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 192 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 193 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 194 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 195 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 196 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 197 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 198 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 199 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 200 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 201 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 202 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 203 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 204 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 205 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 206 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 207 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 208 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 209 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 210 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 211 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 212 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 213 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 214 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 215 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 216 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 217 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 218 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 219 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 220 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 221 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 222 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 223 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 224 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 225 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 226 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 227 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 228 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 229 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 230 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 231 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 232 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 233 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 234 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 235 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 236 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 237 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 238 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 239 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 240 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 241 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 242 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 243 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 244 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 245 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 246 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 247 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 248 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 249 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 250 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 251 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 252 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 253 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 254 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 255 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 256 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 257 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 258 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 259 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 260 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 261 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 262 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 263 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 264 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 265 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 266 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 267 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 268 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 269 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 270 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 271 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 272 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 273 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 274 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 275 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 276 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 277 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 278 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 279 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 280 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 281 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 282 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 283 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 284 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 285 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 286 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 287 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 288 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 289 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 290 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 291 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 292 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 293 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 294 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 295 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 296 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 297 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 298 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 299 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 300 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 301 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 302 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 303 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 304 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 305 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 306 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 307 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 308 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 309 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 310 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 311 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 312 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 313 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 314 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 315 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 316 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 317 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 318 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 319 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 320 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 321 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 322 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 323 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 324 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 325 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 326 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 327 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 328 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 329 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 330 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 331 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 332 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 333 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 334 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 335 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 336 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 337 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 338 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 339 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 340 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 341 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 342 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 343 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 344 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 345 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 346 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 347 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 348 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 349 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 350 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 351 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 352 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 353 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 354 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 355 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 356 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 357 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 358 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 359 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 360 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 361 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 362 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 363 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 364 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 365 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 366 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 367 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 368 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 369 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 370 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 371 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 372 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 373 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 374 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 375 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 376 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 377 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 378 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 379 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 380 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 381 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 382 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 383 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 384 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 385 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 386 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 387 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 388 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 389 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 390 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 391 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 392 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 393 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 394 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 395 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 396 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 397 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 398 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 399 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 400 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 401 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 402 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 403 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 404 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 405 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 406 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 407 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 408 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 409 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 410 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 411 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 412 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 413 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 414 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 415 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 416 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 417 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 418 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 419 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 420 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 421 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 422 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 423 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 424 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 425 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 426 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 427 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 428 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 429 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 430 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 431 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 432 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 433 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 434 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 435 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 436 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 437 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 438 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 439 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 440 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 441 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 442 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 443 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 444 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 445 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 446 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 447 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 448 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 449 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 450 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 451 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 452 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 453 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 454 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 455 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 456 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 457 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 458 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 459 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 460 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 461 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 462 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 463 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 464 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 465 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 466 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 467 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 468 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 469 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 470 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 471 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 472 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 473 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 474 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 475 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 476 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 477 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 478 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 479 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 480 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 481 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 482 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 483 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 484 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 485 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 486 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 487 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 488 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 489 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 490 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 491 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 492 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 493 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 494 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 495 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 496 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 497 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 498 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 499 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 500 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 501 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 502 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 503 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 504 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 505 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 506 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 507 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 508 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 509 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 510 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 511 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 512 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 513 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 514 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 515 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 516 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 517 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 518 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 519 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 520 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 521 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 522 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 523 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 524 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 525 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 526 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 527 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 528 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 529 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 530 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 531 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 532 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 533 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 534 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 535 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 536 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 537 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 538 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 539 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 540 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 541 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 542 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 543 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 544 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 545 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 546 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 547 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 548 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 549 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 550 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 551 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 552 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 553 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 554 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 555 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 556 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 557 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 558 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 559 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 560 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 561 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 562 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 563 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 564 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 565 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 566 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 567 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 568 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 569 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 570 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 571 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 572 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 573 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 574 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 575 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 576 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 577 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 578 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 579 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 580 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 581 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 582 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 583 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 584 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 585 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 586 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 587 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 588 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 589 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 590 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 591 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 592 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 593 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 594 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 595 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 596 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 597 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 598 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 599 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 600 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 601 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 602 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 603 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 604 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 605 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 606 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 607 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 608 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 609 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 610 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 611 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 612 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 613 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 614 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 615 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 616 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 617 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 618 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 619 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 620 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 621 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 622 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 623 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 624 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 625 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 626 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 627 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 628 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 629 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
