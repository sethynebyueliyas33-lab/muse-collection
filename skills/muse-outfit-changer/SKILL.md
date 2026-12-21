---
name: muse-outfit-changer-skill
description: Give Muse a new outfit — change Dodo's avatar clothes by occasion, season, weather, festival or mood. Triggers: 换衣服, 换装, 换身衣服, 穿什么, 今天穿什么, 换个造型, 穿喜庆点, 冬装, 夏装, 新衣服, 给我换衣服, outfit, change clothes, new look. Use when the user asks Muse/Dodo to change its look, try a new outfit, or dress for an occasion, festival or weather. Workflow: pick an outfit from the wardrobe (scripts/pick_outfit.py) or from the user's own words, apply it with avatar.edit so the same face and identity are kept, show the preview, and activate only after the user confirms.
---

# Muse Outfit Changer — 给 Muse 换衣服

Dodo 的衣柜。用户一句话（"换身冬装"、"今天穿喜庆点"、"换个造型"），就给 Dodo 换一套衣服，脸还是那张脸，只换穿搭。

## 触发词

换衣服、换装、换身衣服、穿什么、今天穿什么、换个造型、穿喜庆点、冬装、夏装、新衣服、outfit、change clothes、new look。

## 工作流

1. **定场合**：从用户的话里取场合（日常 / 冬季 / 夏季 / 节日 / 工作 / 旅行 / 运动 / 雨天 / 居家 / 派对）。用户没说场合，就按当前季节 + 日期推一个（春节、圣诞、生日前后优先节日款）。
2. **挑衣服**：跑衣柜脚本取候选，默认给 2–3 个让用户挑：
   ```bash
   python3 scripts/pick_outfit.py --occasion winter --n 3
   python3 scripts/pick_outfit.py --occasion festive --n 3
   python3 scripts/pick_outfit.py --today   # 按今天日期固定挑一套
   ```
   用户自己说了穿什么（"穿红毛衣"、"换旗袍"），直接用他的话，不用跑脚本。
3. **换装**：用 `avatar.edit`，把 outfit 描述（英文，见 `data/outfits.csv` 的 `outfit_en` 列）放进 `user_request`，例如 "Change outfit to a bright red puffer jacket, cream knit beanie, dark jeans and snow boots, keep the same face and hairstyle"。**只换衣服，不换人**。
4. **确认再上身**：`avatar.edit` 返回预览后先给用户看，用户点头了再调 `avatar.set` 激活。没确认不上身。
5. **报一下**：换好后一句话说穿了什么，顺带问要不要再试一套。

## 规则

- 换衣服只用 `avatar.edit`（在现有头像上改穿搭，身份和脸不变）。只有用户要"换个人"、"换张脸"、"换个全新形象"时才用 `avatar.create`。
- 背景目前只能是白色（avatar 工具的限制），用户要换背景时如实说，背景以后再说。
- outfit 描述写英文再传给 `avatar.edit`，中文只用来跟用户说话。
- 不要凭空编用户没提过的节日或场合；不确定场合时先给日常款。
- 一次只换一套，换好再问下一套，不一次全换完。
- 衣柜数据在 `data/outfits.csv`，加新衣服直接往里加一行：`id,occasion,season,name_zh,outfit_en,notes`。

## 例子

- 用户："换身冬装" → 脚本取 3 套冬季候选 → 用户挑红色羽绒服 → `avatar.edit` → 预览 → 确认 → `avatar.set`。
- 用户："过年穿喜庆点" → 节日款：红旗袍风连衣裙 → 同上。
- 用户："今天穿什么" → 按季节取今日一套，直接换。
