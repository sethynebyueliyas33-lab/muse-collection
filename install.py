#!/usr/bin/env python3
"""Muse 大合集安装器：把 skills/<name>/SKILL.md 真装进技能库。

用法:
  python3 install.py --list
  python3 install.py <技能名> [<技能名>...]
  python3 install.py --category 安全攻防与红队
  python3 install.py --all            # 不推荐全装
  python3 install.py <技能名> --dest ~/workspace/custom-skills --force --dry-run
默认 dest: ~/workspace/custom-skills；已存在默认跳过，--force 才覆盖。
"""
import argparse, hashlib, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    ap = argparse.ArgumentParser(description="Muse 大合集 748 技能安装器")
    ap.add_argument("names", nargs="*", help="技能名，可多个")
    ap.add_argument("--list", action="store_true", help="列全部 748 个")
    ap.add_argument("--category", help="按大类装，如 安全攻防与红队")
    ap.add_argument("--all", action="store_true", help="全装 748（不推荐）")
    ap.add_argument("--dest", default=str(Path.home() / "workspace/custom-skills"))
    ap.add_argument("--force", action="store_true", help="覆盖已存在的")
    ap.add_argument("--dry-run", action="store_true", help="只看不装")
    a = ap.parse_args()
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    skills = manifest["skills"]
    if a.list:
        for s in skills:
            print(f"{s['name']}\t{s['category']}\t{s['title']}")
        print(f"共 {len(skills)} 个")
        return 0
    if a.all:
        picked = skills
    elif a.category:
        picked = [s for s in skills if s["category"] == a.category]
        if not picked:
            print("没有这个大类。现有：" + "、".join(manifest["categories"]), file=sys.stderr)
            return 2
    elif a.names:
        by = {s["name"]: s for s in skills}
        missing = [n for n in a.names if n not in by]
        if missing:
            print("不在合集里：" + ", ".join(missing), file=sys.stderr)
            return 2
        picked = [by[n] for n in a.names]
    else:
        ap.print_help()
        return 2
    dest = Path(a.dest).expanduser()
    installed = skipped = 0
    for s in picked:
        src = ROOT / s["path"]
        data = src.read_bytes()
        if hashlib.sha256(data).hexdigest() != s["sha256"]:
            print(f"校验失败，跳过 {s['name']}", file=sys.stderr)
            continue
        target = dest / s["name"] / "SKILL.md"
        if target.exists() and not a.force:
            skipped += 1
            print(f"跳过（已存在）{s['name']}")
            continue
        if a.dry_run:
            print(f"将装 {s['name']} -> {target}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)
            assert hashlib.sha256(target.read_bytes()).hexdigest() == s["sha256"]
            print(f"装好 {s['name']} -> {target}")
        installed += 1
    print(f"完成：装 {installed}，跳过 {skipped}，目标 {dest}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
