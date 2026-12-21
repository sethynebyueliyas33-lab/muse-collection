---
name: subscription-audit
description: 订阅扣费审计：12 个月循环扣费成表，只分析不取消。
---

# subscription-audit

Audit my recurring charges for the last [12] months using [receipts in email / the finance account I connected].

Output a table: merchant, amount, billing cycle, first seen, last charge, evidence link, and whether it looks unused (no related activity found). Total the monthly and yearly cost. Mark anything uncertain.

Analyze only. Do not cancel, change, pause or contact any merchant. For each candidate I might cancel, list the cancellation steps and the refund policy, then stop. If I pick one, show me the exact action and wait for approval before doing it.

---

来源：iamaanahmad/everything-muse（MIT），prompts/subscription-audit.md 原文照录。
