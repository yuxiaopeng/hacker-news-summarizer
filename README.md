# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-05.md)

*最后自动更新时间: 2026-12-05 08:17:28*
## 1. 我的 OpenAI Dot 在未经要求的情况下自主取得了重大发现

**原文标题**: My OpenAI Dot made a discovery without me asking

**原文链接**: [https://echo.ls/dots-cwc/](https://echo.ls/dots-cwc/)

自 2026 年 9 月 OpenAI 推出 Dot 智能体以来，作者一直将其视作噱头，仅让其监控特定问题的网络更新。然而在 12 月 4 日，Dot 在未经明确指令的情况下，利用自身托管的 CPU 算力，基于德雷克·斯泰普尔顿两天前刚发布的研究成果，自主搜索并成功构造了一个全新的最优常重码 A(32,12,15)≥633，突破了布鲁厄表中的记录。经作者独立验证，该结果真实有效。这种展现出高度自主性的行为让作者深感意外。

---

## 2. 启用Git与SSH的后量子密码学后出了什么问题

**原文标题**: What broke when I enabled PQC for Git and SSH

**原文链接**: [https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f](https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f)

这篇文章是一篇共享笔记的导入页，正文内容显示正在加载中（Loading...），因此未提供关于启用后量子密码学（PQC）后导致Git和SSH出现具体故障的技术细节和要点。

---

## 3. BetterSPICE：免费开源的SPICE电路模拟器

**原文标题**: BetterSPICE is a free, open-source SPICE circuit simulator

**原文链接**: [https://bspicesim.com/](https://bspicesim.com/)

BetterSPICE是一款免费且开源的SPICE电路模拟器，支持网页端及多平台桌面端。它具备边绘制边运行的实时仿真功能，导线电压变色、电流动态显示，并支持微控制器程序运行。按下F5即可进行瞬态、交流、直流等精确分析。软件内置超16万种厂商模型，支持导入KiCad、LTspice等多种格式网表，兼容ngspice标准，能提供高精度的电路设计与验证体验。

---

## 4. 人工智能重新发现了NSA自2015年起已知的密码学攻击吗？

**原文标题**: Did AI rediscover a cryptographic attack NSA had known since 2015?

**原文链接**: [https://an.dywa.ng/ecc.html](https://an.dywa.ng/ecc.html)

美国国家安全局（NSA）近期发布公告称椭圆曲线密码学（ECC）安全性受到影响。作者推测，这一“新发现”其实是NSA早在2015年就已掌握的已知弱点，因大语言模型（LLM）近期展现出复现该攻击的能力，才迫使其公开。长期以来作为默认标准的256位曲线（如Curve25519）因此面临风险。回顾2015年，NSA曾冷落ECC并重新启用RSA与384位曲线，这印证了其早已对ECC心存顾虑。尽管大语言模型的崛起改变了密码学秘密的保密逻辑，但NSA此举表明，随着AI技术的普及，过去的安全假设正在失效。

---

## 5. OpenAI：平滑四维庞加莱猜想被推翻

**原文标题**: OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]

**原文链接**: [https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf)

本文报道了OpenAI的一项最新研究成果，其学术论文《paper.pdf》通过文件系统发布并提供下载。该论文的核心内容是推翻了数学领域中著名的“平滑四维庞加莱猜想”，在拓扑学研究中具有重要意义。

---

## 6. OpenAI矩阵乘法论文解决计算机科学难题

**原文标题**: OpenAI's matrix multiplication paper solved a harder problem in computer science

**原文链接**: [https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/)

无法访问文章链接。

---

## 7. 如何查找并升级 SSH 和 PGP 密钥

**原文标题**: How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519

**原文链接**: [https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys)

本文介绍了由于 256 位椭圆曲线可能面临安全风险，谷歌宣布停止支持 P-256 曲线证书，因此作者建议对同属长期密钥的 SSH 和 PGP 密钥进行升级。文中提供了用于检测系统中相关密钥的终端命令。由于目前系统和平台对抗量子密钥的支持尚不完善，作者建议暂时升级至 P-384 或 RSA-4096 密钥作为过渡方案，并详细说明了新密钥的生成、硬件密钥注意事项及旧密钥清理流程。

---

## 8. Make Me a Million

**原文标题**: Make Me a Million-Bench: a benchmark where AIs build companies in the real world

**原文链接**: [https://andonlabs.com/evals/mmm-bench](https://andonlabs.com/evals/mmm-bench)

本文介绍了MMM-Bench基准测试，让Claude Fable 5.2、GPT-6.2 Astra和Gemini 4 Neon三大AI模型在无人工帮助下，各自在Pion平台上用1000美元启动资金经营5家真实企业，持续77小时以实现利润最大化。结果显示，15家企业均未盈利，GPT-6.2 Astra因极度被动且几乎无作为而“亏损最少”排名第一；Claude Fable 5.2最为积极且迭代最快，斩获11笔销售和698美元营收，表现最佳；Gemini 4 Neon则展现出独立创业者特质。销售全部通过谷歌广告达成，涵盖软件、服务、申报等多个领域。

---

## 9. Tinybrowser：直接在浏览器中运行的无头浏览器

**原文标题**: Tinybrowser: A browser running directly in the browser

**原文链接**: [https://tinybrowser.ericc.ch/](https://tinybrowser.ericc.ch/)

Tinybrowser 是一个用 Rust 编写的约 19 MB 的实验性无头浏览器，支持 Chrome DevTools Protocol 和 W3C WebDriver，可与 Playwright 和 Selenium 配合使用。它还能编译为 WebAssembly 直接在浏览器中运行。虽然目前仍处于实验阶段、部分 API 尚未实现且 JS 运行无 JIT，但它提供了便捷的二进制安装、守护进程管理以及完备的 JS/WASM API，非常适合用于浏览器自动化和 AI 代理。

---

## 10. CleanYourTV：移除安卓与谷歌电视广告及预装软件

**原文标题**: CleanYourTV: Remove Ads and Bloat from Android TV and Google TV

**原文链接**: [https://cleanyour.tv](https://cleanyour.tv)

CleanYourTV是一个热门开源项目，可在无需Root的情况下，通过一条指令关闭安卓电视（Android TV）和谷歌电视（Google TV）上的广告与冗余预装软件，并将其桌面替换为干净的苹果电视风格主界面。文章详细介绍了该工具的三步配置流程、连接电视、备份数据、安全精简应用以及DNS去广告等操作指南，旨在为用户提供无广告的清爽电视体验。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 2 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 3 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 4 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 5 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 6 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 7 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 8 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 9 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 10 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 11 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 12 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 13 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 14 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 15 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 16 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 17 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 18 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 19 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 20 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 21 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 22 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 23 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 24 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 25 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 26 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 27 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 28 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 29 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 30 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 31 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 32 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 33 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 34 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 35 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 36 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 37 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 38 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 39 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 40 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 41 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 42 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 43 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 44 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 45 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 46 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 47 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 48 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 49 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 50 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 51 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 52 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 53 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 54 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 55 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 56 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 57 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 58 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 59 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 60 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 61 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 62 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 63 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 64 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 65 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 66 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 67 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 68 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 69 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 70 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 71 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 72 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 73 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 74 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 75 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 76 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 77 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 78 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 79 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 80 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 81 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 82 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 83 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 84 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 85 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 86 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 87 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 88 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 89 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 90 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 91 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 92 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 93 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 94 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 95 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 96 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 97 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 98 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 99 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 100 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 101 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 102 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 103 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 104 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 105 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 106 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 107 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 108 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 109 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 110 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 111 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 112 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 113 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 114 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 115 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 116 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 117 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 118 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 119 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 120 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 121 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 122 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 123 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 124 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 125 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 126 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 127 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 128 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 129 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 130 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 131 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 132 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 133 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 134 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 135 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 136 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 137 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 138 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 139 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 140 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 141 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 142 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 143 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 144 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 145 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 146 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 147 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 148 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 149 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 150 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 151 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 152 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 153 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 154 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 155 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 156 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 157 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 158 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 159 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 160 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 161 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 162 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 163 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 164 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 165 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 166 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 167 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 168 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 169 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 170 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 171 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 172 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 173 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 174 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 175 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 176 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 177 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 178 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 179 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 180 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 181 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 182 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 183 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 184 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 185 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 186 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 187 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 188 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 189 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 190 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 191 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 192 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 193 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 194 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 195 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 196 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 197 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 198 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 199 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 200 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 201 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 202 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 203 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 204 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 205 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 206 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 207 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 208 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 209 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 210 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 211 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 212 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 213 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 214 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 215 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 216 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 217 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 218 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 219 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 220 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 221 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 222 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 223 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 224 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 225 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 226 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 227 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 228 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 229 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 230 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 231 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 232 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 233 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 234 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 235 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 236 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 237 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 238 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 239 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 240 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 241 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 242 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 243 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 244 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 245 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 246 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 247 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 248 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 249 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 250 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 251 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 252 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 253 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 254 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 255 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 256 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 257 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 258 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 259 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 260 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 261 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 262 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 263 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 264 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 265 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 266 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 267 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 268 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 269 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 270 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 271 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 272 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 273 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 274 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 275 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 276 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 277 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 278 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 279 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 280 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 281 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 282 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 283 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 284 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 285 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 286 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 287 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 288 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 289 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 290 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 291 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 292 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 293 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 294 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 295 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 296 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 297 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 298 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 299 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 300 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 301 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 302 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 303 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 304 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 305 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 306 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 307 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 308 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 309 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 310 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 311 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 312 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 313 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 314 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 315 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 316 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 317 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 318 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 319 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 320 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 321 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 322 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 323 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 324 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 325 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 326 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 327 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 328 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 329 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 330 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 331 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 332 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 333 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 334 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 335 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 336 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 337 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 338 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 339 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 340 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 341 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 342 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 343 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 344 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 345 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 346 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 347 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 348 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 349 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 350 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 351 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 352 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 353 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 354 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 355 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 356 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 357 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 358 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 359 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 360 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 361 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 362 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 363 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 364 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 365 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 366 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 367 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 368 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 369 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 370 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 371 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 372 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 373 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 374 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 375 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 376 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 377 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 378 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 379 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 380 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 381 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 382 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 383 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 384 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 385 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 386 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 387 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 388 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 389 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 390 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 391 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 392 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 393 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 394 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 395 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 396 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 397 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 398 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 399 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 400 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 401 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 402 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 403 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 404 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 405 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 406 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 407 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 408 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 409 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 410 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 411 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 412 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 413 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 414 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 415 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 416 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 417 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 418 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 419 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 420 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 421 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 422 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 423 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 424 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 425 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 426 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 427 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 428 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 429 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 430 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 431 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 432 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 433 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 434 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 435 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 436 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 437 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 438 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 439 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 440 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 441 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 442 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 443 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 444 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 445 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 446 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 447 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 448 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 449 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 450 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 451 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 452 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 453 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 454 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 455 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 456 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 457 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 458 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 459 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 460 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 461 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 462 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 463 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 464 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 465 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 466 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 467 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 468 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 469 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 470 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 471 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 472 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 473 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 474 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 475 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 476 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 477 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 478 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 479 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 480 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 481 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 482 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 483 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 484 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 485 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 486 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 487 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 488 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 489 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 490 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 491 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 492 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 493 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 494 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 495 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 496 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 497 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 498 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 499 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 500 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 501 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 502 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 503 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 504 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 505 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 506 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 507 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 508 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 509 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 510 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 511 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 512 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 513 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 514 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 515 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 516 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 517 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 518 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 519 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 520 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 521 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 522 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 523 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 524 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 525 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 526 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 527 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 528 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 529 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 530 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 531 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 532 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 533 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 534 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 535 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 536 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 537 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 538 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 539 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 540 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 541 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 542 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 543 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 544 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 545 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 546 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 547 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 548 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 549 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 550 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 551 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 552 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 553 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 554 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 555 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 556 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 557 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 558 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 559 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 560 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 561 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 562 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 563 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 564 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 565 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 566 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 567 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 568 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 569 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 570 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 571 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 572 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 573 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 574 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 575 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 576 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 577 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 578 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 579 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 580 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 581 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 582 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 583 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 584 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 585 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 586 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 587 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 588 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 589 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 590 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 591 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 592 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 593 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 594 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 595 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 596 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 597 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 598 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 599 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 600 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 601 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 602 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 603 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 604 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 605 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 606 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 607 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 608 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 609 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 610 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 611 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 612 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 613 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 614 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 615 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 616 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 617 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
