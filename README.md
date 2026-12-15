# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-15.md)

*最后自动更新时间: 2026-12-15 13:30:20*
## 1. 循环工程原则：构建自主AI系统的指南

**原文标题**: Principles of Loop Engineering

**原文链接**: [https://jonathannen.com/principles-of-loop-engineering/](https://jonathannen.com/principles-of-loop-engineering/)

本文介绍了
循环工程的核心原则，旨在设计能让AI自主工作、评估结果并纠正错误的循环系统。主要原则包括：1. 建立反压机制防止队列拥堵；2. 避免循环依赖以防系统振荡；3. 闭环获取真实反馈；4. 为每个循环赋予单一可测量的目的；5. 将代码库作为核心约束框架实现自我进化；6. 赋予循环减法（删代码）的能力；7. 加快反馈速度以保持系统稳定；8. 严格限制循环重写自身指令的权限，需通过监督循环来完成。

---

## 2. GPT-6.3 Astra在视频创作与3D建模中表现惊艳

**原文标题**: GPT-6.3 Astra is a beast at video creation and 3D modeling

**原文链接**: [https://simonwillison.net/2026/Dec/13/astra-is-a-beast/](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/)

OpenAI推出的GPT-6.3 Astra在2D、3D动画与建模领域展现出强大实力。它不依赖传统的视频生成模型，而是通过静态图像生成与自定义C++、Python等代码引擎相结合的方式创作复杂的动画视频。此外，Astra在游戏项目升级、Blender 3D建模及各类网页3D互动项目中也表现出独特的审美和卓越的技术能力，引发广泛关注。

---

## 3. Skydive：开启电脑使用的新纪元

**原文标题**: Skydive

**原文链接**: [https://openai.com/index/meet-skydive/](https://openai.com/index/meet-skydive/)

OpenAI推出全新电脑操作界面Skydive，它能将语音或文字指令实时转化为电脑上的实际操作，速度比以往的ChatGPT电脑使用功能快10倍以上。Skydive支持macOS系统的ChatGPT桌面应用，允许用户通过语音或文本与电脑自然协作，自动执行复杂任务。新功能得益于GPT-6模型家族在速度、准确性和对齐方面的突破，并在速度、实时音视频流处理和安全栈上进行了全面重新构建。目前，该功能已向欧洲经济区、英国和瑞士以外的Pro用户以及全球Business Premium用户推出。

---

## 4. 被认为是年龄最大的野生鸟类威斯敏在夏威夷被发现

**原文标题**: Wisdom, believed to be the oldest wild bird, spotted on Hawaiian island

**原文链接**: [https://apnews.com/article/albatross-oldest-bird-hawaiian-islands-646731ead82f0d3abb03ade0481284b4](https://apnews.com/article/albatross-oldest-bird-hawaiian-islands-646731ead82f0d3abb03ade0481284b4)

美联社报道称，被称为全球已知年龄最大的野生鸟类——一只名叫“威斯敏”（Wisdom）的Laysan信天翁，近日在夏威夷群岛再次被生物学家发现。这只信天翁是一只雌性，至少已经有74岁高龄。它的再次出现让科学家们感到兴奋，因为这不仅证明了它依然健在，也为研究海鸟的寿命和繁衍提供了宝贵的数据。威斯敏在其漫长的一生中抚育了数十只雏鸟，堪称自然界中的传奇鸟类母亲。

---

## 5. DeepSeek-v4.1-Flash-1214 及历史版本更新日志

**原文标题**: DeepSeek-v4.1-Flash-1214

**原文链接**: [https://api-docs.deepseek.com/zh-cn/updates/](https://api-docs.deepseek.com/zh-cn/updates/)

本文档记录了 DeepSeek 系列模型的版本演进与更新日志。最新推出的 DeepSeek-V4.1-Flash-1214 在性能、耗时、自动电脑操作（CUA）及项目构建能力上显著提升；此前还陆续发布了全家桶应用 API、自研搜索 API，以及 V4-Pro、V4-Flash 等多个重要版本的迭代，持续优化多模态理解、Agent 能力、推理效率与 API 定价。

---

## 6. 如何从 Let's Encrypt 获取 P-384 证书

**原文标题**: How to get P-384 certificates from Let's Encrypt

**原文链接**: [https://sslboard.com/blog/p384-certificates-lets-encrypt.md/](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/)

由于谷歌浏览器
将停止信任 ECDSA P-256 证书颁发机构密钥，Let's Encrypt 敦促用户改用 P-384 证书。获取 P-384 证书只需在 ACME 客户端中修改配置（指定 P-384 密钥类型）并强制续期。多数主流客户端如 Certbot、acme.sh 等已将 P-384 设为默认或支持配置，部分客户端则无法支持。修改后需确保所有服务器加载了新证书，并可通过 SSLBoard 等工具扫描验证。

---

## 7. Oxide的的技术评审规范与价值

**原文标题**: Technical Review at Oxide

**原文链接**: [https://rfd.shared.oxide.computer/rfd/0801](https://rfd.shared.oxide.computer/rfd/0801)

本文介绍了Oxide公司的技术评审理念，强调了产出物的重要性。评审的核心价值观包括责任感、团队合作、严谨性、同理心以及多面性与好奇心。评审时的主要考量因素涵盖复杂度、可理解性、风险、鲁棒性与可验证性。最后，文章列举了自我评审、RFD评审、结对评审和异步评审等具体的评审机制，旨在通过团队协作打造高质量的产品。

---

## 8. Mecari —— 日语发音与声调预测工具

**原文标题**: Mecari – Japanese pronunciation and pitch accent predictor

**原文链接**: [https://google.github.io/mecari/](https://google.github.io/mecari/)

本文介绍了一个名为 Mecari 的日语发音与声调预测工具及其相关功能选项。主要内容涵盖输出设置（如平假名处理、省略严格或模糊匹配、显示全部、等价关系、停顿及符号隐藏）、逐字与符号学设置（如标注数字、日期、时间等特殊符号区间）、细粒度对齐（如尽可能将振假名对齐到单个汉字）、声调设置（如复制及特定假名等效处理），以及底层分析机制（包括输入规范化与维特比网格、联合分词与发音网格、声调重音网格等核心技术细节）。

---

## 9. MacBook能感知打字：利用内置运动传感器读取击键

**原文标题**: MacBooks can feel what you type: read keystrokes from the built-in motion sensor

**原文链接**: [https://github.com/ds-kimi/keytremor](https://github.com/ds-kimi/keytremor)

keytremor是一款独立实现的安全研究工具，它能通过MacBook内置的加速计和陀螺仪读取用户的击键内容。在macOS上，任何应用程序无需权限即可高频读取运动传感器数据。每个按键会产生细微振动，结合小型神经网络与语言模型，该工具在未见过的数据测试中可恢复87.9%的字符。这表明硬件运动传感器存在严重的侧信道隐私泄露风险。

---

## 10. 杀死挚爱：你的网络边界必须淘汰

**原文标题**: Kill Your Darlings: Your Network Edge Needs to Go

**原文链接**: [https://taggart-tech.com/edge/](https://taggart-tech.com/edge/)

文章指出，在生成式AI和自动化攻击泛滥的时代，传统的网络边界安全防御已不再管用。黑客如同无孔不入的暴雨，随时寻找漏洞。作者认为，传统的外部网络架构（如防火墙、DMZ、传统VPN等）本质上是制造风险的“风险中心”，且网络设备的漏洞频出。因此，组织必须抛弃对旧架构的迷恋，采用WireGuard等现代技术简化网络，并结合身份验证实施基于身份的访问控制（IBAC）。最后呼吁企业应主动进行架构升级，消除风险中心，迎接零信任时代的挑战，否则将被不留情面地淘汰。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 2 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 3 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 4 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 5 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 6 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 7 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 8 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 9 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 10 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 11 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 12 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 13 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 14 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 15 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 16 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 17 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 18 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 19 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 20 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 21 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 22 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 23 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 24 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 25 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 26 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 27 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 28 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 29 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 30 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 31 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 32 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 33 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 34 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 35 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 36 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 37 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 38 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 39 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 40 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 41 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 42 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 43 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 44 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 45 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 46 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 47 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 48 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 49 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 50 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 51 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 52 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 53 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 54 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 55 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 56 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 57 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 58 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 59 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 60 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 61 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 62 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 63 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 64 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 65 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 66 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 67 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 68 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 69 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 70 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 71 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 72 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 73 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 74 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 75 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 76 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 77 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 78 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 79 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 80 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 81 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 82 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 83 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 84 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 85 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 86 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 87 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 88 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 89 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 90 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 91 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 92 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 93 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 94 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 95 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 96 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 97 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 98 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 99 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 100 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 101 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 102 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 103 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 104 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 105 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 106 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 107 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 108 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 109 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 110 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 111 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 112 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 113 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 114 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 115 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 116 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 117 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 118 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 119 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 120 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 121 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 122 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 123 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 124 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 125 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 126 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 127 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 128 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 129 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 130 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 131 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 132 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 133 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 134 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 135 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 136 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 137 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 138 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 139 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 140 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 141 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 142 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 143 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 144 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 145 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 146 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 147 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 148 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 149 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 150 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 151 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 152 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 153 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 154 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 155 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 156 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 157 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 158 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 159 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 160 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 161 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 162 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 163 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 164 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 165 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 166 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 167 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 168 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 169 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 170 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 171 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 172 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 173 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 174 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 175 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 176 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 177 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 178 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 179 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 180 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 181 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 182 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 183 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 184 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 185 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 186 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 187 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 188 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 189 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 190 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 191 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 192 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 193 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 194 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 195 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 196 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 197 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 198 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 199 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 200 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 201 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 202 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 203 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 204 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 205 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 206 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 207 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 208 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 209 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 210 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 211 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 212 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 213 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 214 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 215 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 216 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 217 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 218 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 219 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 220 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 221 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 222 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 223 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 224 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 225 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 226 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 227 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 228 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 229 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 230 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 231 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 232 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 233 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 234 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 235 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 236 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 237 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 238 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 239 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 240 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 241 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 242 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 243 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 244 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 245 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 246 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 247 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 248 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 249 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 250 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 251 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 252 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 253 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 254 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 255 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 256 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 257 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 258 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 259 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 260 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 261 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 262 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 263 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 264 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 265 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 266 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 267 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 268 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 269 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 270 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 271 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 272 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 273 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 274 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 275 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 276 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 277 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 278 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 279 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 280 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 281 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 282 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 283 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 284 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 285 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 286 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 287 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 288 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 289 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 290 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 291 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 292 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 293 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 294 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 295 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 296 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 297 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 298 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 299 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 300 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 301 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 302 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 303 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 304 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 305 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 306 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 307 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 308 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 309 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 310 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 311 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 312 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 313 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 314 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 315 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 316 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 317 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 318 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 319 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 320 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 321 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 322 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 323 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 324 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 325 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 326 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 327 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 328 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 329 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 330 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 331 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 332 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 333 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 334 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 335 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 336 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 337 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 338 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 339 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 340 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 341 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 342 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 343 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 344 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 345 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 346 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 347 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 348 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 349 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 350 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 351 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 352 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 353 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 354 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 355 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 356 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 357 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 358 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 359 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 360 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 361 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 362 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 363 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 364 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 365 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 366 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 367 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 368 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 369 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 370 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 371 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 372 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 373 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 374 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 375 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 376 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 377 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 378 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 379 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 380 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 381 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 382 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 383 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 384 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 385 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 386 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 387 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 388 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 389 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 390 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 391 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 392 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 393 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 394 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 395 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 396 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 397 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 398 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 399 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 400 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 401 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 402 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 403 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 404 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 405 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 406 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 407 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 408 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 409 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 410 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 411 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 412 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 413 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 414 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 415 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 416 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 417 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 418 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 419 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 420 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 421 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 422 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 423 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 424 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 425 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 426 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 427 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 428 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 429 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 430 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 431 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 432 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 433 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 434 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 435 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 436 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 437 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 438 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 439 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 440 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 441 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 442 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 443 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 444 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 445 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 446 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 447 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 448 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 449 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 450 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 451 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 452 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 453 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 454 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 455 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 456 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 457 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 458 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 459 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 460 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 461 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 462 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 463 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 464 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 465 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 466 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 467 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 468 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 469 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 470 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 471 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 472 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 473 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 474 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 475 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 476 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 477 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 478 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 479 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 480 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 481 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 482 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 483 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 484 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 485 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 486 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 487 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 488 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 489 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 490 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 491 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 492 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 493 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 494 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 495 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 496 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 497 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 498 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 499 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 500 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 501 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 502 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 503 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 504 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 505 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 506 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 507 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 508 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 509 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 510 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 511 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 512 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 513 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 514 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 515 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 516 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 517 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 518 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 519 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 520 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 521 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 522 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 523 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 524 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 525 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 526 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 527 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 528 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 529 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 530 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 531 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 532 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 533 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 534 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 535 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 536 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 537 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 538 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 539 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 540 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 541 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 542 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 543 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 544 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 545 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 546 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 547 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 548 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 549 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 550 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 551 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 552 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 553 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 554 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 555 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 556 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 557 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 558 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 559 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 560 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 561 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 562 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 563 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 564 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 565 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 566 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 567 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 568 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 569 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 570 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 571 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 572 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 573 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 574 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 575 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 576 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 577 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 578 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 579 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 580 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 581 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 582 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 583 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 584 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 585 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 586 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 587 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 588 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 589 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 590 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 591 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 592 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 593 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 594 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 595 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 596 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 597 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 598 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 599 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 600 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 601 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 602 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 603 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 604 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 605 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 606 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 607 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 608 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 609 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 610 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 611 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 612 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 613 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 614 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 615 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 616 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 617 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 618 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 619 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 620 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 621 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 622 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 623 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 624 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 625 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 626 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
