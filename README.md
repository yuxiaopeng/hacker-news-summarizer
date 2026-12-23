# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-23.md)

*最后自动更新时间: 2026-12-23 22:07:04*
## 1. Shellvetica 字体操作系统

**原文标题**: Shellvetica

**原文链接**: [https://eieio.games/shellvetica/](https://eieio.games/shellvetica/)

Shellvetica 是一个运行在字体中的现代、便携、类 Unix 操作系统，利用 TrueType 整形技术实现。它支持基本数据处理、文本编辑及 Unix 文件权限规范，完全通过字体文件分发，无需 JavaScript。用户在支持的文本编辑器或浏览器中选择该字体并输入特定指令即可使用。部分功能在 Windows 等非 Unix 系统上可能无法运行，用户可通过指定邮箱反馈漏洞。

---

## 2. 追踪 Hacker News 对人工智能实验室及其模型的舆论情感

**原文标题**: Show HN: Tracking HN sentiment on AI labs and their models

**原文链接**: [https://www.adriankrebs.ch/hn-lab-sentiment/](https://www.adriankrebs.ch/hn-lab-sentiment/)

本文展示了Hacker News上关于各大人工智能实验室及其模型的评论情感与讨论热度。内容涵盖各实验室的净情感得分、负面与正面评价占比及讨论量，并按模型梳理了用户评价、发布日期、代际变化以及输入输出价格等详细数据，反映了开发者和用户对不同AI公司及具体模型的实时反馈与态度变化。

---

## 3. 我们正在进入软件奇点

**原文标题**: We are entering the software singularity

**原文链接**: [https://borischerny.com/ai/2026/12/21/software-singularity.html](https://borischerny.com/ai/2026/12/21/software-singularity.html)

本文指出软件开发正经历自1948年以来的第三次重大范式转变。随着大语言模型和AI代理的发展，编程的阻力（交易成本）呈指数级下降，人类逐渐从手动编写代码转向通过自然语言提示词来构建程序
。文章结合Anthropic等公司的实践指出，目前AI已能编写绝大部分代码，软件开发的效率和产出大幅提升，小型团队甚至个人即可快速构建复杂的系统。作者认为，软件开发的瓶颈已不再是代码编写，而是人类构思未来产品的想象力。我们正在进入“软件奇点”——即软件构建的速度快于规划速度的时代。

---

## 4. 逆向工程20世纪80年代的圣诞音乐芯片

**原文标题**: Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)

**原文链接**: [http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html)

本文对20世纪80年代经典的UM66T圣诞旋律芯片进行了开封与逆向工程分析。这款芯片采用简单的CMOS工艺制造，集成了RC振荡器、ROM、线性反馈移位寄存器及计数器等极简电路设计。通过内置的旋律ROM、音阶ROM和节拍发生器，仅需外接电池和扬声器即可循环播放节日乐曲。尽管音准有所偏差，但它展示了早期微电子技术如何在极其有限的资源下实现复杂的音乐播放功能。

---

## 5. 用普通 Rust 击败优化版 CUDA

**原文标题**: Beating optimized CUDA with ordinary Rust

**原文链接**: [https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/)

本文介绍了 VectorWare 如何将
 Rust 标准库、异步、线程和 SIMD 引入 GPU，使得普通的 Rust 代码无需修改或仅需微小调整即可在 GPU 上高效运行。通过 Mandelbrot 和 BLAKE3 等实例，文章展示了基于 Rust 的便携式 SIMD 和并发特性，不仅能让代码在 GPU 上获得远超 CPU 的性能，甚至能超越由专家手写的优化版 CUDA，且针对 GPU 的优化反过来也能提升 CPU 上的运行性能。

---

## 6. Paged Out 第 10 期

**原文标题**: Paged Out Issue #10 [pdf]

**原文链接**: [https://pagedout.institute/download/PagedOut_010.pdf](https://pagedout.institute/download/PagedOut_010.pdf)

本文档是技术与编程杂志《Paged Out》第 10 期的 PDF 文件底层源码与二进制流数据。由于内容包含未经解码的原始 PDF 流对象、压缩图形指令以及字形编码，无法直接呈现人类可读的完整文章。该杂志通常涵盖计算机安全、底层编程、逆向工程等极客极客极客极客内容，本段文本为其底层结构数据。

---

## 7. Firecracker 与 gVisor 在 AI 智能体沙箱中的对比

**原文标题**: Firecracker vs. GVisor for AI Agent Sandboxes

**原文链接**: [https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)

本文对比了 Firecracker 和 gVisor 两种用于 AI 智能体沙箱的技术。Firecracker 基于硬件虚拟化和 KVM 为每个沙箱提供独立内核，兼容性好，支持运行 Docker、修改内核及快照，适合工具链多变的任务。gVisor 采用用户空间内核（Sentry），无需 KVM 即可运行，支持 NVIDIA GPU，但系统调用支持
有限，适合工具链固定的场景。两者的安全性均高于普通容器，但攻击面和隔离机制各有不同。

---

## 8. 男性运动不会导致房颤

**原文标题**: Exercise does not cause Atrial Fibrillation in men

**原文链接**: [https://www.hippocraticpost.com/heart-lung/exercise-does-not-cause-atrial-fibrillation-in-men/](https://www.hippocraticpost.com/heart-lung/exercise-does-not-cause-atrial-fibrillation-in-men/)

根据最新研究表明，规律的体育锻炼并不会增加男性患心房颤动（房颤）的风险。过去人们常担忧高强度或长期运动可能引发心脏节律异常，但这项研究澄清了这种顾虑，指出运动对男性心脏健康总体上是有益的，并没有直接证据表明运动会导致房颤发生。

---

## 9. Inferrax：苹果芯片原生 Rust 与 Metal 4.1 大模型引擎

**原文标题**: Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB

**原文链接**: [https://github.com/erfanzar/inferrex](https://github.com/erfanzar/inferrex)

Inferrax 是一个用 Rust 和 Metal 4.1 从零构建的纯推理大模型引擎及 OpenAI/Anthropic 兼容服务器。它无需 Python 或 llama.cpp，通过只读内存映射直接读取 MLX SafeTensors 权重。通过有界选择性专家混合（MoE）常驻与 Metal 4.1 加速，它能在约 23 GiB 统一内存中高效托管 95B MoE 模型，相比苹果 MLX 显著降低内存占用并提升运行速度，专为 Apple Silicon macOS 设计。

---

## 10. 整数分解归约至寻找纳什均衡

**原文标题**: Integer Factorization Reduces to Finding Nash Equilibrium

**原文链接**: [https://hexagonmath.org/2612.06298v1](https://hexagonmath.org/2612.06298v1)

本文证明了整数分解问题可以多项式时间归约至PPAD类，表明整数分解包含在PPAD中。该主构造是随机化的
，但可借助分析数论中最新的AI辅助进展进行去随机化。此方法与以往证明纳什均衡密码学困难性的方法截然不同，且不意味着复杂度类CLS的困难性。该成果是通过与多个AI系统及人类专家长期合作讨论取得的。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-23](output/hacker_news_summary_2026-12-23.md) |
| 2 | [2026-12-20](output/hacker_news_summary_2026-12-20.md) |
| 3 | [2026-12-22](output/hacker_news_summary_2026-12-22.md) |
| 4 | [2026-12-21](output/hacker_news_summary_2026-12-21.md) |
| 5 | [2026-12-18](output/hacker_news_summary_2026-12-18.md) |
| 6 | [2026-12-19](output/hacker_news_summary_2026-12-19.md) |
| 7 | [2026-12-17](output/hacker_news_summary_2026-12-17.md) |
| 8 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 9 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 10 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 11 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 12 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 13 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 14 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 15 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 16 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 17 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 18 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 19 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 20 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 21 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 22 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 23 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 24 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 25 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 26 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 27 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 28 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 29 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 30 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 31 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 32 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 33 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 34 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 35 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 36 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 37 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 38 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 39 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 40 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 41 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 42 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 43 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 44 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 45 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 46 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 47 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 48 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 49 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 50 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 51 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 52 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 53 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 54 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 55 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 56 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 57 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 58 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 59 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 60 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 61 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 62 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 63 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 64 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 65 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 66 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 67 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 68 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 69 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 70 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 71 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 72 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 73 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 74 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 75 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 76 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 77 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 78 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 79 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 80 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 81 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 82 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 83 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 84 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 85 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 86 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 87 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 88 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 89 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 90 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 91 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 92 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 93 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 94 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 95 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 96 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 97 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 98 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 99 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 100 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 101 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 102 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 103 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 104 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 105 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 106 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 107 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 108 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 109 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 110 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 111 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 112 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 113 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 114 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 115 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 116 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 117 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 118 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 119 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 120 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 121 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 122 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 123 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 124 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 125 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 126 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 127 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 128 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 129 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 130 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 131 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 132 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 133 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 134 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 135 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 136 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 137 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 138 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 139 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 140 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 141 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 142 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 143 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 144 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 145 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 146 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 147 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 148 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 149 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 150 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 151 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 152 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 153 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 154 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 155 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 156 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 157 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 158 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 159 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 160 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 161 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 162 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 163 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 164 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 165 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 166 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 167 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 168 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 169 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 170 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 171 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 172 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 173 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 174 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 175 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 176 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 177 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 178 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 179 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 180 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 181 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 182 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 183 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 184 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 185 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 186 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 187 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 188 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 189 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 190 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 191 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 192 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 193 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 194 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 195 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 196 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 197 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 198 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 199 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 200 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 201 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 202 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 203 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 204 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 205 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 206 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 207 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 208 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 209 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 210 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 211 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 212 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 213 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 214 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 215 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 216 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 217 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 218 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 219 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 220 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 221 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 222 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 223 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 224 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 225 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 226 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 227 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 228 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 229 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 230 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 231 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 232 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 233 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 234 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 235 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 236 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 237 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 238 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 239 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 240 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 241 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 242 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 243 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 244 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 245 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 246 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 247 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 248 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 249 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 250 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 251 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 252 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 253 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 254 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 255 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 256 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 257 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 258 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 259 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 260 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 261 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 262 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 263 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 264 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 265 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 266 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 267 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 268 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 269 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 270 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 271 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 272 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 273 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 274 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 275 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 276 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 277 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 278 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 279 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 280 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 281 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 282 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 283 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 284 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 285 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 286 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 287 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 288 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 289 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 290 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 291 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 292 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 293 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 294 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 295 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 296 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 297 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 298 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 299 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 300 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 301 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 302 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 303 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 304 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 305 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 306 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 307 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 308 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 309 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 310 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 311 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 312 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 313 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 314 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 315 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 316 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 317 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 318 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 319 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 320 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 321 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 322 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 323 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 324 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 325 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 326 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 327 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 328 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 329 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 330 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 331 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 332 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 333 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 334 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 335 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 336 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 337 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 338 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 339 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 340 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 341 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 342 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 343 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 344 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 345 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 346 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 347 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 348 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 349 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 350 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 351 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 352 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 353 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 354 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 355 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 356 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 357 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 358 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 359 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 360 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 361 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 362 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 363 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 364 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 365 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 366 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 367 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 368 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 369 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 370 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 371 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 372 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 373 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 374 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 375 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 376 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 377 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 378 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 379 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 380 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 381 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 382 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 383 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 384 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 385 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 386 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 387 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 388 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 389 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 390 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 391 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 392 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 393 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 394 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 395 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 396 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 397 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 398 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 399 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 400 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 401 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 402 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 403 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 404 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 405 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 406 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 407 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 408 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 409 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 410 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 411 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 412 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 413 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 414 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 415 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 416 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 417 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 418 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 419 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 420 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 421 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 422 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 423 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 424 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 425 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 426 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 427 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 428 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 429 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 430 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 431 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 432 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 433 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 434 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 435 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 436 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 437 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 438 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 439 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 440 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 441 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 442 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 443 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 444 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 445 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 446 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 447 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 448 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 449 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 450 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 451 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 452 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 453 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 454 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 455 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 456 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 457 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 458 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 459 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 460 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 461 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 462 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 463 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 464 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 465 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 466 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 467 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 468 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 469 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 470 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 471 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 472 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 473 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 474 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 475 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 476 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 477 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 478 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 479 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 480 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 481 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 482 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 483 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 484 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 485 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 486 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 487 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 488 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 489 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 490 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 491 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 492 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 493 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 494 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 495 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 496 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 497 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 498 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 499 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 500 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 501 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 502 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 503 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 504 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 505 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 506 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 507 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 508 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 509 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 510 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 511 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 512 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 513 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 514 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 515 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 516 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 517 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 518 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 519 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 520 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 521 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 522 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 523 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 524 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 525 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 526 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 527 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 528 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 529 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 530 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 531 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 532 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 533 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 534 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 535 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 536 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 537 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 538 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 539 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 540 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 541 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 542 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 543 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 544 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 545 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 546 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 547 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 548 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 549 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 550 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 551 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 552 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 553 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 554 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 555 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 556 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 557 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 558 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 559 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 560 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 561 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 562 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 563 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 564 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 565 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 566 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 567 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 568 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 569 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 570 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 571 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 572 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 573 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 574 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 575 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 576 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 577 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 578 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 579 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 580 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 581 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 582 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 583 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 584 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 585 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 586 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 587 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 588 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 589 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 590 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 591 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 592 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 593 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 594 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 595 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 596 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 597 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 598 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 599 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 600 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 601 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 602 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 603 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 604 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 605 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 606 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 607 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 608 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 609 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 610 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 611 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 612 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 613 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 614 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 615 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 616 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 617 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 618 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 619 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 620 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 621 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 622 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 623 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 624 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 625 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 626 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 627 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 628 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 629 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 630 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 631 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 632 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 633 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 634 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
