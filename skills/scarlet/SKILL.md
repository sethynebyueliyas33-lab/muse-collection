---
name: scarlet
description: Scarlet AI video-editing workflow guides — 29 Markdown editing skills (dialogue pass, captions, B-roll, color, multi-cam, shorts, podcast, vlog, and more) shipped with the open-source Scarlet editor. Use when the user asks to edit a video, tighten dialogue, clean audio, add captions, cut a short, or run any Scarlet `/` editing workflow.
---

# Scarlet

Scarlet is the open-source AI video editor (MIT, Forward Future): AI agents edit the cut list, the app renders only the seconds that changed, the editor makes the creative calls. The desktop app itself is a Tauri GUI for macOS / Windows / Ubuntu and is **not** installed here — what this skill installs is Scarlet's shipped **editing-skills library**, 29 Markdown workflow guides that work standalone: any agent or editor can follow them to cut, review, and finish a video.

- Source: https://github.com/Forward-Future/scarlet
- Installed from commit `971c8a1` (2026-12-07), package version 0.1.4, MIT license.
- Library files live in `skills/` in this folder, verbatim from the repo (`skills/README.md` is the upstream index, `skills/retired.json` lists retired skill names).
- The guides name Scarlet tools (e.g. `timeline_propose`, `timeline_join_audit`, `lip_sync`) that only exist inside the Scarlet app. Outside Scarlet, follow the editorial judgment in the guide and do the equivalent with whatever editor/tool is at hand; do not claim a Scarlet tool ran when it did not.

## How to use

1. Pick the guide that matches the job from the list below and read `skills/<name>/SKILL.md` in full before cutting.
2. End-to-end workflows chain smaller guides: a guide may call another by its `/command` (e.g. `/dialogue-pass`) — read the called guide first, in the order called; the calling skill wins where they differ.
3. `matt-talking-head` is an example end-to-end workflow (installed switched off upstream) showing how to chain guides into a personal editing style — read or copy it, don't run it as-is.
4. Every guide states what it will and will not do (e.g. dialogue-pass uses straight cuts only; smoothing, mixing, color, framing, cutaways, music, captions each need an explicit request). Respect those boundaries; don't silently expand scope.
5. Judgment calls the guide flags for review (retakes vs. emphasis, a rephrase you can't tell from a stumble, a missing piece the editor must supply) go to the user — don't cut them unilaterally.

## End-to-end workflows

| Skill | File | What it does |
| --- | --- | --- |
| `/talking-head` | `skills/talking-head/SKILL.md` | Solo camera-to-viewer video: tight dialogue cuts, clean balanced voice, punch-ins, framed screen demos, B-roll and motion graphics, cohesive color. |
| `/podcast` | `skills/podcast/SKILL.md` | Podcast / interview: sync cameras and mics, conversational pacing, balance every speaker, J/L angle switches, speaker lower thirds, matched camera color. |
| `/tutorial` | `skills/tutorial/SKILL.md` | Screen-recording tutorial / coding walkthrough: clean narration, steps land, speed through waits, frame active panes and code, step callouts. |
| `/product-demo` | `skills/product-demo/SKILL.md` | Product demo / launch: benefit-first pacing, hero UI framing, beat-aligned music and reveals, feature callouts, clean end card. |
| `/vlog` | `skills/vlog/SKILL.md` | Vlog / travel / lifestyle: keep personality, weave A-roll with B-roll and natural sound via J/L cuts, balance audio with music, match color across locations. |
| `/video-essay` | `skills/video-essay/SKILL.md` | Documentary / video essay: deliberate pacing, narration and interviews over score, J/L cuts, archival B-roll, highlighted evidence, chapter cards, cohesive color. |
| `/short` | `skills/short/SKILL.md` | Vertical Reel / TikTok / Short, from raw footage or pulled from a long video: immediate hook, tight high-energy cuts, dynamic vertical layouts, movement, B-roll, punchy sound, safe-zone captions. |
| `/highlight-reel` | `skills/highlight-reel/SKILL.md` | Music-driven event recap / montage: map the track's beats and energy arc, peak shots and optional soundbites, cut on the beat, match color, clean titles. |
| `/commentary` | `skills/commentary/SKILL.md` | Reaction / clip commentary: trim dead watching time, keep real reactions, balance creator mic and watched clip audio, picture-in-picture and full-screen breaks, punch-ins. |
| `/matt-talking-head` | `skills/matt-talking-head/SKILL.md` | Example end-to-end talking-head workflow chaining the guides above (dialogue pass, sponsor segue, audio cleanup/leveling, screen framing, B-roll, source lookup, motion graphics, split edits, punch-ins, transitions, color match). |

## Story & pacing

| Skill | File | What it does |
| --- | --- | --- |
| `/dialogue-pass` | `skills/dialogue-pass/SKILL.md` | First cut: remove false starts, repeated takes, fillers, dead air; preserve meaning and pace. Also runs `/tighten-pauses-here` on a selected passage. |
| `/fit-length` | `skills/fit-length/SKILL.md` | Trim to a target runtime, cutting the least essential passages first. |
| `/hook` | `skills/hook/SKILL.md` | Suggest the strongest later moment as a cold open. |
| `/sponsor-segue` | `skills/sponsor-segue/SKILL.md` | Find a sponsor segue recorded out of order and move it to the most organic spot in the first half. |
| `/clips` | `skills/clips/SKILL.md` | Find the most clippable 15–90s moments in a finished video, each as its own mix with burned-in captions; main edit untouched. |
| `/multi-cam` | `skills/multi-cam/SKILL.md` | Sync multiple cameras and mics, match speakers to angles, switch shots naturally. |
| `/split-edits` | `skills/split-edits/SKILL.md` | J and L cuts: next voice leads into its shot, or a line carries over the listener. |
| `/speed-through-waits` | `skills/speed-through-waits/SKILL.md` | Speed through installs, builds, loading screens; tracks stay synced, speech at normal speed. |

## Sound

| Skill | File | What it does |
| --- | --- | --- |
| `/clean-up-audio` | `skills/clean-up-audio/SKILL.md` | Remove hiss, hum, fan noise, rumble, room echo; keep voices natural. |
| `/even-levels` | `skills/even-levels/SKILL.md` | Keep every voice at a steady level; hit the platform's loudness target. |
| `/music-under-speech` | `skills/music-under-speech/SKILL.md` | Dip music under every word, swell it back in pauses and gaps. |

## Picture, captions & graphics

| Skill | File | What it does |
| --- | --- | --- |
| `/frame-screen` | `skills/frame-screen/SKILL.md` | Zoom screen recordings onto the active window or text being read. |
| `/punch-in` | `skills/punch-in/SKILL.md` | Cut wide ↔ tight framing on jump cuts and key lines, face placed from local face tracking. |
| `/add-captions` | `skills/add-captions/SKILL.md` | Clean readable captions timed to retained speech, in the active style. |
| `/motion-graphics` | `skills/motion-graphics/SKILL.md` | Full-screen explainers, split-screen graphics, floating props, lower thirds, callouts from HTML/CSS/JS. |
| `/b-roll` | `skills/b-roll/SKILL.md` | Plan B-roll and graphic beats as to-dos first, then build visuals from real footage, pages, screenshots, clean graphics. |
| `/find-sources` | `skills/find-sources/SKILL.md` | Opt-in pass: place the actual posts, tweets, articles, papers or charts behind claims the speaker cites; supplied links first, live-web lookup only for unlinked attributed claims, flag web-found sources for review. |
| `/color-match` | `skills/color-match/SKILL.md` | Even out exposure, white balance, contrast across cameras, or apply the style's color look. |
| `/transitions` | `skills/transitions/SKILL.md` | Dissolve, dip, push only where time, place, or chapter changes, one consistent style. |

## If the user wants the Scarlet app itself

Point them at the releases page (https://github.com/Forward-Future/scarlet/releases/latest) for macOS / Windows / Ubuntu installers, or the repo README's "Run from source" section (Node.js 22/24, pnpm 12.16.1, Rust, Tauri prerequisites). The app signs in with the user's own Claude Code, Codex, or Gemini plan, or local/hosted models via Ollama / LM Studio / OpenRouter / an Anthropic-compatible endpoint — never ask for, store, or paste their credentials here; that sign-in happens inside their own Scarlet app.
