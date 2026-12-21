---
name: gemini-api-cli
description: 用官方 Gemini API CLI 调用 Gemini 模型、生成图片/音频/视频、分析文件或启动托管 agent。仅在用户说要用 Gemini、或任务需要 Gemini 的生成与分析能力时使用。需要 GEMINI_API_KEY，用户在 Google AI Studio 自己创建，绝不在聊天里发。
---

# Gemini API CLI

官方命令行客户端（google-gemini/gemini-api-cli，v0.5.1），已装好：

- 二进制：`~/workspace/tools/gemini-api/gemini-api`
- 完整用法：`~/workspace/tools/skill-installs/nathan-13/gemini-api-cli/USAGE.md`
- 校验：v0.5.1 Linux x86_64 发布包 SHA-256 已核对通过，`--help` 实跑正常。

## 前置：API Key（用户自己动手）

- Key 在 Google AI Studio 创建：https://aistudio.google.com/docs/api-key
- 二进制自己会拦：没 Key 时它明确要求用户手动创建，不要替用户跑 `configure`。
- Key 交过来走 Secure Vault（`credentials.request_api_access`），绝不进聊天、文件或 memory；拿到后设 `GEMINI_API_KEY` 或跑 `gemini-api configure --api-key`（交互式会存进系统钥匙串或 `~/.config/gemini-api/config.yaml`）。
- 查当前配置与凭据来源：`gemini-api whoami`

## 用法

```bash
export PATH="$HOME/workspace/tools/gemini-api:$PATH"
gemini-api image "A friendly robot mascot for a developer tool" --out ./assets/
gemini-api agent --help
```

- `--dry-run`：只预览 API 调用，不真发。
- 无 Key 时先停下来问用户要 Key，不要反复重试。

## 注意

- 这是按量计费的 API 调用，不是免费额度；生成前先跟用户确认要花多少。
- 生成的图片/音视频按任务要求落地到 workspace，路径当场告诉用户。
