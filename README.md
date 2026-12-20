# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-20.md)

*最后自动更新时间: 2026-12-20 20:43:40*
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

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-20](output/hacker_news_summary_2026-12-20.md) |
| 2 | [2026-12-17](output/hacker_news_summary_2026-12-17.md) |
| 3 | [2026-12-18](output/hacker_news_summary_2026-12-18.md) |
| 4 | [2026-12-19](output/hacker_news_summary_2026-12-19.md) |
| 5 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 6 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 7 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 8 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 9 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 10 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 11 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 12 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 13 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 14 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 15 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 16 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 17 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 18 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 19 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 20 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 21 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 22 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 23 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 24 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 25 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 26 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 27 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 28 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 29 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 30 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 31 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 32 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 33 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 34 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 35 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 36 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 37 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 38 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 39 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 40 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 41 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 42 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 43 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 44 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 45 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 46 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 47 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 48 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 49 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 50 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 51 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 52 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 53 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 54 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 55 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 56 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 57 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 58 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 59 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 60 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 61 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 62 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 63 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 64 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 65 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 66 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 67 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 68 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 69 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 70 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 71 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 72 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 73 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 74 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 75 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 76 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 77 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 78 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 79 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 80 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 81 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 82 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 83 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 84 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 85 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 86 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 87 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 88 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 89 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 90 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 91 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 92 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 93 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 94 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 95 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 96 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 97 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 98 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 99 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 100 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 101 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 102 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 103 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 104 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 105 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 106 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 107 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 108 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 109 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 110 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 111 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 112 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 113 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 114 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 115 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 116 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 117 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 118 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 119 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 120 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 121 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 122 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 123 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 124 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 125 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 126 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 127 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 128 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 129 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 130 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 131 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 132 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 133 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 134 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 135 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 136 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 137 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 138 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 139 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 140 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 141 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 142 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 143 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 144 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 145 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 146 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 147 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 148 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 149 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 150 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 151 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 152 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 153 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 154 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 155 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 156 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 157 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 158 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 159 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 160 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 161 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 162 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 163 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 164 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 165 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 166 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 167 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 168 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 169 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 170 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 171 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 172 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 173 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 174 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 175 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 176 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 177 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 178 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 179 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 180 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 181 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 182 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 183 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 184 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 185 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 186 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 187 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 188 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 189 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 190 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 191 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 192 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 193 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 194 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 195 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 196 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 197 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 198 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 199 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 200 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 201 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 202 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 203 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 204 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 205 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 206 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 207 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 208 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 209 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 210 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 211 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 212 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 213 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 214 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 215 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 216 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 217 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 218 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 219 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 220 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 221 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 222 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 223 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 224 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 225 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 226 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 227 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 228 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 229 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 230 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 231 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 232 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 233 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 234 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 235 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 236 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 237 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 238 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 239 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 240 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 241 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 242 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 243 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 244 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 245 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 246 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 247 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 248 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 249 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 250 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 251 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 252 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 253 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 254 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 255 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 256 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 257 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 258 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 259 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 260 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 261 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 262 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 263 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 264 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 265 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 266 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 267 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 268 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 269 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 270 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 271 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 272 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 273 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 274 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 275 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 276 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 277 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 278 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 279 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 280 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 281 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 282 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 283 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 284 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 285 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 286 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 287 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 288 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 289 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 290 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 291 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 292 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 293 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 294 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 295 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 296 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 297 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 298 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 299 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 300 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 301 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 302 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 303 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 304 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 305 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 306 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 307 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 308 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 309 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 310 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 311 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 312 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 313 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 314 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 315 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 316 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 317 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 318 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 319 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 320 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 321 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 322 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 323 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 324 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 325 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 326 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 327 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 328 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 329 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 330 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 331 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 332 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 333 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 334 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 335 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 336 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 337 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 338 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 339 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 340 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 341 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 342 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 343 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 344 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 345 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 346 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 347 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 348 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 349 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 350 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 351 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 352 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 353 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 354 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 355 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 356 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 357 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 358 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 359 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 360 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 361 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 362 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 363 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 364 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 365 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 366 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 367 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 368 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 369 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 370 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 371 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 372 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 373 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 374 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 375 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 376 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 377 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 378 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 379 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 380 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 381 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 382 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 383 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 384 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 385 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 386 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 387 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 388 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 389 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 390 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 391 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 392 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 393 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 394 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 395 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 396 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 397 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 398 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 399 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 400 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 401 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 402 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 403 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 404 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 405 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 406 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 407 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 408 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 409 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 410 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 411 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 412 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 413 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 414 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 415 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 416 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 417 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 418 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 419 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 420 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 421 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 422 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 423 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 424 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 425 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 426 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 427 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 428 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 429 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 430 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 431 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 432 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 433 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 434 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 435 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 436 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 437 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 438 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 439 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 440 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 441 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 442 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 443 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 444 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 445 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 446 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 447 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 448 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 449 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 450 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 451 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 452 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 453 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 454 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 455 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 456 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 457 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 458 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 459 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 460 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 461 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 462 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 463 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 464 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 465 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 466 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 467 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 468 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 469 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 470 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 471 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 472 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 473 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 474 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 475 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 476 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 477 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 478 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 479 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 480 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 481 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 482 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 483 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 484 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 485 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 486 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 487 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 488 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 489 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 490 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 491 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 492 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 493 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 494 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 495 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 496 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 497 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 498 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 499 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 500 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 501 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 502 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 503 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 504 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 505 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 506 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 507 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 508 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 509 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 510 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 511 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 512 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 513 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 514 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 515 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 516 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 517 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 518 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 519 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 520 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 521 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 522 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 523 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 524 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 525 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 526 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 527 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 528 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 529 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 530 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 531 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 532 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 533 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 534 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 535 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 536 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 537 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 538 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 539 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 540 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 541 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 542 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 543 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 544 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 545 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 546 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 547 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 548 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 549 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 550 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 551 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 552 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 553 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 554 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 555 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 556 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 557 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 558 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 559 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 560 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 561 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 562 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 563 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 564 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 565 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 566 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 567 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 568 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 569 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 570 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 571 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 572 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 573 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 574 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 575 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 576 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 577 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 578 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 579 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 580 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 581 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 582 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 583 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 584 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 585 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 586 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 587 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 588 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 589 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 590 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 591 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 592 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 593 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 594 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 595 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 596 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 597 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 598 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 599 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 600 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 601 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 602 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 603 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 604 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 605 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 606 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 607 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 608 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 609 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 610 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 611 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 612 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 613 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 614 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 615 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 616 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 617 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 618 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 619 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 620 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 621 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 622 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 623 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 624 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 625 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 626 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 627 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 628 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 629 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 630 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 631 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
