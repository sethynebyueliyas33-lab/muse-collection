---
name: video-skills
description: 视频前期策划和字幕：用 muse-video 做剧本、分镜、美术方向和提示词，用 video-subtitle 做自动字幕烧录。只做前期，不直接出成片。
---

# 视频技能

先说清楚边界：**这套东西只做视频的前期策划和字幕，不直接生成视频。** 剧本、分镜、美术方向、提示词做完后，成片要走下游工具（Seedance、Kling、ComfyUI、HyperFrames）或手动制作。凡是承诺“一个 skill 直接出成片”的，先怀疑。

## 核心 skill：muse-video（前期策划）

- 来源：[LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill)，MIT 协议，v0.36.7。
- 定位：AI 视频前期策划引擎，产出 Creative Package（剧本 + 分镜 + 美术 + 提示词）。
- 包含：38 个技法案例库、6 角色制作组流程、Phase 7.5 模型编译（Seedance 2.0 / ComfyUI / Kling / HyperFrames）。
- **不做**：实际视频渲染、AI 生图、生视频。
- 安装（二选一）：

```bash
npx skills add LuoJiangYong/muse-video-skill@muse-video
```

  如果上面装不上，克隆仓库后把里面的 `muse-video` 文件夹拷到 `~/workspace/custom-skills/`。

- 安全检查结论（2026-12-06）：它的 9 个 Python 脚本里没有网络请求、没有 subprocess、没有 eval/exec、不碰凭证，可以装。
- 适用场景：60 秒中文竖屏短视频的前期策划（广告、产品演示、科普、剧情短片）。先出小方案确认方向，再往大做。

## 字幕：video-subtitle（最实用的一个）

8 个视频 skill 筛选下来（2026-12-06，只读筛选，没装没测），对 60 秒中文竖屏视频最有用的是 **video-subtitle**：自动字幕 + 烧录，本地 ffmpeg + whisper 跑。

| Skill | 结论 |
|---|---|
| video-subtitle | 最有用：自动字幕 + 烧录，本地 ffmpeg + whisper |
| WhisperX、Subtitle Sync | video-subtitle 的上游组件，不是独立的完整方案 |
| Motion Captions | 没验证出是独立 skill |
| Short Translate | 翻译字幕用，需要 ElevenLabs key |
| Video Translate | 视频翻译，需要 HeyGen key |
| Lip Sync | Wav2Lip 后期配音专用，只做对口型 |
| Seedance Prompting | 提示词生成，需要付费 FAL / HeyGen 网关，且和 muse-video 重叠 |

建议组合：**muse-video 做前期策划 + video-subtitle 做字幕**，先把这个链路跑通，再考虑别的。

## 别踩的坑

- **Muse4AI 是 Windows 桌面程序**，只能装在电脑上跑本地服务，手机装不了；且是非官方的，有封号风险。不要为它折腾手机。
- 不要指望任何一个 skill 直接出成片；目前这套的终点是策划案 + 字幕，成片环节在下游工具。
- 装新 skill 之前先读仓库：看 star 数、看有没有可疑的安装脚本。star 很少（<100）或来源不明的，先怀疑，别直接跑它的安装命令。
