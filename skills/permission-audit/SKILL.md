---
name: permission-audit
description: 连接器权限审计：逐个报读写范围和审批设置，只检查不改。
---

# permission-audit

Review every connector and permission I've granted you.

For each connector report: what you can read, what you can change, whether sensitive actions need approval every time, whether you can act without me asking (background or scheduled tasks), and the last time it was used.

Recommend the least-privilege setting for each, with a reason. Flag anything unused for 30+ days, custom connectors Meta hasn't reviewed, and any standing "always allow" permission.

Inspect only. Do not revoke, disconnect or change anything. Give me the list and let me do it in Settings.

---

来源：iamaanahmad/everything-muse（MIT），prompts/permission-audit.md 原文照录。
