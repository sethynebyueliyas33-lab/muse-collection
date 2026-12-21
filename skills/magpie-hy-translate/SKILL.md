# Magpie Hy Translate

腾讯混元翻译（Hy 翻译 Chrome 扩展背后的接口）的 Magpie/OpenCode provider 插件。免腾讯账号、免 Cookie、免 API Key，匿名登录自动续期。

## 来源

- 仓库：https://github.com/cdredfox/magpie-hy-translate
- 141★、14 forks、MIT，创建 2026-11-28
- 原帖：@haoge6699 https://x.com/haoge6699/status/2130695969809350985

## 安装

Magpie CLI（yetone/magpie v0.1.6046，`~/workspace/work/magpie-hy-translate/magpie-cli`）：

```bash
magpie plugin add github:cdredfox/magpie-hy-translate
magpie plugin login txhy-translate   # 匿名登录，不用填任何内容
magpie provider test txhy-translate hy
```

## 模型与风格

- 模型：`txhy-translate/hy`（默认）、`hy:selection`、`hy:word`、`hy:sidebar`
- 风格后缀 `@风格`：academic、casual、science、business、news、promo、novel、legal
- 支持 38 种语言；只翻译最后一条 user 文本，无对话记忆

## 实测（2026-12-09）

- `bun test`：45 pass，0 fail
- 库级实测（`_internal.translateAll` + `createAuthClient`）：中译英“这是一个测试句子，用来验证翻译接口是否正常工作。”→“This is a test sentence used to verify whether the translation interface is working properly.”；英译中“The quick brown fox jumps over the lazy dog.”→“敏捷的棕色狐狸跃过懒狗。”（上游回了 `<x0></x0>` / `<x1>……</x1>` 占位标签，插件原样透传）
- Magpie 侧：plugin add 成功（opencode-txhy-translate-auth 0.1.1），匿名登录成功，`provider test` ✓ chat 2043ms

## 合规风险（README 原话，如实记）

- 调的是 Hy 翻译扩展的未公开网页接口，不是官方开放 API；未取得腾讯专项授权，匿名登录不等于使用授权
- 不要绕过平台限制（验证码、限流、访问控制）；平台拒绝访问或要求停止时应停止调用
- 商业使用/对外服务前需单独评估；翻译文本发往腾讯服务器，涉密内容先评估
- 凭据是自动生成的匿名 token，存 Magpie 配置目录 `plugin-auth.json`（600），勿分享

## 限制

- Magpie 本体是桌面应用 + CLI，本机只装了 CLI（`magpie-cli-linux-amd64` v0.1.6046），未验证桌面端
- 接口变更、限流或封禁风险自担；重要内容自行核验翻译结果
