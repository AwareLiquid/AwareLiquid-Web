# HyperCode for Finance — zero-budget launch pack

Target: finance professionals in Hong Kong, Singapore, London and New York (IB / PE / corp dev / FA), plus overseas Chinese finance professionals.
Primary asset: https://awareliquid.ai/ai-for-finance
Secondary asset: the free valuation tool at https://awareliquid.ai/valuation

Before you post:
- Run one real, non-confidential workflow (a fictional CIM, a public 10-K, or a sample model) and capture the actual output. Replace the illustrative numbers in these drafts with what you actually got.
- If the agent needed a correction, say so. The credibility comes from showing the assumptions and the review step, not from claiming a perfect first pass.
- Use non-confidential or fictional files in every public demo.
- Never claim the output is investment advice or ready to send without review.
- One real workflow beats ten feature lists.

## 7-day schedule

| Day | Action | Channel | Link |
|---|---|---|---|
| 1 | Post 1 + 20 personalised DMs | LinkedIn | `?utm_source=linkedin&utm_medium=social&utm_campaign=finance_launch` |
| 2 | Chinese post + 5 helpful comments | 小红书 | `?utm_source=xiaohongshu&utm_medium=social&utm_campaign=finance_launch` |
| 3 | Post 2 + 20 DMs | LinkedIn | same LinkedIn link |
| 4 | 60-second screen recording: CIM → memo | LinkedIn / X | same |
| 5 | Long answer: "Can AI build a DCF?" | 知乎 | `?utm_source=zhihu&utm_medium=social&utm_campaign=finance_launch` |
| 6 | Post 3 + a short case study | LinkedIn | same |
| 7 | Review UTM / App Store campaign data; double down on the best source | — | — |

## LinkedIn post 1 — the demo

Most "AI for finance" demos stop at a chat answer.

I wanted to see if an agent could do the actual deal work: read a CIM, build a DCF, pressure-test the assumptions, and write the IC memo.

I gave HyperCode one instruction:

"Read this CIM. Build a 5-year DCF at a 12% WACC and 3% terminal growth. Flag every assumption you had to make and list the open diligence questions."

It planned the steps, pulled the numbers, built the model, and returned the memo plus a list of assumptions I could challenge.

The useful part wasn't speed. It was that the work was inspectable: every assumption and source was visible.

If you work in IB / PE / corp dev and want to try it on a non-confidential file, the desktop app runs locally. Link in comments.

## LinkedIn post 2 — the insight

The bottleneck in finance isn't the analysis. It's the three hours before it: finding the file, cleaning the export, reconciling the numbers, formatting the memo.

That's the layer agents are starting to own. Not "replace the analyst" — remove the assembly work so the analyst can spend time on judgment.

We built HyperCode for that layer: one instruction, multi-step work, finished artifacts, assumptions visible.

Desktop runs locally. iPhone/iPad workspace for when you're on the move.

## LinkedIn post 3 — the standard

A DCF is not a prompt. It's a chain:

source data → revenue build → margins → FCF → WACC → terminal value → sensitivities → assumptions → review.

An agent is useful only if it can hold that chain and show its work.

That's the bar we're building against.

## X / Twitter thread

1/ Most "AI for finance" tools give you a chat answer. I wanted the actual deliverable: CIM → DCF → IC memo.

2/ I gave HyperCode one instruction: "Read this CIM. Build a 5-year DCF at a 12% WACC and 3% terminal growth. Flag every assumption and list the open diligence questions."

3/ It planned the steps, pulled the numbers, built the model, and returned the memo + assumptions I could challenge.

4/ The point isn't speed. It's inspectability: every assumption and source is visible.

5/ Desktop runs locally. Try it on a non-confidential file: https://awareliquid.ai/ai-for-finance

## 小红书 post

在投行 / PE / 战投做估值，最耗时的从来不是 DCF 本身。

是找数、贴数、对格式、写 memo、列 open questions。

最近试了一个思路：把 CIM / 年报 / Excel 丢给 AI agent，让它按投委会的格式跑一遍：

- 5 年 DCF，WACC 12%，永续增长 3%
- 敏感性分析
- 每个假设单独列出来
- 还缺哪些尽调问题

它会把步骤和假设都摊开，方便你逐条 challenge。

桌面版本地跑，文件不上传；手机版是隔离的云端工作区。

适合：投行 / PE / 战投 / FA / 公司战略。

想试的可以搜 HyperCode AI，或评论区留「估值」。
（用非机密文件测试；输出不构成投资建议。）

## 知乎回答框架

Title: AI 能帮你做 DCF 吗？我拿一份 CIM 试了一次

1. 先说结论：能做的是"把流程跑起来"，不是"替你做判断"。
2. 拆解 DCF 的链条：数据、收入、利润率、FCF、WACC、永续、敏感性、假设。
3. 哪些环节 AI 已经能接：读文件、清洗、建表、跑公式、写 memo、列问题。
4. 哪些环节必须人来做：假设是否合理、交易背景、管理层质量、可比公司选择。
5. 一个真实工作流：CIM → 5 年 DCF → 敏感性 → IC memo → open questions。
6. 工具选择：本地 vs 云端、数据隔离、BYOK、价格。
7. 结尾 CTA：用非机密文件试一次，重点看它有没有把假设摊开。

## Cold DM / email

Hi [Name] — I saw your work on [deal / sector]. I'm building HyperCode, an AI agent for the work behind the deal: CIM → DCF → IC memo, and contract review. I'm looking for 10 finance professionals to try it on a non-confidential file and tell me where it breaks. No pitch, no commitment — would you be open to a 15-minute look?

## Target searches

LinkedIn:
- `("investment banking" OR "private equity" OR "corporate development") AND (Hong Kong OR Singapore OR London OR New York)`
- Filter: 2nd degree, current company, recent activity.
- Search posts for "DCF", "CIM", "investment memo", "financial modeling".

小红书:
- 投行 估值
- PE 实习
- DCF 模板
- 金融建模
- 留学生 金融

知乎:
- 投行 估值
- PE 工作
- DCF
- 财务建模

Communities:
- Wall Street Oasis, r/FinancialCareers, CFA societies, HK/SG finance WhatsApp/Telegram groups, university finance clubs.

## Tracking

Use the campaign links above. The finance page stores `utm_*` in localStorage and appends them to the download and App Store buttons, so App Store campaign tokens and the download logs line up with the source.

App Store campaign link:
`https://apps.apple.com/app/id6826464018?pt=1183726&ct=finance_page`

## What to measure

- Page views: `/ai-for-finance` (Caddy logs)
- CTA clicks: download / App Store / walkthrough
- App Store impressions → product page views → downloads (App Store Connect)
- Activation: first message / first task completed
- Paid conversion: trial → Pro

Kill a channel if it produces clicks but no activation after 20 conversations.
