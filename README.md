# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-16.md)

*最后自动更新时间: 2026-12-16 23:38:11*
## 1. 安娜档案的终结

**原文标题**: The end of Anna's Archive

**原文链接**: [https://annas-archive.gl/](https://annas-archive.gl/)

由于执法行动，安娜档案（Anna's Archive）团队失去了服务器访问权限，无法继续运营，这很可能是该项目的终结。大部分数据已被志愿者和部分公司备份，团队将利用剩余资金探索长期保存方案。目前无法退还捐赠，若未来恢复运营将尽力兑现会员权益。团队呼吁公众认准官方PGP公钥，切勿轻信冒名顶替者。感谢多年来的支持，志愿者团队正致力于确保人类遗产的保存努力不会付诸东流。

---

## 2. 拥有你的手机计划

**原文标题**: Own Your Phone Initiative

**原文链接**: [https://www.ownyourphone.org/](https://www.ownyourphone.org/)

该计划提出在所有硬件上实现无条件引导加载程序（Bootloader）的解锁与使用自定义密钥重新锁定功能，全程无需制造商授权，且不会导致保修失效。

---

## 3. Gemini Live 1 与 Gemini Live Duplex 1 发布

**原文标题**: Gemini Live 1 and Gemini Live Duplex 1

**原文链接**: [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

谷歌今日发布 Gemini Live 1 与 Gemini Live Duplex 1，开创自然实时音视频对话新前沿。Gemini Live Duplex 1 是首个全双工模型，能同时看、听、说，支持自然协作与主动倾听；Gemini Live 1 则针对全球生产级语音代理升级，支持超70种语言及2000多种声音，多语言任务完成度显著提升。两款模型现已登陆 Google AI Studio 与 Gemini 应用。

---

## 4. iOS中点击“不允许”仍可访问相机漏洞解析

**原文标题**: Tapping Don't Allow did not stop an app from accessing camera in iOS

**原文链接**: [https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/)

本文介绍了一个iOS系统中的安全漏洞，该漏洞允许被拒绝相机权限的沙盒应用绕过限制。概念验证（PoC）应用通过获取并使用苹果“测量”应用（Measure）的相机源令牌（sourceToken），欺骗相机守护进程借用“测量”应用的权限来接收实时相机画面，且整个过程中不触发绿色相机指示灯。苹果已在iOS 27.2及多个版本的更新中修复了此问题，通过在令牌查找时增加发送应用的审计令牌验证机制，确保只有所有者应用才能访问其相机源。

---

## 5. Redis 确认遭黑客攻击：26个数据库备份被窃

**原文标题**: Redis confirms breach: 8.4 MB of backups from 26 customer databases taken

**原文链接**: [https://redis.io/blog/security-incident-redis-development-systems-122026/](https://redis.io/blog/security-incident-redis-development-systems-122026/)

Redis 官方确认遭遇安全事件，攻击者利用受损的 GitHub 令牌在内部及公共仓库中运行恶意工作流，泄露了部分凭据。事件导致来自第三方服务的 26 个入门级 Redis 数据库、共计 8.4 MB 的备份数据被盗。官方已撤销相关令牌、隔离受影响系统并禁用 GitHub Actions。目前暂无证据表明官方软件包或 Docker 镜像遭到篡改，官方已向受影响客户发出直接通知并更新了签名密钥。

---

## 6. Xorg-Server 26.1.0 发布

**原文标题**: Xorg-Server 26.1.0

**原文链接**: [https://lists.x.org/archives/xorg-announce/2026-December/003775.html](https://lists.x.org/archives/xorg-announce/2026-December/003775.html)

Alan Coopersmith 宣布发布 X.Org Xservers 26.1.0，这是自五年前上一个主要版本以来的首次重大更新。该版本包含所有非 Xwayland 服务器，包括 Xorg、Xephyr、Xnest、Xvfb、Xwin 及 Xquartz。建议构建时配合 libpciaccess 0.19 或更高版本。新版本修复了多项漏洞，改进了 Xquartz 的无根窗口渲染、辅助功能支持及 macOS 兼容性，并引入了类型安全的溢出检查器等内容。

---

## 7. 人工智能削弱了数十年的有效问题解决研究

**原文标题**: AI undermines decades of research on effective problem solving

**原文链接**: [https://www.fast.ai/posts/2026-12-09-problem-finding/](https://www.fast.ai/posts/2026-12-09-problem-finding/)

本文指出当前人工智能的发展轨迹与数十年的有效问题解决研究相矛盾。解决难题最难的部分并非求解，而是发现和构建正确的问题。艺术、分子生物学和工业设计领域的研究表明，人类通过探索不断演化问题与解决方案。然而，当前AI行业过度聚焦于自动化，采用预设约束直接输出解决方案，忽视了人机协作和“问题发现”的重要性。作者呼吁AI应转向增强人类能力、支持协作的多元发展路径。

---

## 8. Muse Ember 1.1 发布

**原文标题**: Muse Ember 1.1

**原文链接**: [https://dev.meta.ai/models/muse-ember](https://dev.meta.ai/models/muse-ember)

Muse Ember 1.1 是 Meta 推出的最小、最具成本效益的多模态模型，专为高容量智能体工作流打造。它支持文本、图像、音频和视频原生处理，擅长多步骤自动化、代码编写及文档提取。该模型可与 Muse Wonder 和 Muse Spark 搭配使用，满足不同任务复杂度需求。测试显示其在速度、准确性和Token效率上表现优异，适用于企业级内容处理及高吞吐量智能体工作负载。

---

## 9. Alpöge–Anon–Claude 之外的更多定理验证

**原文标题**: Further theorems beyond the 41 dropped by Alpöge–Anon–Claude

**原文链接**: [https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html)

本文介绍了由安德鲁·萨瑟兰使用 Claude Code 对 Alpöge-Anonymous-Claude Lean 证明中未发布的更多定理进行的验证工作。仓库
的 README 列出了 62 个未公开发表的定理，其中 60 个通过了基于 Mathlib 的独立编译、桥接验证以及包括 Lean 默认内核、paranoid 内核和 nanoda 在内的多重严格检查。所有 480 项检查均顺利通过，涵盖了动力学高度差、椭圆挠率多项式界、渐近费马猜想及布奇乘法可定义性等多个重要数学领域的结果。

---

## 10. 美光与苹果扩大合作，生产美国制造内存

**原文标题**: Micron and Apple expand partnership with American-made memory

**原文链接**: [https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)

美光科技与苹果公司宣布达成一系列战略协议，进一步扩大长期合作。双方将合作开发集成至苹果自主研发的5G蜂窝调制解调器中的内存解决方案。该合作涉及约85亿美元的直接财务承诺，用于采购美光位于弗吉尼亚州马纳萨斯工厂的内存产品。这些产品将采用美光1α制程技术制造，预计2028年开始生产并持续到2030年以后。美光将投资超10亿美元扩展马纳萨斯工厂产能，以支持苹果在美国构建端到端半导体供应链的目标。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 2 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 3 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 4 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 5 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 6 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 7 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 8 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 9 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 10 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 11 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 12 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 13 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 14 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 15 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 16 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 17 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 18 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 19 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 20 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 21 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 22 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 23 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 24 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 25 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 26 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 27 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 28 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 29 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 30 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 31 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 32 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 33 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 34 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 35 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 36 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 37 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 38 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 39 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 40 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 41 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 42 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 43 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 44 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 45 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 46 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 47 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 48 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 49 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 50 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 51 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 52 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 53 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 54 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 55 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 56 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 57 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 58 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 59 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 60 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 61 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 62 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 63 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 64 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 65 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 66 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 67 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 68 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 69 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 70 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 71 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 72 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 73 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 74 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 75 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 76 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 77 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 78 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 79 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 80 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 81 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 82 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 83 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 84 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 85 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 86 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 87 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 88 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 89 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 90 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 91 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 92 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 93 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 94 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 95 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 96 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 97 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 98 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 99 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 100 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 101 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 102 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 103 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 104 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 105 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 106 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 107 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 108 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 109 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 110 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 111 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 112 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 113 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 114 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 115 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 116 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 117 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 118 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 119 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 120 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 121 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 122 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 123 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 124 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 125 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 126 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 127 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 128 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 129 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 130 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 131 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 132 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 133 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 134 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 135 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 136 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 137 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 138 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 139 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 140 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 141 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 142 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 143 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 144 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 145 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 146 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 147 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 148 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 149 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 150 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 151 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 152 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 153 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 154 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 155 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 156 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 157 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 158 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 159 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 160 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 161 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 162 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 163 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 164 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 165 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 166 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 167 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 168 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 169 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 170 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 171 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 172 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 173 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 174 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 175 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 176 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 177 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 178 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 179 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 180 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 181 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 182 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 183 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 184 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 185 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 186 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 187 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 188 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 189 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 190 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 191 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 192 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 193 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 194 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 195 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 196 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 197 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 198 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 199 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 200 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 201 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 202 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 203 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 204 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 205 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 206 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 207 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 208 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 209 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 210 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 211 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 212 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 213 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 214 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 215 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 216 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 217 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 218 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 219 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 220 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 221 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 222 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 223 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 224 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 225 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 226 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 227 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 228 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 229 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 230 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 231 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 232 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 233 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 234 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 235 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 236 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 237 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 238 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 239 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 240 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 241 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 242 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 243 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 244 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 245 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 246 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 247 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 248 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 249 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 250 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 251 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 252 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 253 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 254 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 255 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 256 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 257 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 258 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 259 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 260 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 261 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 262 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 263 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 264 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 265 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 266 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 267 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 268 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 269 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 270 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 271 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 272 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 273 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 274 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 275 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 276 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 277 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 278 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 279 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 280 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 281 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 282 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 283 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 284 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 285 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 286 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 287 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 288 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 289 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 290 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 291 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 292 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 293 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 294 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 295 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 296 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 297 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 298 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 299 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 300 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 301 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 302 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 303 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 304 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 305 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 306 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 307 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 308 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 309 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 310 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 311 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 312 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 313 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 314 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 315 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 316 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 317 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 318 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 319 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 320 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 321 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 322 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 323 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 324 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 325 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 326 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 327 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 328 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 329 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 330 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 331 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 332 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 333 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 334 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 335 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 336 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 337 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 338 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 339 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 340 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 341 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 342 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 343 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 344 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 345 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 346 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 347 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 348 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 349 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 350 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 351 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 352 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 353 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 354 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 355 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 356 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 357 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 358 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 359 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 360 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 361 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 362 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 363 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 364 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 365 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 366 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 367 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 368 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 369 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 370 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 371 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 372 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 373 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 374 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 375 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 376 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 377 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 378 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 379 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 380 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 381 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 382 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 383 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 384 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 385 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 386 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 387 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 388 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 389 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 390 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 391 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 392 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 393 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 394 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 395 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 396 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 397 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 398 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 399 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 400 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 401 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 402 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 403 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 404 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 405 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 406 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 407 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 408 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 409 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 410 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 411 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 412 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 413 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 414 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 415 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 416 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 417 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 418 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 419 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 420 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 421 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 422 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 423 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 424 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 425 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 426 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 427 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 428 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 429 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 430 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 431 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 432 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 433 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 434 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 435 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 436 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 437 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 438 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 439 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 440 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 441 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 442 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 443 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 444 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 445 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 446 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 447 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 448 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 449 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 450 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 451 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 452 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 453 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 454 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 455 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 456 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 457 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 458 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 459 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 460 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 461 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 462 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 463 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 464 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 465 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 466 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 467 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 468 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 469 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 470 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 471 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 472 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 473 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 474 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 475 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 476 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 477 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 478 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 479 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 480 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 481 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 482 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 483 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 484 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 485 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 486 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 487 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 488 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 489 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 490 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 491 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 492 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 493 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 494 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 495 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 496 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 497 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 498 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 499 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 500 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 501 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 502 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 503 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 504 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 505 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 506 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 507 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 508 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 509 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 510 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 511 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 512 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 513 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 514 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 515 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 516 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 517 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 518 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 519 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 520 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 521 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 522 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 523 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 524 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 525 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 526 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 527 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 528 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 529 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 530 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 531 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 532 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 533 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 534 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 535 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 536 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 537 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 538 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 539 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 540 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 541 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 542 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 543 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 544 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 545 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 546 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 547 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 548 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 549 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 550 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 551 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 552 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 553 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 554 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 555 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 556 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 557 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 558 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 559 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 560 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 561 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 562 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 563 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 564 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 565 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 566 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 567 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 568 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 569 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 570 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 571 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 572 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 573 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 574 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 575 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 576 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 577 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 578 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 579 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 580 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 581 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 582 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 583 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 584 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 585 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 586 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 587 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 588 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 589 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 590 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 591 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 592 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 593 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 594 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 595 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 596 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 597 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 598 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 599 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 600 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 601 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 602 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 603 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 604 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 605 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 606 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 607 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 608 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 609 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 610 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 611 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 612 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 613 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 614 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 615 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 616 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 617 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 618 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 619 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 620 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 621 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 622 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 623 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 624 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 625 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 626 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 627 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
