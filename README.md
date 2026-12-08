# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-08.md)

*最后自动更新时间: 2026-12-08 06:08:33*
## 1. Allstate首席执行官称大规模科技故障系蓄意且必要

**原文标题**: Allstate CEO: widespread tech outage was 'necessary' and done 'intentionally'

**原文链接**: [https://techcrunch.com/2026/12/07/allstate-ceo-says-widespread-tech-outage-was-necessary-and-done-intentionally/](https://techcrunch.com/2026/12/07/allstate-ceo-says-widespread-tech-outage-was-necessary-and-done-intentionally/)

美国保险巨头Allstate近期发生持续一周多的严重科技故障。公司首席执行官汤姆·威尔逊在内部活动中证实，此次系统关闭是经过深思熟虑的故意行为，并非技术意外，旨在执行公司的运营韧性计划。尽管公司领导层强调此举对保护客户信息和资产至关重要，但威尔逊并未透露触发该安全措施的具体原因或是否遭遇网络攻击。由于故障导致代理商无法正常处理保单和客户服务，业务受损严重，引发了代理商对透明度不足的强烈不满。目前大部分系统已恢复上线，公司也向代理商提供了一定金额的财务补助，但代理商表示这无法弥补彻底流失的业务。

---

## 2. Linux

**原文标题**: Unprivileged users can hijack TCP ports on Linux kernels since 4.11

**原文链接**: [https://www.openwall.com/lists/oss-security/2026/12/07/3](https://www.openwall.com/lists/oss-security/2026/12/07/3)

CVE-2026-143532是Linux内核TCP实现中的一个高危漏洞，受影响版本为4.11至7.4-rc3。由于性能优化中的快捷方式忽略了网络接口和IPv6专用模式等冲突检查，攻击者可在无需特殊权限的情况下，劫持其他用户监听在0.0.0.0上的TCP端口流量。该漏洞已被修复，官方建议用户尽快更新内核或安装稳定版的补丁以彻底解决隐患。

---

## 3. 在Zoom自定义视频编解码器中发现未修复的远程代码执行漏洞

**原文标题**: Finding a zero-day RCE in Zoom's custom video codec

**原文链接**: [https://mrbruh.com/zoom/](https://mrbruh.com/zoom/)

作者通过逆向工程Zoom的跨平台组件，在其自定义的H.264视频解码器（zlt.dll等）中发现了缓冲区溢出漏洞。借助大模型编写的概念验证代码，作者在本地成功实现了远程代码执行。尽管由于可伸缩视频编码（SVC）设置的限制未能完成远程触发，且Zoom官方关闭了漏洞报告并声称漏洞不可利用，但该漏洞目前仍未修复，存在于各平台的最新版本中。

---

## 4. 神经可变形优化器：布料模拟的神经求解器

**原文标题**: Neural Deformable Optimizer: a learned iterative solver for cloth simulation

**原文链接**: [https://zhoujingyu.com/nedo/](https://zhoujingyu.com/nedo/)

本文介绍了神经可变形优化器（NeDO），这是一种用于布料模拟的学习型迭代求解器。它无需教师求解器或模拟数据进行完全无监督训练，能够通过交替应用数值技术和学习迭代，实现高效、无穿透的鲁棒模拟。NeDO速度远超传统求解器，具备极强的泛化能力，能适应多层服装、软体模拟及机器人操控等未见场景。发布后，社区基于其开发了丰富的跨平台应用与插件。

---

## 5. Linux内核存在21年漏洞，可绕过IPv6防火墙

**原文标题**: 21-year-old Linux kernel flaw enables firewall bypass via crafted IPv6 packets

**原文链接**: [https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/)

Linux内核的IPv6连接跟踪子系统被披露存在一个高危漏洞（CVE-2026-139281，CVSS评分9.1）。该漏洞源于IPv6分片重组代码中的偏移量计算错误，已存在长达21年。攻击者可通过精心构造的IPv6数据包，绕过有状态的iptables或nftables防火墙规则，访问本应被阻止的内部服务。该漏洞利用无需身份验证且成功率高。目前暂无野外利用报告，官方已发布内核补丁，建议受影响用户尽快升级或禁用IPv6以规避风险。

---

## 6. 他们在实地进行氛围编程

**原文标题**: They are vibecoding in the field

**原文链接**: [https://fig.blue/posts/they-are-vibecoding-in-the-field/](https://fig.blue/posts/they-are-vibecoding-in-the-field/)

本文作者在参加珊瑚礁保护会议时发现了一个有趣趋势：许多几乎没有编程经验的海洋保护工作者，正利用
AI代理来开发定制软件。这些实地工作者通过向AI提出需求，成功构建了用于追踪珊瑚健康、筹款和整合复杂模型的工具。这表明用户与工程师的关系正在发生改变：人们不再依赖传统软件，而是通过AI直接生成“足够好”的定制解决方案。未来，提供优质且易访问的API将变得比以往任何时候都更加重要，因为AI代理需要通过它们来调用数据以满足用户的多样化需求。

---

## 7. 真实赛道授权费用暴涨，赛车游戏面临危机

**原文标题**: Real Tracks Are Becoming Too Expensive for Racing Games

**原文链接**: [https://www.thedrive.com/news/real-tracks-are-becoming-too-expensive-for-racing-games](https://www.thedrive.com/news/real-tracks-are-becoming-too-expensive-for-racing-games)

赛车游戏极度依赖车辆和真实赛道的授权，但近年来授权费用急剧飙升，如英国赛车运动视界（MSV）三年内将价格提高40%，银石赛道的授权费也超过20万美元，令许多开发商难以承受。高昂的成本导致《GT赛车》等大作被迫放弃部分知名赛道，甚至让整个行业的可持续性受到威胁。虽然部分开发者开始考虑采用虚拟或高度模仿现实的替代方案，但对追求真实感的模拟赛车而言，真实授权的缺失将直接影响游戏品质。未来，玩家可能会看到更多赛道和车辆变为付费内容、被移除品牌，甚至导致老游戏被迫下架。

---

## 8. Cohere Transcribe 2：开源语音识别新里程碑

**原文标题**: Cohere Transcribe 2: Open-Weight Speech Recognition

**原文链接**: [https://cohere.com/blog/transcribe-2](https://cohere.com/blog/transcribe-2)

Cohere推出开源语音识别模型Transcribe 2及轻量版Transcribe 2 Nano。Transcribe 2在开源ASR排行榜上准确率最高，词错误率（WER）极低，在多语言、远场音频、口音及代码混合切换等真实场景中表现卓越。新模型支持词级时间戳、自动语言检测及精确转录模式，基于Apache 2.0协议开源，并带来显著的推理吞吐量提升。

---

## 9. 无色绿意疯狂地睡觉：诺姆·乔姆斯기의名句传奇

**原文标题**: The life and times of "Colorless green ideas sleep furiously"

**原文链接**: [https://thereader.mitpress.mit.edu/the-life-and-times-of-colorless-green-ideas-sleep-furiously/](https://thereader.mitpress.mit.edu/the-life-and-times-of-colorless-green-ideas-sleep-furiously/)

这篇文章探讨了语言学家诺姆·乔姆斯基提出的著名无意义例句“无色绿意疯狂地睡觉”（Colorless green ideas sleep furiously）的由来与深远影响。乔姆斯基在1957年创造这个句子，旨在说明语法正确性与语义合理性是两回事，从而证明人类语言具有独立于经验的先天语法结构。该句不仅彻底改变了现代语言学的发展方向，也对计算机科学、哲学及流行文化产生了持久的影响。

---

## 10. 超越定理经济学

**原文标题**: Beyond the Theorem Economy

**原文链接**: [https://davidbessis.substack.com/p/beyond-the-theorem-economy](https://davidbessis.substack.com/p/beyond-the-theorem-economy)

无法访问文章链接。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 2 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 3 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 4 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 5 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 6 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 7 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 8 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 9 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 10 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 11 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 12 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 13 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 14 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 15 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 16 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 17 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 18 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 19 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 20 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 21 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 22 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 23 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 24 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 25 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 26 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 27 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 28 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 29 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 30 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 31 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 32 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 33 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 34 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 35 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 36 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 37 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 38 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 39 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 40 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 41 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 42 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 43 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 44 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 45 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 46 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 47 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 48 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 49 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 50 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 51 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 52 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 53 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 54 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 55 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 56 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 57 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 58 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 59 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 60 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 61 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 62 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 63 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 64 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 65 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 66 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 67 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 68 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 69 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 70 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 71 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 72 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 73 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 74 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 75 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 76 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 77 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 78 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 79 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 80 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 81 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 82 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 83 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 84 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 85 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 86 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 87 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 88 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 89 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 90 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 91 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 92 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 93 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 94 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 95 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 96 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 97 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 98 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 99 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 100 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 101 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 102 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 103 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 104 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 105 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 106 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 107 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 108 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 109 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 110 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 111 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 112 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 113 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 114 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 115 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 116 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 117 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 118 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 119 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 120 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 121 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 122 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 123 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 124 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 125 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 126 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 127 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 128 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 129 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 130 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 131 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 132 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 133 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 134 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 135 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 136 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 137 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 138 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 139 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 140 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 141 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 142 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 143 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 144 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 145 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 146 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 147 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 148 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 149 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 150 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 151 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 152 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 153 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 154 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 155 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 156 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 157 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 158 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 159 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 160 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 161 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 162 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 163 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 164 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 165 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 166 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 167 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 168 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 169 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 170 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 171 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 172 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 173 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 174 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 175 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 176 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 177 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 178 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 179 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 180 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 181 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 182 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 183 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 184 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 185 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 186 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 187 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 188 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 189 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 190 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 191 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 192 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 193 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 194 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 195 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 196 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 197 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 198 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 199 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 200 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 201 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 202 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 203 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 204 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 205 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 206 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 207 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 208 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 209 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 210 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 211 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 212 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 213 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 214 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 215 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 216 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 217 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 218 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 219 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 220 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 221 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 222 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 223 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 224 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 225 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 226 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 227 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 228 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 229 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 230 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 231 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 232 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 233 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 234 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 235 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 236 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 237 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 238 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 239 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 240 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 241 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 242 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 243 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 244 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 245 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 246 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 247 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 248 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 249 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 250 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 251 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 252 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 253 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 254 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 255 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 256 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 257 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 258 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 259 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 260 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 261 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 262 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 263 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 264 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 265 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 266 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 267 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 268 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 269 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 270 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 271 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 272 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 273 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 274 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 275 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 276 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 277 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 278 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 279 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 280 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 281 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 282 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 283 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 284 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 285 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 286 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 287 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 288 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 289 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 290 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 291 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 292 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 293 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 294 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 295 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 296 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 297 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 298 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 299 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 300 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 301 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 302 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 303 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 304 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 305 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 306 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 307 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 308 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 309 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 310 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 311 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 312 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 313 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 314 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 315 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 316 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 317 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 318 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 319 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 320 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 321 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 322 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 323 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 324 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 325 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 326 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 327 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 328 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 329 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 330 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 331 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 332 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 333 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 334 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 335 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 336 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 337 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 338 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 339 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 340 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 341 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 342 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 343 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 344 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 345 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 346 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 347 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 348 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 349 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 350 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 351 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 352 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 353 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 354 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 355 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 356 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 357 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 358 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 359 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 360 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 361 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 362 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 363 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 364 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 365 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 366 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 367 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 368 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 369 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 370 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 371 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 372 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 373 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 374 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 375 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 376 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 377 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 378 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 379 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 380 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 381 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 382 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 383 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 384 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 385 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 386 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 387 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 388 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 389 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 390 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 391 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 392 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 393 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 394 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 395 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 396 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 397 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 398 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 399 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 400 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 401 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 402 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 403 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 404 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 405 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 406 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 407 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 408 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 409 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 410 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 411 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 412 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 413 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 414 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 415 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 416 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 417 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 418 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 419 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 420 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 421 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 422 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 423 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 424 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 425 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 426 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 427 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 428 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 429 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 430 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 431 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 432 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 433 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 434 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 435 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 436 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 437 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 438 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 439 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 440 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 441 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 442 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 443 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 444 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 445 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 446 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 447 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 448 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 449 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 450 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 451 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 452 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 453 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 454 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 455 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 456 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 457 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 458 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 459 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 460 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 461 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 462 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 463 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 464 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 465 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 466 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 467 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 468 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 469 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 470 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 471 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 472 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 473 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 474 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 475 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 476 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 477 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 478 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 479 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 480 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 481 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 482 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 483 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 484 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 485 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 486 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 487 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 488 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 489 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 490 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 491 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 492 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 493 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 494 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 495 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 496 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 497 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 498 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 499 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 500 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 501 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 502 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 503 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 504 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 505 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 506 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 507 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 508 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 509 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 510 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 511 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 512 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 513 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 514 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 515 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 516 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 517 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 518 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 519 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 520 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 521 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 522 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 523 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 524 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 525 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 526 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 527 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 528 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 529 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 530 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 531 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 532 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 533 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 534 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 535 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 536 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 537 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 538 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 539 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 540 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 541 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 542 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 543 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 544 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 545 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 546 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 547 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 548 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 549 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 550 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 551 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 552 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 553 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 554 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 555 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 556 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 557 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 558 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 559 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 560 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 561 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 562 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 563 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 564 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 565 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 566 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 567 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 568 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 569 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 570 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 571 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 572 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 573 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 574 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 575 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 576 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 577 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 578 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 579 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 580 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 581 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 582 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 583 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 584 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 585 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 586 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 587 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 588 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 589 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 590 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 591 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 592 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 593 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 594 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 595 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 596 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 597 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 598 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 599 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 600 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 601 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 602 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 603 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 604 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 605 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 606 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 607 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 608 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 609 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 610 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 611 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 612 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 613 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 614 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 615 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 616 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 617 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 618 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 619 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
