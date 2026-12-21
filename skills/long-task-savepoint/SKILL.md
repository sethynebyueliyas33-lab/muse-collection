# long-task-savepoint

长任务断点续跑：agent-savepoint（mia03ther/agent-savepoint v0.1.0，MIT，纯标准库零依赖）
装在 `~/workspace/tools/agent-savepoint/`，二进制 `~/.local/bin/savepoint`（已验证 0.1.0）。
本环境没有 Claude Code / Codex CLI，原项目的 Stop hook 和 resume --launch 用不上；
用下面的 Muse 版流程代替。

## 为什么 Agent 长任务会突然罢工（从他全部聊天记录里查到的）

按出现频率排：

1. **运行环境被替换**：VM 替换清空 /etc、/usr 全局安装、杀掉所有后台进程、清空 /tmp。
   wx-bot 因此掉过 21 次以上、DSH web 掉过 7 次，都是同一死法。只存在进程内存
   和 /tmp 里的进度必丢。对策：状态只放 `~/workspace`（持久化），长任务拆批、
   每批落盘 + 快照。
2. **子代理被中断（SIGTERM）**：Notion 注释 worker 曾在 done 189/644 时被 SIGTERM
   停下，不是脚本自己退出。无存档就得重头来。对策：每批结束快照一次。
3. **系统级审批检查拦住**：安装/复制/运行步骤触发执行风险检查会停住
   （Liquid Glass UI、MiniCPM-OCR 各被拦两次）。对策：一句话上报、等他点头，
   不硬顶、不换路子绕过。
4. **X 限流 226/403**：自动回复一天内三次 226。停、冷却、不硬顶。
5. **交互式命令在无终端时挂起**：`zk init` 默认向导会卡住等输入。对策：
   自动化一律加 `--no-input` 或等效非交互 flag。
6. **本地代理进程死了**：local_proxy.py 停了导致 Playwright 报
   ERR_PROXY_CONNECTION_FAILED。对策：长任务跑前先探活代理/服务。

## 协议（长任务、批量任务一律走这个）

- 任务目录放在 `~/workspace` 下（持久化），改文件的任务先 `git init`
  （savepoint 靠 `git status` 记碰过的文件；干净树快照记不到文件）。
- 开工先记一个存档：`savepoint snapshot --goal "..." --plan "1. ... 2. ..." --decisions "..." --open "..."`
  写进 `<任务目录>/.savepoint/<时间戳>/HANDOFF.md + handoff.json`。
- 每批结束（或每轮结束）再记一次：`savepoint snapshot --auto`
  （复用上一个存档的目标/计划/决定，只刷新文件列表）。
- 后台长命令用 wrapper 跑，失败也存档、退出码原样返回：
  `hooks/muse-auto-savepoint.sh <任务目录> [--goal ... --plan ...] -- <命令...>`
  wrapper 在 `~/workspace/tools/agent-savepoint/hooks/muse-auto-savepoint.sh`。
- 中断后续跑：先 `savepoint verify` 核对存档和真实文件
  （OK / CHANGED / MISSING / UNMENTIONED，退出码 0 全对、1 有过期），
  再读最新 `.savepoint/*/HANDOFF.md`，从计划断点继续，**绝不从头重做**。
  存档太大了先 `savepoint compress --budget 2000`（纯抽取、不调 LLM，
  会报告砍了什么和保真度）。
- `savepoint resume --into claude --no-launch` 只写 `.savepoint/resume-prompt.md`
  （开头即 "Do not restart from scratch"）；本机没有 claude/codex CLI，
  真拉起那步验不了，别假装验过。

## 命令速查

```bash
SP=~/.local/bin/savepoint
$SP snapshot --goal "..." --plan "1. ... 2. ..."   # 开工
$SP snapshot --auto                                 # 每批结束
$SP verify                                           # 续跑前核对
$SP compress --budget 2000                           # 存档太大时压
$SP resume --into claude --no-launch                # 生成续跑提示词
```
