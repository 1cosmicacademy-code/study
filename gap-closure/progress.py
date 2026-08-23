#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
progress.py — محرك المراقبة لمشروع إغلاق الفجوات (المصدر الوحيد: tasks.json).

الاستخدام:
  python gap-closure/progress.py                          # إعادة توليد اللوحة + ملخص stdout
  python gap-closure/progress.py --set p0-a-b1-kb-01 done # تحديث حالة مهمة (للمنسق فقط)
  python gap-closure/progress.py --run-verify             # تنفيذ verify_cmd لكل done → منح verified آلياً
  python gap-closure/progress.py --run-verify --wave P0-A # التحقق من موجة محددة فقط

قواعد الحالة:
  pending → in_progress → done → verified (آلياً فقط عبر verify_cmd بخروج 0)
  blocked (عائق مسجل في notes) | deferred (خارج النطاق — لا يدخل في النسب)
"""

import argparse
import json
import os
import shlex
import subprocess
import sys
from datetime import datetime

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TASKS_PATH = os.path.join(ROOT, "gap-closure", "tasks.json")
DASHBOARD_PATH = os.path.join(ROOT, "لوحة متابعة الإغلاق.md")

STATUS_ORDER = ["pending", "in_progress", "done", "verified", "blocked", "deferred"]
BAR_WIDTH = 24


def load():
    with open(TASKS_PATH, encoding="utf-8") as f:
        return json.load(f)


def save(data):
    data["meta"]["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(TASKS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def bar(pct, width=BAR_WIDTH):
    filled = round(width * pct / 100)
    return "█" * filled + "░" * (width - filled)


def run_verify(scope_wave=None, scope_id=None):
    """ينفّذ verify_cmd للمهام status==done ضمن النطاق، ويمنح verified على نجاح exit=0."""
    data = load()
    changed = failed = skipped = 0
    for t in data["tasks"]:
        if t["status"] == "deferred":
            continue
        if scope_id and t["id"] != scope_id:
            continue
        if scope_wave and t["wave"] != scope_wave:
            continue
        if t["status"] != "done":
            if scope_id:
                print(f"⚠️ {t['id']} ليست done (الحالة: {t['status']}) — تخطي")
                skipped += 1
            continue
        cmd = t.get("verify_cmd")
        if not cmd:
            print(f"⚠️ {t['id']} بلا verify_cmd — تخطي")
            skipped += 1
            continue
        # تفكيك آمن بدون shell — يمنع تفسير المحارف الخاصة كأوامر
        try:
            argv = shlex.split(cmd)
        except ValueError:
            print(f"⚠️ {t['id']} verify_cmd غير قابل للتفكيك — تخطي")
            skipped += 1
            continue
        r = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode == 0:
            t["status"] = "verified"
            t["verified_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            changed += 1
            print(f"✅ {t['id']} → verified")
        else:
            t["verify_failed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            note = (r.stdout or "") + (r.stderr or "")
            tail = "\n".join(note.strip().splitlines()[-5:])[:600]
            t["notes"] = f"[verify-fail {t['verify_failed_at']}] exit={r.returncode}\n{tail}"
            failed += 1
            print(f"❌ {t['id']} فشل التحقق (exit={r.returncode}) — بقيت done مع notes")
    save(data)
    print(f"\nالنتيجة: {changed} مُتحقق منها | {failed} فاشل | {skipped} متخطى")
    return 0 if failed == 0 else 2


def set_status(task_id, status, notes=None):
    data = load()
    for t in data["tasks"]:
        if t["id"] == task_id:
            if status not in STATUS_ORDER:
                print(f"حالة غير صالحة: {status} (المسموح: {', '.join(STATUS_ORDER)})")
                return 1
            t["status"] = status
            if notes:
                t["notes"] = notes
            save(data)
            print(f"{task_id} → {status}")
            return 0
    print(f"مهمة غير موجودة: {task_id}")
    return 1


def aggregate(tasks):
    total = [t for t in tasks if t["status"] != "deferred"]
    done = [t for t in total if t["status"] in ("done", "verified")]
    verified = [t for t in verified_only(total)]
    return {
        "total": len(total),
        "done": len(done),
        "verified": len(verified),
        "in_progress": len([t for t in total if t["status"] == "in_progress"]),
        "blocked": len([t for t in total if t["status"] == "blocked"]),
        "deferred": len([t for t in tasks if t["status"] == "deferred"]),
    }


def verified_only(tasks):
    return [t for t in tasks if t["status"] == "verified"]


def pct(part, whole):
    return round(100 * part / whole) if whole else 0


def render_dashboard(data):
    meta = data["meta"]
    tasks = data["tasks"]
    agg = aggregate(tasks)
    overall = pct(agg["done"], agg["total"])

    lines = []
    lines.append("# 📊 لوحة متابعة إغلاق الفجوات")
    lines.append("")
    lines.append(f"> **آخر تحديث:** {meta.get('last_updated', '—')} • "
                 f"**الفرع:** `{meta.get('branch', '—')}` • "
                 f"**المرجع:** تقرير الفجوة الشامل 2026-08-22")
    lines.append(f"> **المصدر:** `gap-closure/tasks.json` — يُحدَّث آلياً عبر `gap-closure/progress.py`")
    lines.append("")
    lines.append("## الإجمالي")
    lines.append("")
    lines.append(f"`{bar(overall)}` **{overall}%** "
                 f"({agg['done']}/{agg['total']} منجزة — منها {agg['verified']} مُتحقق منها آلياً)")
    lines.append("")
    if agg["in_progress"] or agg["blocked"]:
        extras = []
        if agg["in_progress"]:
            extras.append(f"🔄 {agg['in_progress']} قيد التنفيذ")
        if agg["blocked"]:
            extras.append(f"⛔ {agg['blocked']} معطلة")
        lines.append("**حالة حية:** " + " • ".join(extras))
        lines.append("")

    waves = {}
    for t in tasks:
        waves.setdefault(t["wave"], []).append(t)

    wave_desc = meta.get("waves", {})
    lines.append("## التقدم حسب الموجة")
    lines.append("")
    lines.append("| الموجة | العمل | المهام | قيد التنفيذ | منجزة | متحقق آلياً | التقدم |")
    lines.append("|--------|-------|--------|-------------|-------|-------------|--------|")
    for wname in sorted(waves):
        wt = waves[wname]
        a = aggregate(wt)
        w = pct(a["done"], a["total"])
        desc = wave_desc.get(wname, "")
        prog_col = f"🔄 {a['in_progress']}" if a["in_progress"] else "—"
        lines.append(f"| **{wname}** | {desc} | {a['total']} | {prog_col} | {a['done']} | {a['verified']} | "
                     f"`{bar(w, 14)}` {w}% |")
    lines.append("")

    agents = {}
    for t in tasks:
        if t["status"] == "deferred":
            continue
        agents.setdefault(t.get("owner_agent", "—"), []).append(t)
    lines.append("## التقدم حسب الوكيل المنفذ")
    lines.append("")
    lines.append("| الوكيل | مهام | منجزة | متحقق آلياً | % |")
    lines.append("|--------|------|-------|-------------|---|")
    for aname in sorted(agents):
        at = agents[aname]
        a = aggregate(at)
        lines.append(f"| {aname} | {a['total']} | {a['done']} | {a['verified']} | {pct(a['done'], a['total'])}% |")
    lines.append("")

    blocked = [t for t in tasks if t["status"] == "blocked"]
    if blocked:
        lines.append("## ⛔ مهام معطلة (تحتاج قراراً)")
        lines.append("")
        for t in blocked:
            note = (t.get("notes") or "").splitlines()[0] if t.get("notes") else ""
            lines.append(f"- **{t['id']}** ({t['wave']}): {note}")
        lines.append("")

    prog = [t for t in tasks if t["status"] == "in_progress"]
    if prog:
        lines.append("## 🔄 قيد التنفيذ الآن")
        lines.append("")
        for t in prog:
            lines.append(f"- **{t['id']}** ({t['wave']}) — {t.get('owner_agent', '—')}")
        lines.append("")

    deferred = [t for t in tasks if t["status"] == "deferred"]
    if deferred:
        lines.append("## 📋 بنود مؤجلة بقرار صريح (خارج النسب)")
        lines.append("")
        for t in deferred:
            lines.append(f"- **{t['id']}**: {(t.get('defect') or '')[:100]}")
        lines.append("")

    lines.append("---")
    lines.append("**دليل الحالات:** ⬜ pending ← 🔄 in_progress ← ✅ done ← 🔒 verified (آلياً فقط) • "
                 "⛔ blocked • 📋 deferred")
    lines.append("")
    lines.append("**أوامر المراقبة:**")
    lines.append("```bash")
    lines.append("python gap-closure/progress.py                    # تحديث اللوحة")
    lines.append('python gap-closure/progress.py --set <id> done    # تحديث حالة')
    lines.append("python gap-closure/progress.py --run-verify       # تحقق آلي من كل done")
    lines.append("python gap-closure/progress.py --run-verify --wave P0-A")
    lines.append("```")

    with open(DASHBOARD_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return agg, overall


def main():
    ap = argparse.ArgumentParser(description="لوحة مراقبة إغلاق الفجوات")
    ap.add_argument("--set", nargs=2, metavar=("ID", "STATUS"), help="تحديث حالة مهمة")
    ap.add_argument("--notes", default=None, help="ملاحظات مصاحبة لـ--set")
    ap.add_argument("--run-verify", action="store_true", help="تنفيذ verify_cmd للمهام done")
    ap.add_argument("--wave", default=None, help="حصر النطاق بموجة")
    ap.add_argument("--id", dest="scope_id", default=None, help="حصر النطاق بمهمة")
    args = ap.parse_args()

    if args.set:
        sys.exit(set_status(args.set[0], args.set[1], args.notes))
    if args.run_verify:
        rc = run_verify(args.wave, args.scope_id)
        data = load()
        agg, overall = render_dashboard(data)
        print(f"اللوحة: {overall}% ({agg['done']}/{agg['total']})")
        sys.exit(rc)

    data = load()
    agg, overall = render_dashboard(data)
    print(f"📊 الإجمالي: {overall}% ({agg['done']}/{agg['total']} منجزة، {agg['verified']} متحقق)")
    print(f"   اللوحة: {DASHBOARD_PATH}")


if __name__ == "__main__":
    main()
