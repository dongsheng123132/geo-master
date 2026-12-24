# GEO Master（GEO 优化大师 Skill · AI Buyer Visibility Audit）

[![Official Site](https://img.shields.io/badge/Official%20Site-hequbing.com%2Fgeo-C8281E)](https://www.hequbing.com/geo)
[![Free Buyer Question Builder](https://img.shields.io/badge/Free%20Tool-10%20Buyer%20Questions-1A1A1A)](https://www.hequbing.com/geo#buyer-questions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **AI Buyer Visibility Audit** — An open-source GEO (Generative Engine Optimization) & AI procurement shortlist auditing skill for Chinese manufacturers, export websites, and B2B factories.
>
> 面向中国制造工厂、外贸独立站与 B2B 企业的开源 **GEO（生成式引擎优化）自查技能**。输入官网网址和一笔最想接的订单，查清当全球采购问 **ChatGPT / Gemini / Claude / DeepSeek / 豆包** 时，你的厂为什么没进初选名单。

Maintained by **[贺去病 AI 咨询 · He Qubing AI Consulting](https://www.hequbing.com/geo)**（深圳 · 本名贺方升，[关于作者](https://www.hequbing.com/about)）.

- **[2026 制造业 GEO 获客白皮书](https://www.hequbing.com/manufacturing-geo-2026)** · [14 页 PDF、样本与复测表](./reports/manufacturing-geo-2026/)
- **准备询价** · [发给三家的询价单](./templates/geo-vendor-brief.md) · [下载 Excel 比价表](https://www.hequbing.com/geo-vendor-comparison.xlsx) · [五平台自测样例](https://www.hequbing.com/geo#sample)
- **官网服务与报价**：[https://www.hequbing.com/geo](https://www.hequbing.com/geo)
- **免费在线采购题单生成器（无需留资）**：[https://www.hequbing.com/geo#buyer-questions](https://www.hequbing.com/geo#buyer-questions)
- **实战文章**：[《采购先问 AI，你的工厂能进初选吗？》](https://blog.hequbing.com/post?slug=factory-geo-seo)
- **技能直连地址**：[https://www.hequbing.com/geo-master/SKILL.md](https://www.hequbing.com/geo-master/SKILL.md)

---

## 为什么做这个工具？ / Why GEO Master?

很多工厂最值钱的竞争力，躺在业务员的微信里（比如“7 天先寄 1 台首件装机演示，剩下 49 台签样后排产”），官网上却只写了“来图定制、交期稳定”。

AI 读不到你的微信聊天记录，只能读你公开在网上的页面。**GEO Master** 不给你打一个虚无缥缈的“82 分”，而是做 5 件实事：

1. **官网体检**（`scripts/audit_site.py`）：零依赖检测页面可抓取性、静态正文、Canonical、JSON-LD、`llms.txt`、空话比例与询价入口。
2. **采购题单生成**：按产品、地区、数量、交期自动生成 10 道中英文真实采购问法。
3. **同行证据对照**：拆解竞品页面里哪句话替采购消除了疑虑，列出你的缺失字段。
4. **页面整改草稿**：把业务员的赢单回答写成可直接放上官网的 FAQ 与英文采购说明（需工厂核准的参数自动标 `[待核准]`）。
5. **5 平台复测追踪表**（`templates/retest.csv`）：覆盖豆包、DeepSeek、ChatGPT、Gemini、Claude，区分无品牌主动推荐与品牌核对。

---

## 快速安装与使用

### 1. 通用 AI 编程客户端（Claude Code / Codex / Cursor / Antigravity / OpenClaw）

将本仓库克隆到本地，把 `geo-master-skill` 目录放进对应客户端的 `skills/` 目录：

```bash
# 克隆后复制到你的全局 skills 目录
git clone https://github.com/dongsheng123132/geo-master.git
cp -r geo-master ~/.agents/skills/geo-master
```

安装后，直接对 AI 说：

> 用 geo-master 体检一下我们的官网 `https://example.com`，我们是佛山钣金加工厂，想接“首批 50 台工业机箱、7 天寄首件”的海外采购订单。

### 2. 单独运行本地网页体检脚本（无需任何第三方依赖，Python 3.8+）

```bash
python3 scripts/audit_site.py https://www.hequbing.com/geo
```

---

## 项目结构

```text
geo-master/
├── SKILL.md                      # AI Agent 技能主指令
├── README.md                     # 使用与安装说明
├── scripts/
│   └── audit_site.py             # 零依赖官网 GEO 可抓取性与内容体检脚本
├── references/
│   └── buyer-questions.md        # 工厂与外贸采购高频提问模板库
└── templates/
    └── retest.csv                # 豆包/DeepSeek/ChatGPT/Gemini/Claude 复测记录表
```

---

## 需要人工代测或 90 天落地整改？

- **免费在线采购题单生成器**：[www.hequbing.com/geo#buyer-questions](https://www.hequbing.com/geo#buyer-questions)（无需留资，本地生成）
- **人工免费快查**：10 个真实采购问题 × 5 个主流 AI 平台，附完整回答截图与缺失原因分析
- **90 天 GEO 优化服务**：30,000 元起，开工前约定问题、平台和周期，按月复测，透明验收，不保排名

官网：[www.hequbing.com/geo](https://www.hequbing.com/geo) ｜ 关于作者：[www.hequbing.com/about](https://www.hequbing.com/about)

## License

MIT License — 欢迎自由使用、修改与二次分发。
