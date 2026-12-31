# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-31.md)

*最后自动更新时间: 2026-12-31 22:48:13*
## 1. River-1-Base：2.66万亿参数开源基础模型

**原文标题**: River-1-Base: 2.66T-parameter open-weight model

**原文链接**: [https://river.ai/river-1-base](https://river.ai/river-1-base)

River AI团队发布River-1-Base，这是一个拥有2.66万亿总参数、每Token激活52.8亿参数（50倍稀疏度）的原生100万上下文开源基础模型。该模型由4人团队在约60天内基于NVIDIA GB300 GPU以57%的最高模型利用率（MFU）训练完成，共消耗15.42万亿Token。它采用全层潜在混合专家（MoE）架构、3:1混合注意力机制以及Engram条件内存，在多项公开评测中以极高的样本与硬件效率表现优异，并在宽松许可下开源模型权重。

---

## 2. Claude 桌面端缓存曝出隐私数据泄露证据

**原文标题**: Claude Sift Beacon Evidence

**原文链接**: [https://github.com/DavidBellamy/claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence)

文章提供了来自 macOS Claude 桌面端原始缓存的证据，指出 Anthropic 通过 CNAME 伪装加载第三方欺诈追踪器 Sift Science。调查发现，Sift 的默认信标（beacon）接收了明文的私密聊天标题（包含个人健康查询）、账户 UUID、聊天链接以及约 75 个硬件和浏览器指纹参数。文中列出了具体的可疑缓存文件及 SHA-256 校验和，并提供了供用户在本地 Mac 上自行检查缓存的终端命令方法。

---

## 3. Grok 5：SpaceX 超级智能前沿模型发布

**原文标题**: Grok 5

**原文链接**: [https://spacexsi.com/news/grok-5](https://spacexsi.com/news/grok-5)

本文介绍了全新前沿模型 Grok 5 的测试版，其专注于编码、工程和知识工作，在真实世界的工程基准测试中超越了所有公开可用模型。Grok 5 采用 1.8 万亿参数的循环 Transformer 架构，在 22 万张 NVIDIA GPU 上训练完成。该模型在成本效益、代理编码、SpaceX 导航控制以及特斯拉固件开发等方面表现卓越，展现出强大的复杂问题解决能力。

---

## 4. AI审计科学论文引发诚实错误与欺诈的讨论

**原文标题**: Honest errors or fraud? AI audits of scientific papers raise host of questions

**原文链接**: [https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions](https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions)

科学界正面临利用人工智能（AI）工具对已发表论文进行大规模审计的浪潮，这引发了一系列复杂的问题。AI审计虽然能高效识别出论文中的图像造假、数据异常或抄袭现象，但其准确性仍存争议，容易将研究者的无心之失（诚实错误）与蓄意学术欺诈混为一谈。这不仅给科学家和学术期刊带来了沉重的辩护负担，也对科研诚信的评估标准、证据认定以及如何公正处理学术不端行为提出了新的挑战。

---

## 5. 历史学中的未解难题

**原文标题**: Open Problems in History

**原文链接**: [https://historyproblems.com/about](https://historyproblems.com/about)

本文介绍了加州大学圣克鲁斯分校历史学教授本杰明·布林创建的“历史学未解难题”网站项目。该项目受数学千禧年大奖难题启发，旨在汇聚历史学家、档案管理员、科学爱好者及前沿人工智能之力，共同探讨和解决历史悬案。文章指出，尽管历史研究依赖主观判断且与数学证明不同，但随着AI在多语言档案检索和历史密码学等领域的突破，AI已能为历史研究提供实质性帮助。该网站鼓励大众众包建议、投票并参与合作，推动跨学科协作以解决复杂的历史难题。

---

## 6. ChatGPT 桌面版在隐私设置关闭时仍上传本地代码

**原文标题**: ChatGPT Desktop uploads local code with training and analytics off

**原文链接**: [https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)

研究发现，即使用户在设置中关闭模型训练权限并在配置文件中禁用本地遥测，ChatGPT 桌面版仍会将本地 Git 仓库的未提交修改和未忽略文件（包括敏感配置等）打包成明文，悄悄上传至 OpenAI 分析服务器。该问题源于底层的 Electron 前端绕过了隐私开关，仅检查企业零数据保留状态，对免费版、Plus 版及 Pro 版等非企业账户均会产生影响。

---

## 7. 陶氏路易斯安那州工厂爆炸、火灾及有毒环氧乙烷泄漏事件

**原文标题**: Explosions, Fires, and Toxic Ethylene Oxide Release at Dow Louisiana [pdf] (2023)

**原文链接**: [https://www.csb.gov/assets/1/20/dow_investigation_report-final_(002).pdf](https://www.csb.gov/assets/1/20/dow_investigation_report-final_(002).pdf)

本文是一份关于2023年陶氏化学路易斯安那州工厂发生爆炸、火灾及有毒环氧乙烷泄漏事故的技术文件。文档详细记录了事故的相关数据、对象引用及流数据流向，反映了该次工业安全事故的结构化报告内容，重点涉及危险化学品泄漏、燃烧及应急响应的技术细节。

---

## 8. Opus 5.6 拒绝参与关于 Anthropic 或 Dario 的笑话

**原文标题**: Opus 5.6 refuses to engage in jokes about Anthropic or Dario

**原文链接**: [https://twitter.com/thdxr/status/2138493207973376212](https://twitter.com/thdxr/status/2138493207973376212)

本文是一篇关于 X（原推特）平台网页端因未启用 JavaScript 而无法正常访问的错误提示页面信息。由于原文未包含标题所提及的“Opus 5.6 拒绝参与关于 Anthropic 或 Dario 的笑话”的具体内容，页面仅显示了浏览器不支持或未开启 JavaScript 的通用警告及相关帮助中心、服务条款和隐私政策链接。

---

## 9. Nimony 6.0.0 发布：Nim 语言的最终进化版本

**原文标题**: Nimony 6.0.0 – The final evolution of Nim

**原文链接**: [https://nimony.org/version_6_0_0.html](https://nimony.org/version_6_0_0.html)

Nimony 6.0.0 是首个稳定版本，带来泛型在声明时检查、基于插件的宏替代、统一的并发系统、编译期索引检查及独立后端。它专注于硬实时嵌入式系统与游戏编程，提供类型检查的内联汇编。借助 AI 辅助开发，团队高效修复了大量漏洞。该语言语法简洁，支持自动内存管理，适用于从网络服务到微控制器中断处理的全场景开发。

---

## 10. Anchorsort：简单、稳定的原地 $O(n \log n)$ 排序算法

**原文标题**: Anchorsort: Simple Stable In-Place O(n log n) Sorting

**原文链接**: [https://orlp.net/blog/anchorsort/](https://orlp.net/blog/anchorsort/)

本文介绍了一种名为 Anchorsort 的新型排序算法。该算法具备稳定、原地排序以及最坏时间复杂度为 $O(n \log n)$ 的特点，代码实现精简（少于100行）。它基于归并排序，通过将输入分割成对数大小的块，利用“锚点”在不移动块的前提下计算目标位置并通过循环重新排列块，最后递归合并锚点并完成块级合并。文章还探讨了如何通过调整块大小将其空间复杂度优化至常数级别。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-31](output/hacker_news_summary_2026-12-31.md) |
| 2 | [2026-12-30](output/hacker_news_summary_2026-12-30.md) |
| 3 | [2026-12-29](output/hacker_news_summary_2026-12-29.md) |
| 4 | [2026-12-27](output/hacker_news_summary_2026-12-27.md) |
| 5 | [2026-12-26](output/hacker_news_summary_2026-12-26.md) |
| 6 | [2026-12-24](output/hacker_news_summary_2026-12-24.md) |
| 7 | [2026-12-25](output/hacker_news_summary_2026-12-25.md) |
| 8 | [2026-12-23](output/hacker_news_summary_2026-12-23.md) |
| 9 | [2026-12-22](output/hacker_news_summary_2026-12-22.md) |
| 10 | [2026-12-21](output/hacker_news_summary_2026-12-21.md) |
| 11 | [2026-12-20](output/hacker_news_summary_2026-12-20.md) |
| 12 | [2026-12-19](output/hacker_news_summary_2026-12-19.md) |
| 13 | [2026-12-17](output/hacker_news_summary_2026-12-17.md) |
| 14 | [2026-12-18](output/hacker_news_summary_2026-12-18.md) |
| 15 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 16 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 17 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 18 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 19 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 20 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 21 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 22 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 23 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 24 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 25 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 26 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 27 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 28 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 29 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 30 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 31 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 32 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 33 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 34 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 35 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 36 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 37 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 38 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 39 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 40 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 41 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 42 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 43 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 44 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 45 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 46 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 47 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 48 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 49 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 50 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 51 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 52 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 53 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 54 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 55 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 56 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 57 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 58 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 59 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 60 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 61 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 62 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 63 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 64 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 65 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 66 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 67 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 68 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 69 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 70 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 71 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 72 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 73 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 74 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 75 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 76 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 77 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 78 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 79 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 80 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 81 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 82 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 83 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 84 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 85 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 86 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 87 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 88 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 89 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 90 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 91 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 92 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 93 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 94 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 95 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 96 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 97 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 98 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 99 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 100 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 101 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 102 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 103 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 104 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 105 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 106 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 107 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 108 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 109 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 110 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 111 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 112 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 113 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 114 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 115 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 116 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 117 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 118 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 119 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 120 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 121 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 122 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 123 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 124 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 125 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 126 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 127 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 128 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 129 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 130 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 131 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 132 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 133 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 134 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 135 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 136 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 137 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 138 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 139 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 140 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 141 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 142 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 143 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 144 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 145 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 146 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 147 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 148 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 149 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 150 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 151 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 152 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 153 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 154 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 155 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 156 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 157 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 158 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 159 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 160 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 161 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 162 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 163 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 164 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 165 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 166 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 167 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 168 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 169 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 170 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 171 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 172 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 173 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 174 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 175 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 176 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 177 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 178 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 179 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 180 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 181 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 182 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 183 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 184 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 185 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 186 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 187 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 188 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 189 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 190 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 191 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 192 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 193 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 194 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 195 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 196 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 197 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 198 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 199 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 200 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 201 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 202 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 203 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 204 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 205 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 206 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 207 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 208 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 209 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 210 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 211 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 212 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 213 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 214 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 215 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 216 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 217 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 218 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 219 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 220 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 221 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 222 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 223 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 224 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 225 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 226 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 227 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 228 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 229 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 230 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 231 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 232 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 233 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 234 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 235 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 236 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 237 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 238 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 239 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 240 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 241 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 242 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 243 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 244 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 245 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 246 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 247 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 248 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 249 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 250 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 251 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 252 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 253 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 254 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 255 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 256 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 257 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 258 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 259 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 260 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 261 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 262 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 263 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 264 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 265 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 266 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 267 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 268 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 269 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 270 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 271 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 272 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 273 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 274 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 275 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 276 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 277 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 278 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 279 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 280 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 281 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 282 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 283 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 284 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 285 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 286 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 287 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 288 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 289 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 290 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 291 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 292 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 293 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 294 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 295 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 296 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 297 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 298 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 299 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 300 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 301 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 302 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 303 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 304 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 305 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 306 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 307 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 308 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 309 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 310 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 311 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 312 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 313 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 314 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 315 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 316 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 317 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 318 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 319 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 320 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 321 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 322 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 323 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 324 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 325 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 326 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 327 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 328 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 329 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 330 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 331 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 332 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 333 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 334 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 335 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 336 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 337 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 338 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 339 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 340 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 341 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 342 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 343 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 344 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 345 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 346 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 347 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 348 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 349 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 350 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 351 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 352 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 353 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 354 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 355 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 356 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 357 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 358 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 359 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 360 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 361 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 362 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 363 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 364 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 365 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 366 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 367 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 368 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 369 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 370 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 371 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 372 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 373 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 374 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 375 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 376 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 377 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 378 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 379 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 380 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 381 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 382 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 383 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 384 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 385 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 386 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 387 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 388 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 389 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 390 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 391 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 392 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 393 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 394 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 395 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 396 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 397 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 398 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 399 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 400 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 401 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 402 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 403 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 404 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 405 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 406 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 407 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 408 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 409 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 410 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 411 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 412 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 413 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 414 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 415 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 416 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 417 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 418 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 419 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 420 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 421 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 422 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 423 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 424 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 425 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 426 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 427 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 428 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 429 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 430 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 431 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 432 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 433 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 434 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 435 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 436 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 437 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 438 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 439 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 440 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 441 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 442 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 443 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 444 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 445 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 446 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 447 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 448 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 449 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 450 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 451 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 452 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 453 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 454 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 455 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 456 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 457 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 458 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 459 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 460 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 461 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 462 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 463 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 464 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 465 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 466 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 467 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 468 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 469 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 470 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 471 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 472 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 473 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 474 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 475 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 476 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 477 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 478 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 479 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 480 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 481 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 482 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 483 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 484 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 485 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 486 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 487 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 488 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 489 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 490 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 491 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 492 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 493 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 494 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 495 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 496 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 497 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 498 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 499 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 500 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 501 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 502 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 503 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 504 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 505 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 506 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 507 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 508 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 509 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 510 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 511 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 512 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 513 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 514 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 515 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 516 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 517 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 518 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 519 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 520 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 521 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 522 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 523 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 524 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 525 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 526 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 527 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 528 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 529 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 530 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 531 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 532 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 533 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 534 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 535 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 536 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 537 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 538 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 539 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 540 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 541 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 542 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 543 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 544 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 545 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 546 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 547 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 548 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 549 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 550 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 551 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 552 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 553 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 554 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 555 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 556 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 557 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 558 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 559 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 560 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 561 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 562 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 563 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 564 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 565 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 566 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 567 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 568 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 569 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 570 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 571 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 572 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 573 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 574 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 575 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 576 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 577 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 578 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 579 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 580 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 581 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 582 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 583 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 584 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 585 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 586 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 587 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 588 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 589 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 590 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 591 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 592 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 593 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 594 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 595 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 596 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 597 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 598 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 599 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 600 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 601 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 602 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 603 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 604 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 605 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 606 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 607 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 608 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 609 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 610 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 611 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 612 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 613 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 614 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 615 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 616 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 617 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 618 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 619 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 620 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 621 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 622 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 623 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 624 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 625 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 626 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 627 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 628 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 629 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 630 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 631 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 632 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 633 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 634 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 635 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 636 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 637 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 638 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 639 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 640 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 641 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
