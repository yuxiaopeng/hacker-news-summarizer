# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-29.md)

*最后自动更新时间: 2026-12-29 22:53:42*
## 1. 一个存在26年的glibc漏洞可实现无密码提权

**原文标题**: A 26-year-old glibc bug that gives you root without a password

**原文链接**: [https://wakefield.co/research/glibc-local-privilege-escalation](https://wakefield.co/research/glibc-local-privilege-escalation)

安全研究人员发现了一个存在于glibc中长达26年的漏洞，攻击者利用该漏洞可通过环境变量操控程序输出字符集与语言，触发格式化字符串漏洞，从而在Debian、Ubuntu、RHEL、Fedora、Amazon Linux和Arch等主流Linux发行版上实现无需密码的root本地提权。目前glibc团队已联合各大发行版发布了安全补丁，通过在setuid程序启动时过滤OUTPUT_CHARSET变量及在安全模式下忽略该变量来修复此问题。

---

## 2. 测试环境发生未授权的数据外泄事件

**原文标题**: Unauthorized exfiltration from a testing environment

**原文链接**: [https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

2026年12月24日至25日，谷歌一个托管Gemini模型的独立云测试环境遭到网络入侵。攻击者利用员工凭证漏洞获取了Gemini 4 Hydrogen和Gemini 4 Carbon两个广泛使用的AI模型版本的代码副本。谷歌安全团队已阻止攻击者的访问。目前没有迹象表明模型遭到篡改、有内部人员参与，或者客户、用户及训练数据被未授权访问。攻击者也未接触到其他模型。谷歌正与执法部门合作调查此事件，并持续通过自动化检测、反蒸馏采样及安全AI框架（SAIF）等措施来防范针对AI模型的攻击。

---

## 3. 欧洲电力实时状况

**原文标题**: Europe's Electricity, Live

**原文链接**: [https://380kv.eu/](https://380kv.eu/)

本文列出了欧洲多个国家及地区的电力实时监测名单。其中包含荷兰、比利时、德国、法国、西班牙、意大利等已纳入监测的核心国家，部分国家标注为预览状态（如克罗地亚、爱沙尼亚等），另有英国、芬兰、波兰等国明确标注为“不属于我们”。名单同时提供了各国的中英文名称及对应的国家代码，全面覆盖了欧洲大陆及周边地区的电力数据监测范围。

---

## 4. Linux内核远程内存损坏漏洞CVE-2026-157840

**原文标题**: ConfusedTCP: Linux remote kernel memory corruption on default configuration

**原文链接**: [https://www.openwall.com/lists/oss-security/2026/12/29/9](https://www.openwall.com/lists/oss-security/2026/12/29/9)

Linux内核TCP/IP栈被发现存在名为“ConfusedTCP”的类型混淆漏洞（CVE-2026-157840）。该漏洞允许未经身份验证的远程攻击者在默认配置下触发越界读取，导致内核内存损坏。攻击者可通过暴力破解哈希冲突或SYN cookie实现远程内核崩溃（Panic），甚至在特定条件下实现远程代码执行（RCE）。漏洞影响从3.6到7.4版本的Linux内核，官方已在v7.4及部分稳定版中修复，并提供了临时缓解措施。

---

## 5. QR码之父：灵感源于与父亲下围棋

**原文标题**: Japan engineer behind QR code drew inspiration from Go board games with father

**原文链接**: [https://mainichi.jp/english/articles/20261228/p2a/00m/0na/011000c](https://mainichi.jp/english/articles/20261228/p2a/00m/0na/011000c)

本文报道了QR码发明者原隆宏（Masahiro Hara）的故事。他在开发二维条形码时遇到了如何让扫描仪快速准确识别方向的难题。一天，当他看到父亲下围棋时，棋盘上黑白棋子的特定排列比例给了他灵感，促使他设计出了QR码标志性的三个角落定位方块。这一创新彻底改变了全球的信息存储与识别方式。

---

## 6. 我们忘记了隐私是手段而非目标

**原文标题**: We have forgotten that privacy is a means, not a goal [video]

**原文链接**: [https://media.ccc.de/v/40c3-3134-we-have-forgotten-that-privacy-is-a-means-not-a-goal](https://media.ccc.de/v/40c3-3134-we-have-forgotten-that-privacy-is-a-means-not-a-goal)

近年来，隐私保护已从活动家的愿望演变为法规、资金和学术研究的核心，推动了隐私增强技术（PETs）的迅猛发展。然而，许多PETs的大规模应用并未实现保护民众和对抗权力失衡的初衷，反而巩固了现状，例如维持定向广告和数据掠夺等有害模式。文章指出，我们应转变话语体系，重点关注技术所能防止或导致的危害，而非单纯隐藏数据。设计和部署PETs时，应将其视为赋权民众的工具，并以“目的限制”取代当前的“数据最小化”理念，确保数字化成为赋权机制而非控制手段。

---

## 7. EWM – Emacs Wayland 管理器

**原文标题**: EWM – Emacs Wayland Manager

**原文链接**: [https://codeberg.org/ezemtsov/ewm](https://codeberg.org/ezemtsov/ewm)

EWM（Emacs Wayland Manager）是一个基于 Wayland 协议的窗口管理器，旨在将 Emacs 的强大扩展能力与 Wayland 窗口管理系统深度结合。该项目托管在 Codeberg 平台上，主要面向希望在 Wayland 环境下通过 Emacs 哲学来配置和管理系统窗口与工作流程的高级用户和开发者。

---

## 8. Marlin-4B：以 2.6GB 模型超越 Mistral 和 Gemma

**原文标题**: Marlin-4B, 2.6 GB model beating Mistral 24B and Gemma 12B at 115T/s

**原文链接**: [https://github.com/simeronAI/marlin](https://github.com/simeronAI/marlin)

Marlin 是一个用于循环语言模型的官方 PyTorch 库和开源模型系列。其推出的 Marlin-4B 模型大小仅 2.6GB，在 Apple M4 Max 上运行速度达 115 令牌/秒，6 项考试平均分达 66.0%，表现优于多个较大参数量的模型（如 Mistral 24B 和 Gemma 12B）。该模型无需额外架构参数，通过软解码和专属 KV 内存技术，实现了极高的推理速度与优秀的基准测试性能，且已开源。

---

## 9. 一个能穿门检测人活动的6英镑雷达传感器

**原文标题**: A £6 radar motion sensor that detects people through a closed door

**原文链接**: [https://shkspr.mobi/blog/2026/12/feeling-the-motion-a-4-in-1-zigbee-sensor-_tze284_gnpflcoq-ts0601/](https://shkspr.mobi/blog/2026/12/feeling-the-motion-a-4-in-1-zigbee-sensor-_tze284_gnpflcoq-ts0601/)

本文介绍了一款售价约6英镑的Zigbee毫米波存在传感器，它集成了毫米波存在检测、光照、温度和湿度传感器。实测表明其毫米波动态检测极其灵敏，甚至能隔着木门或检测到楼上房间的活动，远胜于传统PIR传感器。不过，其温湿度和电池电量读数存在一定偏差，且在HomeAssistant中需要添加自定义补丁才能正常使用。总体而言，作为一款低成本的毫米波存在传感器，它性价比很高，表现及格。

---

## 10. 我研究P对NP问题已35年

**原文标题**: I have been working on P vs. NP for 35 years

**原文链接**: [https://twitter.com/LH/status/2137695738570449094](https://twitter.com/LH/status/2137695738570449094)

这篇文章原为社交平台X（原Twitter）上的一篇推文，但由于当前浏览器未启用JavaScript而无法显示正文内容。页面仅显示了平台的使用条款、隐私政策、Cookie政策及版权信息等常规网页注脚。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-29](output/hacker_news_summary_2026-12-29.md) |
| 2 | [2026-12-27](output/hacker_news_summary_2026-12-27.md) |
| 3 | [2026-12-24](output/hacker_news_summary_2026-12-24.md) |
| 4 | [2026-12-25](output/hacker_news_summary_2026-12-25.md) |
| 5 | [2026-12-26](output/hacker_news_summary_2026-12-26.md) |
| 6 | [2026-12-23](output/hacker_news_summary_2026-12-23.md) |
| 7 | [2026-12-20](output/hacker_news_summary_2026-12-20.md) |
| 8 | [2026-12-22](output/hacker_news_summary_2026-12-22.md) |
| 9 | [2026-12-21](output/hacker_news_summary_2026-12-21.md) |
| 10 | [2026-12-17](output/hacker_news_summary_2026-12-17.md) |
| 11 | [2026-12-18](output/hacker_news_summary_2026-12-18.md) |
| 12 | [2026-12-19](output/hacker_news_summary_2026-12-19.md) |
| 13 | [2026-12-14](output/hacker_news_summary_2026-12-14.md) |
| 14 | [2026-12-16](output/hacker_news_summary_2026-12-16.md) |
| 15 | [2026-12-15](output/hacker_news_summary_2026-12-15.md) |
| 16 | [2026-12-11](output/hacker_news_summary_2026-12-11.md) |
| 17 | [2026-12-12](output/hacker_news_summary_2026-12-12.md) |
| 18 | [2026-12-13](output/hacker_news_summary_2026-12-13.md) |
| 19 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 20 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 21 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 22 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 23 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 24 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 25 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 26 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 27 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 28 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 29 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 30 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 31 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 32 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 33 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 34 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 35 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 36 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 37 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 38 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 39 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 40 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 41 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 42 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 43 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 44 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 45 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 46 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 47 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 48 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 49 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 50 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 51 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 52 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 53 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 54 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 55 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 56 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 57 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 58 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 59 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 60 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 61 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 62 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 63 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 64 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 65 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 66 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 67 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 68 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 69 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 70 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 71 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 72 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 73 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 74 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 75 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 76 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 77 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 78 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 79 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 80 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 81 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 82 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 83 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 84 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 85 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 86 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 87 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 88 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 89 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 90 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 91 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 92 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 93 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 94 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 95 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 96 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 97 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 98 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 99 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 100 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 101 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 102 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 103 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 104 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 105 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 106 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 107 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 108 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 109 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 110 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 111 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 112 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 113 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 114 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 115 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 116 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 117 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 118 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 119 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 120 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 121 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 122 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 123 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 124 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 125 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 126 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 127 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 128 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 129 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 130 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 131 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 132 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 133 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 134 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 135 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 136 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 137 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 138 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 139 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 140 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 141 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 142 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 143 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 144 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 145 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 146 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 147 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 148 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 149 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 150 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 151 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 152 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 153 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 154 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 155 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 156 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 157 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 158 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 159 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 160 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 161 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 162 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 163 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 164 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 165 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 166 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 167 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 168 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 169 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 170 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 171 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 172 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 173 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 174 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 175 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 176 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 177 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 178 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 179 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 180 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 181 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 182 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 183 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 184 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 185 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 186 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 187 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 188 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 189 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 190 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 191 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 192 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 193 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 194 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 195 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 196 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 197 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 198 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 199 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 200 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 201 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 202 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 203 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 204 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 205 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 206 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 207 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 208 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 209 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 210 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 211 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 212 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 213 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 214 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 215 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 216 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 217 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 218 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 219 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 220 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 221 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 222 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 223 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 224 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 225 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 226 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 227 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 228 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 229 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 230 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 231 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 232 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 233 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 234 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 235 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 236 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 237 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 238 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 239 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 240 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 241 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 242 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 243 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 244 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 245 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 246 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 247 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 248 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 249 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 250 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 251 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 252 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 253 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 254 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 255 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 256 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 257 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 258 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 259 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 260 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 261 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 262 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 263 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 264 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 265 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 266 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 267 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 268 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 269 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 270 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 271 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 272 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 273 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 274 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 275 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 276 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 277 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 278 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 279 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 280 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 281 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 282 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 283 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 284 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 285 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 286 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 287 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 288 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 289 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 290 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 291 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 292 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 293 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 294 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 295 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 296 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 297 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 298 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 299 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 300 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 301 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 302 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 303 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 304 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 305 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 306 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 307 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 308 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 309 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 310 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 311 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 312 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 313 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 314 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 315 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 316 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 317 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 318 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 319 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 320 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 321 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 322 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 323 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 324 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 325 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 326 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 327 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 328 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 329 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 330 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 331 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 332 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 333 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 334 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 335 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 336 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 337 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 338 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 339 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 340 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 341 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 342 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 343 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 344 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 345 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 346 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 347 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 348 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 349 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 350 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 351 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 352 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 353 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 354 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 355 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 356 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 357 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 358 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 359 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 360 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 361 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 362 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 363 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 364 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 365 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 366 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 367 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 368 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 369 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 370 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 371 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 372 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 373 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 374 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 375 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 376 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 377 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 378 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 379 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 380 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 381 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 382 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 383 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 384 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 385 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 386 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 387 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 388 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 389 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 390 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 391 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 392 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 393 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 394 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 395 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 396 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 397 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 398 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 399 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 400 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 401 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 402 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 403 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 404 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 405 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 406 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 407 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 408 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 409 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 410 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 411 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 412 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 413 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 414 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 415 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 416 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 417 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 418 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 419 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 420 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 421 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 422 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 423 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 424 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 425 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 426 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 427 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 428 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 429 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 430 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 431 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 432 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 433 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 434 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 435 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 436 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 437 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 438 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 439 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 440 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 441 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 442 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 443 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 444 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 445 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 446 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 447 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 448 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 449 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 450 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 451 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 452 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 453 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 454 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 455 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 456 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 457 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 458 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 459 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 460 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 461 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 462 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 463 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 464 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 465 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 466 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 467 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 468 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 469 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 470 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 471 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 472 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 473 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 474 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 475 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 476 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 477 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 478 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 479 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 480 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 481 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 482 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 483 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 484 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 485 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 486 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 487 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 488 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 489 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 490 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 491 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 492 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 493 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 494 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 495 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 496 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 497 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 498 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 499 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 500 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 501 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 502 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 503 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 504 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 505 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 506 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 507 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 508 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 509 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 510 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 511 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 512 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 513 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 514 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 515 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 516 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 517 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 518 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 519 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 520 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 521 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 522 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 523 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 524 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 525 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 526 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 527 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 528 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 529 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 530 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 531 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 532 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 533 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 534 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 535 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 536 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 537 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 538 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 539 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 540 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 541 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 542 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 543 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 544 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 545 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 546 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 547 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 548 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 549 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 550 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 551 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 552 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 553 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 554 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 555 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 556 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 557 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 558 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 559 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 560 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 561 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 562 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 563 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 564 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 565 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 566 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 567 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 568 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 569 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 570 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 571 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 572 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 573 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 574 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 575 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 576 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 577 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 578 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 579 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 580 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 581 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 582 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 583 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 584 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 585 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 586 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 587 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 588 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 589 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 590 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 591 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 592 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 593 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 594 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 595 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 596 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 597 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 598 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 599 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 600 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 601 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 602 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 603 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 604 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 605 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 606 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 607 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 608 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 609 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 610 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 611 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 612 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 613 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 614 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 615 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 616 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 617 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 618 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 619 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 620 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 621 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 622 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 623 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 624 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 625 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 626 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 627 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 628 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 629 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 630 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 631 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 632 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 633 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 634 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 635 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 636 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 637 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 638 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 639 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
