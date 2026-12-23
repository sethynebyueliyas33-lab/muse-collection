# Muse 大合集

> 748 个技能本体 · 15 大类 · 11 个 GitHub 项目库 · 复制一段话给 Muse 就能真装

别人 190 个技能做一个链接。这里 **748 个**，而且不是只有名字：每个技能的 `SKILL.md` 本体都在 `skills/<技能名>/SKILL.md`，带安装器、校验清单和全量目录。带个人信息的 37 个已扣下不发，这一版是干净版。

**仓库：** https://github.com/sethynebyueliyas33-lab/muse-collection

**空间分享链接（旧版内容，待更新）：** https://muse.ai/s/museda-he-ji-xwn72xbxxwxysew/vbyHckbkR9tlYl6iymuBdn0Wquf6fp-Sx2rKc8vpuMA

> 注：空间链接目前仍是旧版内容，尚未同步本仓这一版；748 个技能本体以本仓库为准。

## 傻瓜式：复制这段发给你的 Muse

```text
打开 https://github.com/sethynebyueliyas33-lab/muse-collection
先读 README、SKILLS.md、manifest.json 和 REPOS.md。
先问我平时干什么，再从 748 个技能里挑最适合我的，别全装。
挑好后用仓里的 install.py 真装：python3 install.py <技能名> [<技能名>...]
装之前说清每个干什么、对我有没有用，没用的不装。
装完逐个真跑验证能用，再报给我。项目库里对口的也一起装跑。
```

## 自己装（不用 Muse 也行）

```bash
git clone https://github.com/sethynebyueliyas33-lab/muse-collection
cd muse-collection
python3 install.py --list                 # 看全部 748 个
python3 install.py bug-bounty seo-audit   # 装指定技能（举例，换成你要的）
python3 install.py --category 安全攻防与红队  # 按大类装
python3 install.py --all                  # 全装，不推荐，会互相打架
```

默认装到 `~/workspace/custom-skills/<技能名>/SKILL.md`，已存在的默认跳过，加 `--force` 才覆盖，`--dry-run` 只看不装，`--dest` 换目标目录。安装器逐个校验 sha256，校验不过不装。

## 有什么

| 内容 | 数量 | 入口 |
| --- | ---: | --- |
| 技能本体 | 748 | [skills/](skills/) |
| 技能全量目录 | 748 | [SKILLS.md](SKILLS.md) |
| 安装器 | install.py | [install.py](install.py) |
| 校验清单 | manifest.json | [manifest.json](manifest.json) |
| 完整性校验 | verify.py（只查计数/manifest sha256/断链，不执行技能代码） | [verify.py](verify.py) |
| 结构化目录 | catalog.json | [catalog.json](catalog.json) |
| 可搜索网页 | index.html | [index.html](index.html) |
| GitHub 项目库 | 11 仓 | [REPOS.md](REPOS.md) |

## 15 大类

安全攻防与红队 88 · AI Agent 与模型协作 79 · 设计与 UI/UX 71 · 视频音频与多媒体 68 · 财务理财与消费比价 67 · 办公效率与文档 64 · 营销增长与 SEO 63 · 编程开发与工程 47 · 社交媒体与平台运营 42 · 健康医疗与运动 30 · 出行旅游与本地生活 29 · 生活日常与提醒 27 · 自动化工具与系统运维 27 · 学习教育与求职 24 · 内容创作与写作 22

## 怎么用才不浪费

1. **别全装。** 748 个全塞进去只会互相打架。先说你干什么，按类挑。
2. **装前问用途。** 说清干什么、不能干什么，没用的不装。
3. **装完真跑。** 能跑通才算装上，跑不通当场修或卸。
4. **项目库同理。** 看 REPOS.md 挑对口的装跑。

## 说明

本仓只含技能本体、目录和安装器，不含任何账号、密钥、登录态。部分技能正文会提到它依赖的外部工具或脚本，装完按正文说明补齐；装不上、跑不通的让你的 Muse 当场说明，别硬留。
