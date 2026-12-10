# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_2026-12-10.md)

*最后自动更新时间: 2026-12-10 06:53:59*
## 1. 在安卓上作为应用运行iOS 27

**原文标题**: Run iOS 27 as an App on Android

**原文链接**: [https://github.com/tiann/iDroid](https://github.com/tiann/iDroid)

iDroid是一个在安卓设备上运行未修改版iOS固件用户空间的开源项目。它无需CPU模拟或虚拟机监控程序，通过名为ikernel的小程序拦截系统调用，使iOS固件代码直接在安卓的ARM64 CPU上原生运行。该项目支持硬件渲染、音频播放以及应用安装，每个iOS进程均作为沙盒内的安卓子进程运行。使用时需满足硬件要求，通过应用下载固件并完成初始化后即可引导至iOS主屏幕。

---

## 2. Meta通用大脑模型：统一五种脑电设备与113k小时预训练

**原文标题**: Meta's Universal Brain Model: one encoder for five brain devices, 113k hours

**原文链接**: [https://github.com/facebookresearch/universal-brain](https://github.com/facebookresearch/universal-brain)

Meta推出通用大脑模型（Universal Brain Model），这是一个能同时处理EEG、MEG、iEEG、fMRI和fNIRS五种脑电设备的统一基础模型。模型基于113k小时的脑电记录进行预训练，通过重构大脑信号与预测刺激进行学习。它在NeuralBench基准测试的74个任务中表现优异，性能随模型规模和计算量扩展。官方提供开源代码（MIT协议）和权重（CC BY-NC 4.0非商业协议），支持快速安装与解码。

---

## 3. 互联网需要新锁，别让美国国安局来选

**原文标题**: The internet needs new locks. Don't let NSA pick them

**原文链接**: [https://soghoian.net/blog/internet-needs-new-locks/](https://soghoian.net/blog/internet-needs-new-locks/)

人工智能近期暴露出保护互联网加密技术的裂缝，促使各界必须进行更换。由于AI加速了密码破解，选择最强的加密选项至关重要。然而，美国国家安全局（NSA）的建议往往不够安全，且该机构正试图将相关研究保密。文章指出，企业和研究人员应绕
过NSA的黑名单，采用独立密码学家信任的强大算法。面对AI带来的持续威胁，加密技术需要更大的安全边际（即“缓冲区”），以避免频繁且高昂的紧急更换，从而更好地保护全球网络安全。

---

## 4. 飞塔确认 FortiManager 存在遭野外利用的认证绕过漏洞

**原文标题**: Fortinet confirms FortiManager auth bypass exploited in the wild (CVSS 9.6)

**原文链接**: [https://www.fortiguard.com/psirt/FG-IR-26-290](https://www.fortiguard.com/psirt/FG-IR-26-290)

飞塔（Fortinet）安全团队确认，FortiManager 与 FortiAnalyzer 的管理界面存在一处严重的认证绕过漏洞（CVE-2026-147577，CVSS评分9.6），未授权攻击者可通过精心构造的HTTP或HTTPS请求执行任意代码或命令。该漏洞已在野外被利用，文章给出了相关的攻击IP、遭篡改的文件路径及检查命令。官方已发布安全更新，受影响用户应尽快升级至安全版本，或通过配置本地策略、受信任主机白名单及禁用相关接口等临时缓解措施来防范风险。

---

## 5. Linux内存管理：交换空间、zram与zswap解析

**原文标题**: Surviving the RAMpocalypse: swap, zram and zswap on Linux

**原文链接**: [https://blog.bosscher.ch/posts/linux_memory_hierarchy/](https://blog.bosscher.ch/posts/linux_memory_hierarchy/)

本文探讨了Linux系统中的内存管理机制与交换空间（swap）的作用。文章详细介绍了不同类型的内存页及OOM机制，指出禁用swap并非最优解。为应对内存不足，现代Linux提供了zram（内存中压缩交换设备）、zswap（磁盘交换前的压缩缓存）以及GPU显存作为交换空间等先进工具。通过合理配置这些机制，系统管理员和程序员能够在成本与性能之间找到平衡，有效提升系统在资源紧缺时的稳定响应能力。

---

## 6. To

**原文标题**: Toaster – turns whatever's playing into live Strudel code

**原文链接**: [https://toaster.locust.lol](https://toaster.locust.lol)

Toaster是一个独特的在线工具，能够将用户正在播放的任意音频或音乐实时转换为Strudel编程代码。它弥合了音乐播放与实时编码（Live Coding）之间的鸿沟，让使用者通过代码直观地看到并操作音乐的生成过程，为音乐创作和现场表演提供了新颖的交互方式。

---

## 7. Olo：致敬BeOS的Linux桌面环境

**原文标题**: Olo – A whole desktop for Linux, in the spirit of BeOS

**原文链接**: [https://olo-desktop.com/](https://olo-desktop.com/)

Olo是一款专为Linux打造的创新桌面环境，继承了BeOS的经典窗口设计，支持多种平铺布局和流畅的原地升级。它深度融合了面向编码智能体的代理战舰、屏幕自动化、令牌池及项目保险库等强大功能，提供卓越的120Hz帧率性能与极低的资源消耗。系统内置24款采用Rust编写的原生应用，涵盖终端、日历、密码管理、邮件集成及系统监控等，为开发者与高级用户带来高效且智能的桌面体验。

---

## 8. 美国拟议法案或将限制开源权重AI模型发布

**原文标题**: US draft law that could restrict publication of open weights AI models [pdf]

**原文链接**: [https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf)

本文涉及一篇关于美国拟议立法的PDF文档。该草案旨在对开源权重人工智能（AI）模型的发布和传播进行限制。由于原文为二进制PDF流文件，未包含详细的正文文本，核心要点集中于美国正在酝酿通过法律手段加强对具备开放权重特性的AI模型的监管与合规约束，这可能会对AI技术的开源共享生态产生重要影响。

---

## 9. 思科安全电子邮件网关：未授权的根权限远程代码执行漏洞正被积极利用

**原文标题**: Cisco Secure Email Gateway: unauthenticated root RCE under active exploitation

**原文链接**: [https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW)

思科安全电子邮件网关的Anti-Spam引擎存在代码注入漏洞（CVE-2026-131530），源于电子邮件头解析逻辑保护不足。未经身份验证的远程攻击者可通过发送精心构造的带有恶意代码的电子邮件触发该漏洞，在底层操作系统上以root权限执行任意命令。目前该漏洞正遭到积极利用。思科已发布反垃圾邮件引擎更新（3.13.3-118及更高版本）以修复该漏洞，官方无可用变通方案，建议用户尽快升级并检查系统日志。

---

## 10. 超宽带技术（第一部分）：工作原理

**原文标题**: Show HN: Ultra-wideband pt. 1 – how it works

**原文链接**: [https://awill.co/uwb-pt1](https://awill.co/uwb-pt1)

本文介绍了超宽带（UWB）无线技术的基本工作原理及其在定位系统中的应用。文章通过频率、时间域与频率域的关系、脉冲波形的合成与裁剪等概念，解释了UWB如何利用纳秒级脉冲和宽带宽来精确测距。同时，探讨了真实天线发射的波形、包络检波技术以及UWB如何通过宽带特性有效区分直射波与墙面反射的杂波，为理解底层无线电波的传输与接收提供了直观的科普。

---

## 历史记录

| 序号 | 文件 |
| --- | --- |
| 1 | [2026-12-10](output/hacker_news_summary_2026-12-10.md) |
| 2 | [2026-12-06](output/hacker_news_summary_2026-12-06.md) |
| 3 | [2026-12-09](output/hacker_news_summary_2026-12-09.md) |
| 4 | [2026-12-08](output/hacker_news_summary_2026-12-08.md) |
| 5 | [2026-12-01](output/hacker_news_summary_2026-12-01.md) |
| 6 | [2026-12-03](output/hacker_news_summary_2026-12-03.md) |
| 7 | [2026-12-02](output/hacker_news_summary_2026-12-02.md) |
| 8 | [2026-12-05](output/hacker_news_summary_2026-12-05.md) |
| 9 | [2026-11-24](output/hacker_news_summary_2026-11-24.md) |
| 10 | [2026-11-22](output/hacker_news_summary_2026-11-22.md) |
| 11 | [2026-11-25](output/hacker_news_summary_2026-11-25.md) |
| 12 | [2026-11-26](output/hacker_news_summary_2026-11-26.md) |
| 13 | [2026-11-29](output/hacker_news_summary_2026-11-29.md) |
| 14 | [2026-11-27](output/hacker_news_summary_2026-11-27.md) |
| 15 | [2026-11-28](output/hacker_news_summary_2026-11-28.md) |
| 16 | [2026-11-19](output/hacker_news_summary_2026-11-19.md) |
| 17 | [2026-11-15](output/hacker_news_summary_2026-11-15.md) |
| 18 | [2026-11-21](output/hacker_news_summary_2026-11-21.md) |
| 19 | [2026-11-18](output/hacker_news_summary_2026-11-18.md) |
| 20 | [2026-11-20](output/hacker_news_summary_2026-11-20.md) |
| 21 | [2026-11-17](output/hacker_news_summary_2026-11-17.md) |
| 22 | [2026-11-14](output/hacker_news_summary_2026-11-14.md) |
| 23 | [2026-11-11](output/hacker_news_summary_2026-11-11.md) |
| 24 | [2026-11-08](output/hacker_news_summary_2026-11-08.md) |
| 25 | [2026-11-12](output/hacker_news_summary_2026-11-12.md) |
| 26 | [2026-11-10](output/hacker_news_summary_2026-11-10.md) |
| 27 | [2026-11-13](output/hacker_news_summary_2026-11-13.md) |
| 28 | [2026-11-01](output/hacker_news_summary_2026-11-01.md) |
| 29 | [2026-11-07](output/hacker_news_summary_2026-11-07.md) |
| 30 | [2026-11-06](output/hacker_news_summary_2026-11-06.md) |
| 31 | [2026-11-03](output/hacker_news_summary_2026-11-03.md) |
| 32 | [2026-11-05](output/hacker_news_summary_2026-11-05.md) |
| 33 | [2026-10-31](output/hacker_news_summary_2026-10-31.md) |
| 34 | [2026-11-04](output/hacker_news_summary_2026-11-04.md) |
| 35 | [2026-10-25](output/hacker_news_summary_2026-10-25.md) |
| 36 | [2026-10-27](output/hacker_news_summary_2026-10-27.md) |
| 37 | [2026-10-28](output/hacker_news_summary_2026-10-28.md) |
| 38 | [2026-10-26](output/hacker_news_summary_2026-10-26.md) |
| 39 | [2026-10-29](output/hacker_news_summary_2026-10-29.md) |
| 40 | [2026-10-30](output/hacker_news_summary_2026-10-30.md) |
| 41 | [2026-10-19](output/hacker_news_summary_2026-10-19.md) |
| 42 | [2026-10-18](output/hacker_news_summary_2026-10-18.md) |
| 43 | [2026-10-24](output/hacker_news_summary_2026-10-24.md) |
| 44 | [2026-10-23](output/hacker_news_summary_2026-10-23.md) |
| 45 | [2026-10-21](output/hacker_news_summary_2026-10-21.md) |
| 46 | [2026-10-22](output/hacker_news_summary_2026-10-22.md) |
| 47 | [2026-10-20](output/hacker_news_summary_2026-10-20.md) |
| 48 | [2026-10-17](output/hacker_news_summary_2026-10-17.md) |
| 49 | [2026-10-13](output/hacker_news_summary_2026-10-13.md) |
| 50 | [2026-10-11](output/hacker_news_summary_2026-10-11.md) |
| 51 | [2026-10-15](output/hacker_news_summary_2026-10-15.md) |
| 52 | [2026-10-14](output/hacker_news_summary_2026-10-14.md) |
| 53 | [2026-10-12](output/hacker_news_summary_2026-10-12.md) |
| 54 | [2026-10-16](output/hacker_news_summary_2026-10-16.md) |
| 55 | [2026-10-05](output/hacker_news_summary_2026-10-05.md) |
| 56 | [2026-10-09](output/hacker_news_summary_2026-10-09.md) |
| 57 | [2026-10-07](output/hacker_news_summary_2026-10-07.md) |
| 58 | [2026-10-08](output/hacker_news_summary_2026-10-08.md) |
| 59 | [2026-10-10](output/hacker_news_summary_2026-10-10.md) |
| 60 | [2026-10-06](output/hacker_news_summary_2026-10-06.md) |
| 61 | [2026-10-04](output/hacker_news_summary_2026-10-04.md) |
| 62 | [2026-10-03](output/hacker_news_summary_2026-10-03.md) |
| 63 | [2026-10-02](output/hacker_news_summary_2026-10-02.md) |
| 64 | [2026-09-29](output/hacker_news_summary_2026-09-29.md) |
| 65 | [2026-09-30](output/hacker_news_summary_2026-09-30.md) |
| 66 | [2026-09-27](output/hacker_news_summary_2026-09-27.md) |
| 67 | [2026-10-01](output/hacker_news_summary_2026-10-01.md) |
| 68 | [2026-09-28](output/hacker_news_summary_2026-09-28.md) |
| 69 | [2026-09-24](output/hacker_news_summary_2026-09-24.md) |
| 70 | [2026-09-21](output/hacker_news_summary_2026-09-21.md) |
| 71 | [2026-09-23](output/hacker_news_summary_2026-09-23.md) |
| 72 | [2026-09-20](output/hacker_news_summary_2026-09-20.md) |
| 73 | [2026-09-25](output/hacker_news_summary_2026-09-25.md) |
| 74 | [2026-09-26](output/hacker_news_summary_2026-09-26.md) |
| 75 | [2026-09-22](output/hacker_news_summary_2026-09-22.md) |
| 76 | [2026-09-18](output/hacker_news_summary_2026-09-18.md) |
| 77 | [2026-09-12](output/hacker_news_summary_2026-09-12.md) |
| 78 | [2026-09-19](output/hacker_news_summary_2026-09-19.md) |
| 79 | [2026-09-13](output/hacker_news_summary_2026-09-13.md) |
| 80 | [2026-09-14](output/hacker_news_summary_2026-09-14.md) |
| 81 | [2026-09-17](output/hacker_news_summary_2026-09-17.md) |
| 82 | [2026-09-16](output/hacker_news_summary_2026-09-16.md) |
| 83 | [2026-09-15](output/hacker_news_summary_2026-09-15.md) |
| 84 | [2026-09-05](output/hacker_news_summary_2026-09-05.md) |
| 85 | [2026-09-06](output/hacker_news_summary_2026-09-06.md) |
| 86 | [2026-09-08](output/hacker_news_summary_2026-09-08.md) |
| 87 | [2026-09-07](output/hacker_news_summary_2026-09-07.md) |
| 88 | [2026-09-11](output/hacker_news_summary_2026-09-11.md) |
| 89 | [2026-09-09](output/hacker_news_summary_2026-09-09.md) |
| 90 | [2026-09-10](output/hacker_news_summary_2026-09-10.md) |
| 91 | [2026-08-29](output/hacker_news_summary_2026-08-29.md) |
| 92 | [2026-09-01](output/hacker_news_summary_2026-09-01.md) |
| 93 | [2026-09-02](output/hacker_news_summary_2026-09-02.md) |
| 94 | [2026-09-03](output/hacker_news_summary_2026-09-03.md) |
| 95 | [2026-08-30](output/hacker_news_summary_2026-08-30.md) |
| 96 | [2026-09-04](output/hacker_news_summary_2026-09-04.md) |
| 97 | [2026-08-31](output/hacker_news_summary_2026-08-31.md) |
| 98 | [2026-08-22](output/hacker_news_summary_2026-08-22.md) |
| 99 | [2026-08-24](output/hacker_news_summary_2026-08-24.md) |
| 100 | [2026-08-25](output/hacker_news_summary_2026-08-25.md) |
| 101 | [2026-08-26](output/hacker_news_summary_2026-08-26.md) |
| 102 | [2026-08-21](output/hacker_news_summary_2026-08-21.md) |
| 103 | [2026-08-28](output/hacker_news_summary_2026-08-28.md) |
| 104 | [2026-08-23](output/hacker_news_summary_2026-08-23.md) |
| 105 | [2026-08-20](output/hacker_news_summary_2026-08-20.md) |
| 106 | [2026-08-16](output/hacker_news_summary_2026-08-16.md) |
| 107 | [2026-08-18](output/hacker_news_summary_2026-08-18.md) |
| 108 | [2026-08-17](output/hacker_news_summary_2026-08-17.md) |
| 109 | [2026-08-15](output/hacker_news_summary_2026-08-15.md) |
| 110 | [2026-08-14](output/hacker_news_summary_2026-08-14.md) |
| 111 | [2026-08-19](output/hacker_news_summary_2026-08-19.md) |
| 112 | [2026-08-08](output/hacker_news_summary_2026-08-08.md) |
| 113 | [2026-08-11](output/hacker_news_summary_2026-08-11.md) |
| 114 | [2026-08-10](output/hacker_news_summary_2026-08-10.md) |
| 115 | [2026-08-12](output/hacker_news_summary_2026-08-12.md) |
| 116 | [2026-08-09](output/hacker_news_summary_2026-08-09.md) |
| 117 | [2026-08-13](output/hacker_news_summary_2026-08-13.md) |
| 118 | [2026-08-01](output/hacker_news_summary_2026-08-01.md) |
| 119 | [2026-08-05](output/hacker_news_summary_2026-08-05.md) |
| 120 | [2026-08-02](output/hacker_news_summary_2026-08-02.md) |
| 121 | [2026-07-31](output/hacker_news_summary_2026-07-31.md) |
| 122 | [2026-08-03](output/hacker_news_summary_2026-08-03.md) |
| 123 | [2026-08-04](output/hacker_news_summary_2026-08-04.md) |
| 124 | [2026-08-07](output/hacker_news_summary_2026-08-07.md) |
| 125 | [2026-07-29](output/hacker_news_summary_2026-07-29.md) |
| 126 | [2026-07-25](output/hacker_news_summary_2026-07-25.md) |
| 127 | [2026-07-30](output/hacker_news_summary_2026-07-30.md) |
| 128 | [2026-07-26](output/hacker_news_summary_2026-07-26.md) |
| 129 | [2026-07-28](output/hacker_news_summary_2026-07-28.md) |
| 130 | [2026-07-24](output/hacker_news_summary_2026-07-24.md) |
| 131 | [2026-07-27](output/hacker_news_summary_2026-07-27.md) |
| 132 | [2026-07-19](output/hacker_news_summary_2026-07-19.md) |
| 133 | [2026-07-23](output/hacker_news_summary_2026-07-23.md) |
| 134 | [2026-07-17](output/hacker_news_summary_2026-07-17.md) |
| 135 | [2026-07-21](output/hacker_news_summary_2026-07-21.md) |
| 136 | [2026-07-18](output/hacker_news_summary_2026-07-18.md) |
| 137 | [2026-07-20](output/hacker_news_summary_2026-07-20.md) |
| 138 | [2026-07-22](output/hacker_news_summary_2026-07-22.md) |
| 139 | [2026-07-14](output/hacker_news_summary_2026-07-14.md) |
| 140 | [2026-07-16](output/hacker_news_summary_2026-07-16.md) |
| 141 | [2026-07-13](output/hacker_news_summary_2026-07-13.md) |
| 142 | [2026-07-10](output/hacker_news_summary_2026-07-10.md) |
| 143 | [2026-07-15](output/hacker_news_summary_2026-07-15.md) |
| 144 | [2026-07-11](output/hacker_news_summary_2026-07-11.md) |
| 145 | [2026-07-09](output/hacker_news_summary_2026-07-09.md) |
| 146 | [2026-07-12](output/hacker_news_summary_2026-07-12.md) |
| 147 | [2026-07-03](output/hacker_news_summary_2026-07-03.md) |
| 148 | [2026-07-04](output/hacker_news_summary_2026-07-04.md) |
| 149 | [2026-07-07](output/hacker_news_summary_2026-07-07.md) |
| 150 | [2026-07-06](output/hacker_news_summary_2026-07-06.md) |
| 151 | [2026-07-02](output/hacker_news_summary_2026-07-02.md) |
| 152 | [2026-07-08](output/hacker_news_summary_2026-07-08.md) |
| 153 | [2026-07-05](output/hacker_news_summary_2026-07-05.md) |
| 154 | [2026-06-27](output/hacker_news_summary_2026-06-27.md) |
| 155 | [2026-06-26](output/hacker_news_summary_2026-06-26.md) |
| 156 | [2026-07-01](output/hacker_news_summary_2026-07-01.md) |
| 157 | [2026-06-30](output/hacker_news_summary_2026-06-30.md) |
| 158 | [2026-06-28](output/hacker_news_summary_2026-06-28.md) |
| 159 | [2026-06-25](output/hacker_news_summary_2026-06-25.md) |
| 160 | [2026-06-29](output/hacker_news_summary_2026-06-29.md) |
| 161 | [2026-06-19](output/hacker_news_summary_2026-06-19.md) |
| 162 | [2026-06-23](output/hacker_news_summary_2026-06-23.md) |
| 163 | [2026-06-22](output/hacker_news_summary_2026-06-22.md) |
| 164 | [2026-06-18](output/hacker_news_summary_2026-06-18.md) |
| 165 | [2026-06-24](output/hacker_news_summary_2026-06-24.md) |
| 166 | [2026-06-20](output/hacker_news_summary_2026-06-20.md) |
| 167 | [2026-06-21](output/hacker_news_summary_2026-06-21.md) |
| 168 | [2026-06-17](output/hacker_news_summary_2026-06-17.md) |
| 169 | [2026-06-10](output/hacker_news_summary_2026-06-10.md) |
| 170 | [2026-06-15](output/hacker_news_summary_2026-06-15.md) |
| 171 | [2026-06-12](output/hacker_news_summary_2026-06-12.md) |
| 172 | [2026-06-16](output/hacker_news_summary_2026-06-16.md) |
| 173 | [2026-06-13](output/hacker_news_summary_2026-06-13.md) |
| 174 | [2026-06-14](output/hacker_news_summary_2026-06-14.md) |
| 175 | [2026-06-11](output/hacker_news_summary_2026-06-11.md) |
| 176 | [2026-06-08](output/hacker_news_summary_2026-06-08.md) |
| 177 | [2026-06-04](output/hacker_news_summary_2026-06-04.md) |
| 178 | [2026-06-07](output/hacker_news_summary_2026-06-07.md) |
| 179 | [2026-06-09](output/hacker_news_summary_2026-06-09.md) |
| 180 | [2026-06-06](output/hacker_news_summary_2026-06-06.md) |
| 181 | [2026-06-05](output/hacker_news_summary_2026-06-05.md) |
| 182 | [2026-06-02](output/hacker_news_summary_2026-06-02.md) |
| 183 | [2026-06-01](output/hacker_news_summary_2026-06-01.md) |
| 184 | [2026-05-30](output/hacker_news_summary_2026-05-30.md) |
| 185 | [2026-05-31](output/hacker_news_summary_2026-05-31.md) |
| 186 | [2026-05-29](output/hacker_news_summary_2026-05-29.md) |
| 187 | [2026-06-03](output/hacker_news_summary_2026-06-03.md) |
| 188 | [2026-05-28](output/hacker_news_summary_2026-05-28.md) |
| 189 | [2026-05-22](output/hacker_news_summary_2026-05-22.md) |
| 190 | [2026-05-24](output/hacker_news_summary_2026-05-24.md) |
| 191 | [2026-05-23](output/hacker_news_summary_2026-05-23.md) |
| 192 | [2026-05-25](output/hacker_news_summary_2026-05-25.md) |
| 193 | [2026-05-26](output/hacker_news_summary_2026-05-26.md) |
| 194 | [2026-05-27](output/hacker_news_summary_2026-05-27.md) |
| 195 | [2026-05-15](output/hacker_news_summary_2026-05-15.md) |
| 196 | [2026-05-21](output/hacker_news_summary_2026-05-21.md) |
| 197 | [2026-05-19](output/hacker_news_summary_2026-05-19.md) |
| 198 | [2026-05-20](output/hacker_news_summary_2026-05-20.md) |
| 199 | [2026-05-17](output/hacker_news_summary_2026-05-17.md) |
| 200 | [2026-05-18](output/hacker_news_summary_2026-05-18.md) |
| 201 | [2026-05-16](output/hacker_news_summary_2026-05-16.md) |
| 202 | [2026-05-11](output/hacker_news_summary_2026-05-11.md) |
| 203 | [2026-05-13](output/hacker_news_summary_2026-05-13.md) |
| 204 | [2026-05-14](output/hacker_news_summary_2026-05-14.md) |
| 205 | [2026-05-10](output/hacker_news_summary_2026-05-10.md) |
| 206 | [2026-05-09](output/hacker_news_summary_2026-05-09.md) |
| 207 | [2026-05-12](output/hacker_news_summary_2026-05-12.md) |
| 208 | [2026-05-06](output/hacker_news_summary_2026-05-06.md) |
| 209 | [2026-05-05](output/hacker_news_summary_2026-05-05.md) |
| 210 | [2026-05-07](output/hacker_news_summary_2026-05-07.md) |
| 211 | [2026-05-03](output/hacker_news_summary_2026-05-03.md) |
| 212 | [2026-05-08](output/hacker_news_summary_2026-05-08.md) |
| 213 | [2026-05-02](output/hacker_news_summary_2026-05-02.md) |
| 214 | [2026-05-04](output/hacker_news_summary_2026-05-04.md) |
| 215 | [2026-04-25](output/hacker_news_summary_2026-04-25.md) |
| 216 | [2026-04-29](output/hacker_news_summary_2026-04-29.md) |
| 217 | [2026-04-28](output/hacker_news_summary_2026-04-28.md) |
| 218 | [2026-04-26](output/hacker_news_summary_2026-04-26.md) |
| 219 | [2026-04-30](output/hacker_news_summary_2026-04-30.md) |
| 220 | [2026-04-27](output/hacker_news_summary_2026-04-27.md) |
| 221 | [2026-05-01](output/hacker_news_summary_2026-05-01.md) |
| 222 | [2026-04-21](output/hacker_news_summary_2026-04-21.md) |
| 223 | [2026-04-20](output/hacker_news_summary_2026-04-20.md) |
| 224 | [2026-04-19](output/hacker_news_summary_2026-04-19.md) |
| 225 | [2026-04-24](output/hacker_news_summary_2026-04-24.md) |
| 226 | [2026-04-22](output/hacker_news_summary_2026-04-22.md) |
| 227 | [2026-04-23](output/hacker_news_summary_2026-04-23.md) |
| 228 | [2026-04-18](output/hacker_news_summary_2026-04-18.md) |
| 229 | [2026-04-17](output/hacker_news_summary_2026-04-17.md) |
| 230 | [2026-04-16](output/hacker_news_summary_2026-04-16.md) |
| 231 | [2026-04-14](output/hacker_news_summary_2026-04-14.md) |
| 232 | [2026-04-12](output/hacker_news_summary_2026-04-12.md) |
| 233 | [2026-04-13](output/hacker_news_summary_2026-04-13.md) |
| 234 | [2026-04-15](output/hacker_news_summary_2026-04-15.md) |
| 235 | [2026-04-06](output/hacker_news_summary_2026-04-06.md) |
| 236 | [2026-04-10](output/hacker_news_summary_2026-04-10.md) |
| 237 | [2026-04-08](output/hacker_news_summary_2026-04-08.md) |
| 238 | [2026-04-07](output/hacker_news_summary_2026-04-07.md) |
| 239 | [2026-04-09](output/hacker_news_summary_2026-04-09.md) |
| 240 | [2026-04-05](output/hacker_news_summary_2026-04-05.md) |
| 241 | [2026-04-11](output/hacker_news_summary_2026-04-11.md) |
| 242 | [2026-03-30](output/hacker_news_summary_2026-03-30.md) |
| 243 | [2026-03-31](output/hacker_news_summary_2026-03-31.md) |
| 244 | [2026-04-03](output/hacker_news_summary_2026-04-03.md) |
| 245 | [2026-04-02](output/hacker_news_summary_2026-04-02.md) |
| 246 | [2026-04-04](output/hacker_news_summary_2026-04-04.md) |
| 247 | [2026-04-01](output/hacker_news_summary_2026-04-01.md) |
| 248 | [2026-03-29](output/hacker_news_summary_2026-03-29.md) |
| 249 | [2026-03-23](output/hacker_news_summary_2026-03-23.md) |
| 250 | [2026-03-27](output/hacker_news_summary_2026-03-27.md) |
| 251 | [2026-03-25](output/hacker_news_summary_2026-03-25.md) |
| 252 | [2026-03-28](output/hacker_news_summary_2026-03-28.md) |
| 253 | [2026-03-24](output/hacker_news_summary_2026-03-24.md) |
| 254 | [2026-03-26](output/hacker_news_summary_2026-03-26.md) |
| 255 | [2026-03-20](output/hacker_news_summary_2026-03-20.md) |
| 256 | [2026-03-21](output/hacker_news_summary_2026-03-21.md) |
| 257 | [2026-03-17](output/hacker_news_summary_2026-03-17.md) |
| 258 | [2026-03-18](output/hacker_news_summary_2026-03-18.md) |
| 259 | [2026-03-22](output/hacker_news_summary_2026-03-22.md) |
| 260 | [2026-03-19](output/hacker_news_summary_2026-03-19.md) |
| 261 | [2026-03-16](output/hacker_news_summary_2026-03-16.md) |
| 262 | [2026-03-11](output/hacker_news_summary_2026-03-11.md) |
| 263 | [2026-03-14](output/hacker_news_summary_2026-03-14.md) |
| 264 | [2026-03-10](output/hacker_news_summary_2026-03-10.md) |
| 265 | [2026-03-15](output/hacker_news_summary_2026-03-15.md) |
| 266 | [2026-03-13](output/hacker_news_summary_2026-03-13.md) |
| 267 | [2026-03-12](output/hacker_news_summary_2026-03-12.md) |
| 268 | [2026-03-07](output/hacker_news_summary_2026-03-07.md) |
| 269 | [2026-03-06](output/hacker_news_summary_2026-03-06.md) |
| 270 | [2026-03-09](output/hacker_news_summary_2026-03-09.md) |
| 271 | [2026-03-04](output/hacker_news_summary_2026-03-04.md) |
| 272 | [2026-03-03](output/hacker_news_summary_2026-03-03.md) |
| 273 | [2026-03-05](output/hacker_news_summary_2026-03-05.md) |
| 274 | [2026-03-08](output/hacker_news_summary_2026-03-08.md) |
| 275 | [2026-02-25](output/hacker_news_summary_2026-02-25.md) |
| 276 | [2026-03-01](output/hacker_news_summary_2026-03-01.md) |
| 277 | [2026-02-27](output/hacker_news_summary_2026-02-27.md) |
| 278 | [2026-02-28](output/hacker_news_summary_2026-02-28.md) |
| 279 | [2026-03-02](output/hacker_news_summary_2026-03-02.md) |
| 280 | [2026-02-26](output/hacker_news_summary_2026-02-26.md) |
| 281 | [2026-02-21](output/hacker_news_summary_2026-02-21.md) |
| 282 | [2026-02-24](output/hacker_news_summary_2026-02-24.md) |
| 283 | [2026-02-19](output/hacker_news_summary_2026-02-19.md) |
| 284 | [2026-02-23](output/hacker_news_summary_2026-02-23.md) |
| 285 | [2026-02-22](output/hacker_news_summary_2026-02-22.md) |
| 286 | [2026-02-20](output/hacker_news_summary_2026-02-20.md) |
| 287 | [2026-02-18](output/hacker_news_summary_2026-02-18.md) |
| 288 | [2026-02-17](output/hacker_news_summary_2026-02-17.md) |
| 289 | [2026-02-13](output/hacker_news_summary_2026-02-13.md) |
| 290 | [2026-02-15](output/hacker_news_summary_2026-02-15.md) |
| 291 | [2026-02-12](output/hacker_news_summary_2026-02-12.md) |
| 292 | [2026-02-16](output/hacker_news_summary_2026-02-16.md) |
| 293 | [2026-02-14](output/hacker_news_summary_2026-02-14.md) |
| 294 | [2026-02-08](output/hacker_news_summary_2026-02-08.md) |
| 295 | [2026-02-07](output/hacker_news_summary_2026-02-07.md) |
| 296 | [2026-02-05](output/hacker_news_summary_2026-02-05.md) |
| 297 | [2026-02-11](output/hacker_news_summary_2026-02-11.md) |
| 298 | [2026-02-09](output/hacker_news_summary_2026-02-09.md) |
| 299 | [2026-02-06](output/hacker_news_summary_2026-02-06.md) |
| 300 | [2026-02-10](output/hacker_news_summary_2026-02-10.md) |
| 301 | [2026-01-31](output/hacker_news_summary_2026-01-31.md) |
| 302 | [2026-02-03](output/hacker_news_summary_2026-02-03.md) |
| 303 | [2026-02-04](output/hacker_news_summary_2026-02-04.md) |
| 304 | [2026-01-29](output/hacker_news_summary_2026-01-29.md) |
| 305 | [2026-02-01](output/hacker_news_summary_2026-02-01.md) |
| 306 | [2026-01-30](output/hacker_news_summary_2026-01-30.md) |
| 307 | [2026-02-02](output/hacker_news_summary_2026-02-02.md) |
| 308 | [2026-01-23](output/hacker_news_summary_2026-01-23.md) |
| 309 | [2026-01-22](output/hacker_news_summary_2026-01-22.md) |
| 310 | [2026-01-27](output/hacker_news_summary_2026-01-27.md) |
| 311 | [2026-01-24](output/hacker_news_summary_2026-01-24.md) |
| 312 | [2026-01-25](output/hacker_news_summary_2026-01-25.md) |
| 313 | [2026-01-26](output/hacker_news_summary_2026-01-26.md) |
| 314 | [2026-01-28](output/hacker_news_summary_2026-01-28.md) |
| 315 | [2026-01-20](output/hacker_news_summary_2026-01-20.md) |
| 316 | [2026-01-19](output/hacker_news_summary_2026-01-19.md) |
| 317 | [2026-01-21](output/hacker_news_summary_2026-01-21.md) |
| 318 | [2026-01-18](output/hacker_news_summary_2026-01-18.md) |
| 319 | [2026-01-16](output/hacker_news_summary_2026-01-16.md) |
| 320 | [2026-01-17](output/hacker_news_summary_2026-01-17.md) |
| 321 | [2026-01-14](output/hacker_news_summary_2026-01-14.md) |
| 322 | [2026-01-15](output/hacker_news_summary_2026-01-15.md) |
| 323 | [2026-01-13](output/hacker_news_summary_2026-01-13.md) |
| 324 | [2026-01-11](output/hacker_news_summary_2026-01-11.md) |
| 325 | [2026-01-12](output/hacker_news_summary_2026-01-12.md) |
| 326 | [2026-01-10](output/hacker_news_summary_2026-01-10.md) |
| 327 | [2026-01-09](output/hacker_news_summary_2026-01-09.md) |
| 328 | [2026-01-07](output/hacker_news_summary_2026-01-07.md) |
| 329 | [2026-01-06](output/hacker_news_summary_2026-01-06.md) |
| 330 | [2026-01-02](output/hacker_news_summary_2026-01-02.md) |
| 331 | [2026-01-08](output/hacker_news_summary_2026-01-08.md) |
| 332 | [2026-01-03](output/hacker_news_summary_2026-01-03.md) |
| 333 | [2026-01-04](output/hacker_news_summary_2026-01-04.md) |
| 334 | [2026-01-05](output/hacker_news_summary_2026-01-05.md) |
| 335 | [2025-12-29](output/hacker_news_summary_2025-12-29.md) |
| 336 | [2025-12-27](output/hacker_news_summary_2025-12-27.md) |
| 337 | [2025-12-31](output/hacker_news_summary_2025-12-31.md) |
| 338 | [2025-12-28](output/hacker_news_summary_2025-12-28.md) |
| 339 | [2025-12-30](output/hacker_news_summary_2025-12-30.md) |
| 340 | [2025-12-26](output/hacker_news_summary_2025-12-26.md) |
| 341 | [2026-01-01](output/hacker_news_summary_2026-01-01.md) |
| 342 | [2025-12-21](output/hacker_news_summary_2025-12-21.md) |
| 343 | [2025-12-22](output/hacker_news_summary_2025-12-22.md) |
| 344 | [2025-12-25](output/hacker_news_summary_2025-12-25.md) |
| 345 | [2025-12-24](output/hacker_news_summary_2025-12-24.md) |
| 346 | [2025-12-20](output/hacker_news_summary_2025-12-20.md) |
| 347 | [2025-12-23](output/hacker_news_summary_2025-12-23.md) |
| 348 | [2025-12-19](output/hacker_news_summary_2025-12-19.md) |
| 349 | [2025-12-13](output/hacker_news_summary_2025-12-13.md) |
| 350 | [2025-12-11](output/hacker_news_summary_2025-12-11.md) |
| 351 | [2025-12-17](output/hacker_news_summary_2025-12-17.md) |
| 352 | [2025-12-14](output/hacker_news_summary_2025-12-14.md) |
| 353 | [2025-12-12](output/hacker_news_summary_2025-12-12.md) |
| 354 | [2025-12-16](output/hacker_news_summary_2025-12-16.md) |
| 355 | [2025-12-15](output/hacker_news_summary_2025-12-15.md) |
| 356 | [2025-12-18](output/hacker_news_summary_2025-12-18.md) |
| 357 | [2025-12-07](output/hacker_news_summary_2025-12-07.md) |
| 358 | [2025-12-05](output/hacker_news_summary_2025-12-05.md) |
| 359 | [2025-12-08](output/hacker_news_summary_2025-12-08.md) |
| 360 | [2025-12-06](output/hacker_news_summary_2025-12-06.md) |
| 361 | [2025-12-10](output/hacker_news_summary_2025-12-10.md) |
| 362 | [2025-12-09](output/hacker_news_summary_2025-12-09.md) |
| 363 | [2025-12-02](output/hacker_news_summary_2025-12-02.md) |
| 364 | [2025-12-04](output/hacker_news_summary_2025-12-04.md) |
| 365 | [2025-12-03](output/hacker_news_summary_2025-12-03.md) |
| 366 | [2025-12-01](output/hacker_news_summary_2025-12-01.md) |
| 367 | [2025-11-30](output/hacker_news_summary_2025-11-30.md) |
| 368 | [2025-11-28](output/hacker_news_summary_2025-11-28.md) |
| 369 | [2025-11-27](output/hacker_news_summary_2025-11-27.md) |
| 370 | [2025-11-29](output/hacker_news_summary_2025-11-29.md) |
| 371 | [2025-11-25](output/hacker_news_summary_2025-11-25.md) |
| 372 | [2025-11-26](output/hacker_news_summary_2025-11-26.md) |
| 373 | [2025-11-23](output/hacker_news_summary_2025-11-23.md) |
| 374 | [2025-11-24](output/hacker_news_summary_2025-11-24.md) |
| 375 | [2025-11-22](output/hacker_news_summary_2025-11-22.md) |
| 376 | [2025-11-20](output/hacker_news_summary_2025-11-20.md) |
| 377 | [2025-11-19](output/hacker_news_summary_2025-11-19.md) |
| 378 | [2025-11-21](output/hacker_news_summary_2025-11-21.md) |
| 379 | [2025-11-18](output/hacker_news_summary_2025-11-18.md) |
| 380 | [2025-11-17](output/hacker_news_summary_2025-11-17.md) |
| 381 | [2025-11-14](output/hacker_news_summary_2025-11-14.md) |
| 382 | [2025-11-16](output/hacker_news_summary_2025-11-16.md) |
| 383 | [2025-11-15](output/hacker_news_summary_2025-11-15.md) |
| 384 | [2025-11-12](output/hacker_news_summary_2025-11-12.md) |
| 385 | [2025-11-13](output/hacker_news_summary_2025-11-13.md) |
| 386 | [2025-11-11](output/hacker_news_summary_2025-11-11.md) |
| 387 | [2025-11-10](output/hacker_news_summary_2025-11-10.md) |
| 388 | [2025-11-09](output/hacker_news_summary_2025-11-09.md) |
| 389 | [2025-11-07](output/hacker_news_summary_2025-11-07.md) |
| 390 | [2025-11-06](output/hacker_news_summary_2025-11-06.md) |
| 391 | [2025-11-08](output/hacker_news_summary_2025-11-08.md) |
| 392 | [2025-11-05](output/hacker_news_summary_2025-11-05.md) |
| 393 | [2025-11-04](output/hacker_news_summary_2025-11-04.md) |
| 394 | [2025-11-03](output/hacker_news_summary_2025-11-03.md) |
| 395 | [2025-11-02](output/hacker_news_summary_2025-11-02.md) |
| 396 | [2025-10-31](output/hacker_news_summary_2025-10-31.md) |
| 397 | [2025-11-01](output/hacker_news_summary_2025-11-01.md) |
| 398 | [2025-10-30](output/hacker_news_summary_2025-10-30.md) |
| 399 | [2025-10-29](output/hacker_news_summary_2025-10-29.md) |
| 400 | [2025-10-27](output/hacker_news_summary_2025-10-27.md) |
| 401 | [2025-10-26](output/hacker_news_summary_2025-10-26.md) |
| 402 | [2025-10-25](output/hacker_news_summary_2025-10-25.md) |
| 403 | [2025-10-23](output/hacker_news_summary_2025-10-23.md) |
| 404 | [2025-10-24](output/hacker_news_summary_2025-10-24.md) |
| 405 | [2025-10-22](output/hacker_news_summary_2025-10-22.md) |
| 406 | [2025-10-21](output/hacker_news_summary_2025-10-21.md) |
| 407 | [2025-10-19](output/hacker_news_summary_2025-10-19.md) |
| 408 | [2025-10-20](output/hacker_news_summary_2025-10-20.md) |
| 409 | [2025-10-17](output/hacker_news_summary_2025-10-17.md) |
| 410 | [2025-10-16](output/hacker_news_summary_2025-10-16.md) |
| 411 | [2025-10-18](output/hacker_news_summary_2025-10-18.md) |
| 412 | [2025-10-14](output/hacker_news_summary_2025-10-14.md) |
| 413 | [2025-10-15](output/hacker_news_summary_2025-10-15.md) |
| 414 | [2025-10-13](output/hacker_news_summary_2025-10-13.md) |
| 415 | [2025-10-12](output/hacker_news_summary_2025-10-12.md) |
| 416 | [2025-10-11](output/hacker_news_summary_2025-10-11.md) |
| 417 | [2025-10-09](output/hacker_news_summary_2025-10-09.md) |
| 418 | [2025-10-10](output/hacker_news_summary_2025-10-10.md) |
| 419 | [2025-10-07](output/hacker_news_summary_2025-10-07.md) |
| 420 | [2025-10-08](output/hacker_news_summary_2025-10-08.md) |
| 421 | [2025-10-05](output/hacker_news_summary_2025-10-05.md) |
| 422 | [2025-10-04](output/hacker_news_summary_2025-10-04.md) |
| 423 | [2025-10-06](output/hacker_news_summary_2025-10-06.md) |
| 424 | [2025-10-02](output/hacker_news_summary_2025-10-02.md) |
| 425 | [2025-10-03](output/hacker_news_summary_2025-10-03.md) |
| 426 | [2025-10-01](output/hacker_news_summary_2025-10-01.md) |
| 427 | [2025-09-30](output/hacker_news_summary_2025-09-30.md) |
| 428 | [2025-09-28](output/hacker_news_summary_2025-09-28.md) |
| 429 | [2025-09-29](output/hacker_news_summary_2025-09-29.md) |
| 430 | [2025-09-26](output/hacker_news_summary_2025-09-26.md) |
| 431 | [2025-09-27](output/hacker_news_summary_2025-09-27.md) |
| 432 | [2025-09-24](output/hacker_news_summary_2025-09-24.md) |
| 433 | [2025-09-25](output/hacker_news_summary_2025-09-25.md) |
| 434 | [2025-09-23](output/hacker_news_summary_2025-09-23.md) |
| 435 | [2025-09-22](output/hacker_news_summary_2025-09-22.md) |
| 436 | [2025-09-21](output/hacker_news_summary_2025-09-21.md) |
| 437 | [2025-09-20](output/hacker_news_summary_2025-09-20.md) |
| 438 | [2025-09-19](output/hacker_news_summary_2025-09-19.md) |
| 439 | [2025-09-18](output/hacker_news_summary_2025-09-18.md) |
| 440 | [2025-09-15](output/hacker_news_summary_2025-09-15.md) |
| 441 | [2025-09-16](output/hacker_news_summary_2025-09-16.md) |
| 442 | [2025-09-17](output/hacker_news_summary_2025-09-17.md) |
| 443 | [2025-09-13](output/hacker_news_summary_2025-09-13.md) |
| 444 | [2025-09-14](output/hacker_news_summary_2025-09-14.md) |
| 445 | [2025-09-11](output/hacker_news_summary_2025-09-11.md) |
| 446 | [2025-09-12](output/hacker_news_summary_2025-09-12.md) |
| 447 | [2025-09-10](output/hacker_news_summary_2025-09-10.md) |
| 448 | [2025-09-09](output/hacker_news_summary_2025-09-09.md) |
| 449 | [2025-09-07](output/hacker_news_summary_2025-09-07.md) |
| 450 | [2025-09-08](output/hacker_news_summary_2025-09-08.md) |
| 451 | [2025-09-05](output/hacker_news_summary_2025-09-05.md) |
| 452 | [2025-09-06](output/hacker_news_summary_2025-09-06.md) |
| 453 | [2025-09-04](output/hacker_news_summary_2025-09-04.md) |
| 454 | [2025-09-03](output/hacker_news_summary_2025-09-03.md) |
| 455 | [2025-09-02](output/hacker_news_summary_2025-09-02.md) |
| 456 | [2025-09-01](output/hacker_news_summary_2025-09-01.md) |
| 457 | [2025-08-29](output/hacker_news_summary_2025-08-29.md) |
| 458 | [2025-08-31](output/hacker_news_summary_2025-08-31.md) |
| 459 | [2025-08-30](output/hacker_news_summary_2025-08-30.md) |
| 460 | [2025-08-28](output/hacker_news_summary_2025-08-28.md) |
| 461 | [2025-08-27](output/hacker_news_summary_2025-08-27.md) |
| 462 | [2025-08-24](output/hacker_news_summary_2025-08-24.md) |
| 463 | [2025-08-25](output/hacker_news_summary_2025-08-25.md) |
| 464 | [2025-08-26](output/hacker_news_summary_2025-08-26.md) |
| 465 | [2025-08-21](output/hacker_news_summary_2025-08-21.md) |
| 466 | [2025-08-23](output/hacker_news_summary_2025-08-23.md) |
| 467 | [2025-08-22](output/hacker_news_summary_2025-08-22.md) |
| 468 | [2025-08-20](output/hacker_news_summary_2025-08-20.md) |
| 469 | [2025-08-19](output/hacker_news_summary_2025-08-19.md) |
| 470 | [2025-08-17](output/hacker_news_summary_2025-08-17.md) |
| 471 | [2025-08-18](output/hacker_news_summary_2025-08-18.md) |
| 472 | [2025-08-15](output/hacker_news_summary_2025-08-15.md) |
| 473 | [2025-08-16](output/hacker_news_summary_2025-08-16.md) |
| 474 | [2025-08-14](output/hacker_news_summary_2025-08-14.md) |
| 475 | [2025-08-13](output/hacker_news_summary_2025-08-13.md) |
| 476 | [2025-08-12](output/hacker_news_summary_2025-08-12.md) |
| 477 | [2025-08-11](output/hacker_news_summary_2025-08-11.md) |
| 478 | [2025-08-09](output/hacker_news_summary_2025-08-09.md) |
| 479 | [2025-08-10](output/hacker_news_summary_2025-08-10.md) |
| 480 | [2025-08-07](output/hacker_news_summary_2025-08-07.md) |
| 481 | [2025-08-08](output/hacker_news_summary_2025-08-08.md) |
| 482 | [2025-08-06](output/hacker_news_summary_2025-08-06.md) |
| 483 | [2025-08-05](output/hacker_news_summary_2025-08-05.md) |
| 484 | [2025-08-04](output/hacker_news_summary_2025-08-04.md) |
| 485 | [2025-08-03](output/hacker_news_summary_2025-08-03.md) |
| 486 | [2025-08-01](output/hacker_news_summary_2025-08-01.md) |
| 487 | [2025-08-02](output/hacker_news_summary_2025-08-02.md) |
| 488 | [2025-07-30](output/hacker_news_summary_2025-07-30.md) |
| 489 | [2025-07-31](output/hacker_news_summary_2025-07-31.md) |
| 490 | [2025-07-29](output/hacker_news_summary_2025-07-29.md) |
| 491 | [2025-07-27](output/hacker_news_summary_2025-07-27.md) |
| 492 | [2025-07-28](output/hacker_news_summary_2025-07-28.md) |
| 493 | [2025-07-25](output/hacker_news_summary_2025-07-25.md) |
| 494 | [2025-07-26](output/hacker_news_summary_2025-07-26.md) |
| 495 | [2025-07-23](output/hacker_news_summary_2025-07-23.md) |
| 496 | [2025-07-24](output/hacker_news_summary_2025-07-24.md) |
| 497 | [2025-07-22](output/hacker_news_summary_2025-07-22.md) |
| 498 | [2025-07-21](output/hacker_news_summary_2025-07-21.md) |
| 499 | [2025-07-19](output/hacker_news_summary_2025-07-19.md) |
| 500 | [2025-07-20](output/hacker_news_summary_2025-07-20.md) |
| 501 | [2025-07-18](output/hacker_news_summary_2025-07-18.md) |
| 502 | [2025-07-17](output/hacker_news_summary_2025-07-17.md) |
| 503 | [2025-07-15](output/hacker_news_summary_2025-07-15.md) |
| 504 | [2025-07-16](output/hacker_news_summary_2025-07-16.md) |
| 505 | [2025-07-12](output/hacker_news_summary_2025-07-12.md) |
| 506 | [2025-07-13](output/hacker_news_summary_2025-07-13.md) |
| 507 | [2025-07-14](output/hacker_news_summary_2025-07-14.md) |
| 508 | [2025-07-10](output/hacker_news_summary_2025-07-10.md) |
| 509 | [2025-07-11](output/hacker_news_summary_2025-07-11.md) |
| 510 | [2025-07-09](output/hacker_news_summary_2025-07-09.md) |
| 511 | [2025-07-08](output/hacker_news_summary_2025-07-08.md) |
| 512 | [2025-07-07](output/hacker_news_summary_2025-07-07.md) |
| 513 | [2025-07-06](output/hacker_news_summary_2025-07-06.md) |
| 514 | [2025-07-04](output/hacker_news_summary_2025-07-04.md) |
| 515 | [2025-07-05](output/hacker_news_summary_2025-07-05.md) |
| 516 | [2025-07-03](output/hacker_news_summary_2025-07-03.md) |
| 517 | [2025-07-02](output/hacker_news_summary_2025-07-02.md) |
| 518 | [2025-06-30](output/hacker_news_summary_2025-06-30.md) |
| 519 | [2025-07-01](output/hacker_news_summary_2025-07-01.md) |
| 520 | [2025-06-28](output/hacker_news_summary_2025-06-28.md) |
| 521 | [2025-06-29](output/hacker_news_summary_2025-06-29.md) |
| 522 | [2025-06-27](output/hacker_news_summary_2025-06-27.md) |
| 523 | [2025-06-26](output/hacker_news_summary_2025-06-26.md) |
| 524 | [2025-06-25](output/hacker_news_summary_2025-06-25.md) |
| 525 | [2025-06-24](output/hacker_news_summary_2025-06-24.md) |
| 526 | [2025-06-23](output/hacker_news_summary_2025-06-23.md) |
| 527 | [2025-06-22](output/hacker_news_summary_2025-06-22.md) |
| 528 | [2025-06-20](output/hacker_news_summary_2025-06-20.md) |
| 529 | [2025-06-21](output/hacker_news_summary_2025-06-21.md) |
| 530 | [2025-06-19](output/hacker_news_summary_2025-06-19.md) |
| 531 | [2025-06-17](output/hacker_news_summary_2025-06-17.md) |
| 532 | [2025-06-18](output/hacker_news_summary_2025-06-18.md) |
| 533 | [2025-06-16](output/hacker_news_summary_2025-06-16.md) |
| 534 | [2025-06-14](output/hacker_news_summary_2025-06-14.md) |
| 535 | [2025-06-15](output/hacker_news_summary_2025-06-15.md) |
| 536 | [2025-06-13](output/hacker_news_summary_2025-06-13.md) |
| 537 | [2025-06-12](output/hacker_news_summary_2025-06-12.md) |
| 538 | [2025-06-11](output/hacker_news_summary_2025-06-11.md) |
| 539 | [2025-06-10](output/hacker_news_summary_2025-06-10.md) |
| 540 | [2025-06-08](output/hacker_news_summary_2025-06-08.md) |
| 541 | [2025-06-09](output/hacker_news_summary_2025-06-09.md) |
| 542 | [2025-06-07](output/hacker_news_summary_2025-06-07.md) |
| 543 | [2025-06-06](output/hacker_news_summary_2025-06-06.md) |
| 544 | [2025-06-05](output/hacker_news_summary_2025-06-05.md) |
| 545 | [2025-06-04](output/hacker_news_summary_2025-06-04.md) |
| 546 | [2025-06-03](output/hacker_news_summary_2025-06-03.md) |
| 547 | [2025-06-01](output/hacker_news_summary_2025-06-01.md) |
| 548 | [2025-06-02](output/hacker_news_summary_2025-06-02.md) |
| 549 | [2025-05-31](output/hacker_news_summary_2025-05-31.md) |
| 550 | [2025-05-30](output/hacker_news_summary_2025-05-30.md) |
| 551 | [2025-05-29](output/hacker_news_summary_2025-05-29.md) |
| 552 | [2025-05-28](output/hacker_news_summary_2025-05-28.md) |
| 553 | [2025-05-27](output/hacker_news_summary_2025-05-27.md) |
| 554 | [2025-05-26](output/hacker_news_summary_2025-05-26.md) |
| 555 | [2025-05-25](output/hacker_news_summary_2025-05-25.md) |
| 556 | [2025-05-24](output/hacker_news_summary_2025-05-24.md) |
| 557 | [2025-05-23](output/hacker_news_summary_2025-05-23.md) |
| 558 | [2025-05-22](output/hacker_news_summary_2025-05-22.md) |
| 559 | [2025-05-21](output/hacker_news_summary_2025-05-21.md) |
| 560 | [2025-05-20](output/hacker_news_summary_2025-05-20.md) |
| 561 | [2025-05-18](output/hacker_news_summary_2025-05-18.md) |
| 562 | [2025-05-19](output/hacker_news_summary_2025-05-19.md) |
| 563 | [2025-05-16](output/hacker_news_summary_2025-05-16.md) |
| 564 | [2025-05-17](output/hacker_news_summary_2025-05-17.md) |
| 565 | [2025-05-14](output/hacker_news_summary_2025-05-14.md) |
| 566 | [2025-05-15](output/hacker_news_summary_2025-05-15.md) |
| 567 | [2025-05-13](output/hacker_news_summary_2025-05-13.md) |
| 568 | [2025-05-12](output/hacker_news_summary_2025-05-12.md) |
| 569 | [2025-05-10](output/hacker_news_summary_2025-05-10.md) |
| 570 | [2025-05-11](output/hacker_news_summary_2025-05-11.md) |
| 571 | [2025-05-08](output/hacker_news_summary_2025-05-08.md) |
| 572 | [2025-05-09](output/hacker_news_summary_2025-05-09.md) |
| 573 | [2025-05-07](output/hacker_news_summary_2025-05-07.md) |
| 574 | [2025-05-06](output/hacker_news_summary_2025-05-06.md) |
| 575 | [2025-05-04](output/hacker_news_summary_2025-05-04.md) |
| 576 | [2025-05-05](output/hacker_news_summary_2025-05-05.md) |
| 577 | [2025-05-02](output/hacker_news_summary_2025-05-02.md) |
| 578 | [2025-05-03](output/hacker_news_summary_2025-05-03.md) |
| 579 | [2025-04-29](output/hacker_news_summary_2025-04-29.md) |
| 580 | [2025-05-01](output/hacker_news_summary_2025-05-01.md) |
| 581 | [2025-04-30](output/hacker_news_summary_2025-04-30.md) |
| 582 | [2025-04-28](output/hacker_news_summary_2025-04-28.md) |
| 583 | [2025-04-27](output/hacker_news_summary_2025-04-27.md) |
| 584 | [2025-04-25](output/hacker_news_summary_2025-04-25.md) |
| 585 | [2025-04-26](output/hacker_news_summary_2025-04-26.md) |
| 586 | [2025-04-23](output/hacker_news_summary_2025-04-23.md) |
| 587 | [2025-04-24](output/hacker_news_summary_2025-04-24.md) |
| 588 | [2025-04-21](output/hacker_news_summary_2025-04-21.md) |
| 589 | [2025-04-22](output/hacker_news_summary_2025-04-22.md) |
| 590 | [2025-04-19](output/hacker_news_summary_2025-04-19.md) |
| 591 | [2025-04-20](output/hacker_news_summary_2025-04-20.md) |
| 592 | [2025-04-18](output/hacker_news_summary_2025-04-18.md) |
| 593 | [2025-04-17](output/hacker_news_summary_2025-04-17.md) |
| 594 | [2025-04-16](output/hacker_news_summary_2025-04-16.md) |
| 595 | [2025-04-15](output/hacker_news_summary_2025-04-15.md) |
| 596 | [2025-04-14](output/hacker_news_summary_2025-04-14.md) |
| 597 | [2025-04-13](output/hacker_news_summary_2025-04-13.md) |
| 598 | [2025-04-12](output/hacker_news_summary_2025-04-12.md) |
| 599 | [2025-04-11](output/hacker_news_summary_2025-04-11.md) |
| 600 | [2025-04-04](output/hacker_news_summary_2025-04-04.md) |
| 601 | [2025-04-02](output/hacker_news_summary_2025-04-02.md) |
| 602 | [2025-04-09](output/hacker_news_summary_2025-04-09.md) |
| 603 | [2025-04-08](output/hacker_news_summary_2025-04-08.md) |
| 604 | [2025-04-07](output/hacker_news_summary_2025-04-07.md) |
| 605 | [2025-04-06](output/hacker_news_summary_2025-04-06.md) |
| 606 | [2025-04-03](output/hacker_news_summary_2025-04-03.md) |
| 607 | [2025-04-05](output/hacker_news_summary_2025-04-05.md) |
| 608 | [2025-03-29](output/hacker_news_summary_2025-03-29.md) |
| 609 | [2025-03-30](output/hacker_news_summary_2025-03-30.md) |
| 610 | [2025-03-21](output/hacker_news_summary_2025-03-21.md) |
| 611 | [2025-03-22](output/hacker_news_summary_2025-03-22.md) |
| 612 | [2025-03-26](output/hacker_news_summary_2025-03-26.md) |
| 613 | [2025-03-28](output/hacker_news_summary_2025-03-28.md) |
| 614 | [2025-03-23](output/hacker_news_summary_2025-03-23.md) |
| 615 | [2025-03-31](output/hacker_news_summary_2025-03-31.md) |
| 616 | [2025-03-24](output/hacker_news_summary_2025-03-24.md) |
| 617 | [2025-03-20](output/hacker_news_summary_2025-03-20.md) |
| 618 | [2025-03-25](output/hacker_news_summary_2025-03-25.md) |
| 619 | [2025-03-27](output/hacker_news_summary_2025-03-27.md) |
| 620 | [2025-04-01](output/hacker_news_summary_2025-04-01.md) |
| 621 | [2025-03-19](output/hacker_news_summary_2025-03-19.md) |
