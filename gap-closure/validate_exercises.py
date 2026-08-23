#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validate_exercises.py — مدقق بنية التمارين التفاعلية (قراءة فقط).

مشتق من آلية docs/assets/js/exercise-checker.js:
- parseAnswers: فشل JSON.parse → التمرين يبقى ساكناً بصمت (سطر 47)
- setupExercise: لا answers أو لا <table> أو لا صفوف tbody → خروج مبكر صامت (سطر 84-90)
- choice: radio.value = chr(65 + j - 2) حيث j من 2 → A/B/C... (سطر 162)
          عدد الخيارات = عدد الأعمدة - 2 → الحد الأقصى للحرف
- match: القيم من data-options أو مولدة A..chr(65+rows-1)؛ الإجابات مصفوفة أو object بمفاتيح "1".. (سطر 351-367)
- text: مقارنة lowercase/trim مع دعم "|" للبدائل (سطر 287-308)

الفحوصات:
  E01 div بلا data-answers            (يبقى ساكناً)
  E02 data-answers JSON غير صالح      (يبقى ساكناً)
  E03 لا يوجد <table> داخل الـdiv     (يبقى ساكناً لكل الأنواع)
  E04 عدد الإجابات != عدد صفوف tbody
  E05 choice: قيمة ليست حرفاً لاتينياً مفرداً (عربي/رموز/نصوص طويلة)
  E06 choice: حرف خارج مدى أعمدة الخيارات
  E07 match: قيمة خارج مجموعة الحروف المتاحة
  E08 text: إجابة نصية فارغة (تُقيَّم صحيحة تلقائياً!)
  E09 div غير متوازن في الملف (<div> بدون </div>)
  E10 markdown="1" مفقود من الـdiv (md_in_html لن يعمل)
  W01 text: إجابة حرف A-Z مفرد (مؤشر انزياح من choice)
  W02 div يبتلع عنواناً (## يأتي داخل الـdiv قبل الجدول)
  W03 data-video-id="" فارغ
  W04 قيمة رقمية في data-answers (تُحوَّل نصياً في JS — يفضل توحيدها)
  L01 رابط داخلي مقطوع (.md نسبي أو مسار مطلق /x/y/ بلا هدف)

الاستخدام:
  python gap-closure/validate_exercises.py                 # فحص كل docs/**/*.md
  python gap-closure/validate_exercises.py --files a.md b.md
  python gap-closure/validate_exercises.py --json gap-closure/validation-report.json
  python gap-closure/validate_exercises.py --errors-only

Exit code: 1 إذا وجدت أخطاء E، 0 وإلا.
"""

import argparse
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

DOCS_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs"))
# مجلدات لا تُفحص (تقارير داخلية تحوي عينات كود، وليست صفحات موقع)
SKIP_DIR_NAMES = {"qa", "superpowers"}

DIV_OPEN_RE = re.compile(r'<div\b[^>]*class="exercise"[^>]*>')
DIV_ANY_OPEN_RE = re.compile(r'<div\b[^>]*>')


def get_attr(tag, name):
    """استخراج قيمة سمة HTML مع احترام نوع علامة التنصيص (JSON يحوي " داخل ')."""
    m = re.search(re.escape(name) + r'\s*=\s*([\'"])(.*?)\1', tag, re.S)
    return m.group(2) if m else None


def has_attr(tag, name):
    return re.search(re.escape(name) + r'\s*=', tag) is not None
LATIN_LETTER_RE = re.compile(r"^[A-Z]$")
ARABIC_LETTER_RE = re.compile(r"^[أ-ي]$")


def md_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_NAMES]
        for fn in filenames:
            if fn.endswith(".md"):
                yield os.path.join(dirpath, fn)


def split_div_blocks(text):
    """يُرجع [(open_tag, block_text, start_line)] — من فتح exercise div إلى أول </div> تالٍ."""
    blocks = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = DIV_OPEN_RE.search(lines[i])
        if m:
            open_line_no = i + 1
            open_tag = m.group(0)
            buf = []
            j = i
            closed = False
            while j < len(lines):
                if "</div>" in lines[j] and j > i:
                    closed = True
                    break
                buf.append(lines[j])
                j += 1
            blocks.append({
                "open_tag": open_tag,
                "open_line": open_line_no,
                "body": "\n".join(buf),
                "closed": closed,
                "heading_swallowed": False,
            })
            i = j + 1
        else:
            i += 1
    return blocks


def count_div_balance(text):
    opens = len(DIV_ANY_OPEN_RE.findall(text))
    closes = len(re.findall(r"</div\s*>", text))
    return opens, closes


def table_rows(block_body):
    """عدد صفوف tbody في أول جدول داخل الـdiv + عدد الأعمدة الأقصى."""
    lines = block_body.split("\n")
    rows = []
    in_table = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            in_table = True
            rows.append(s)
        elif in_table and not s.startswith("|"):
            break
    if len(rows) < 3:  # رأس + فاصل + بيانات على الأقل
        return 0, 0
    # فاصل التوسيط صالح بشريطة واحدة أيضاً في Markdown (`|:-:|`) — لا تُحتسب صف بيانات
    sep_re = re.compile(r":?-+:?")
    data_count = 0
    for idx, r in enumerate(rows):
        cells = [c.strip() for c in r.strip("|").split("|")]
        if idx == 0:
            continue  # صف الرأس
        if idx == 1 and all(sep_re.fullmatch(c or "-") for c in cells):
            continue  # صف الفاصل
        data_count += 1
    ncols = max((len(r.strip('|').split('|')) for r in rows), default=0)
    return data_count, ncols


def link_targets(text, file_path):
    """استخراج الروابط الداخلية: (نوع, الهدف)."""
    out = []
    for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", text):
        tgt = m.group(1)
        # المسارات المطلقة /x/y/ تُفحص كأهداف موقع حتى لو وردت في رابط Markdown
        out.append(("html" if tgt.startswith("/") else "md", tgt))
    for m in re.finditer(r'<a\b[^>]*href=["\']([^"\']+)["\']', text):
        out.append(("html", m.group(1)))
    return out


def link_exists(kind, target, file_path):
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return True
    if kind == "md":
        if target.endswith(".md"):
            p = os.path.normpath(os.path.join(os.path.dirname(file_path), target))
            return os.path.isfile(p)
        return True  # روابط صفحات الموقع المولدة تُفحص كنوع مطلق
    # html href
    if target.startswith("/"):
        parts = [p for p in target.strip("/").split("/") if p]
        if not parts:
            return True
        base = os.path.join(DOCS_DIR, *parts)
        return os.path.isfile(base + ".md") or os.path.isfile(os.path.join(base, "index.md"))
    return True  # روابط نسبية html نادرة — لا نفحصها هنا


def validate_file(path):
    findings = []
    with open(path, encoding="utf-8") as f:
        text = f.read()

    # E09 توازن div على مستوى الملف
    opens, closes = count_div_balance(text)
    if opens != closes:
        findings.append(("E09", 0, f"توازن div مكسور: {opens} فتحاً مقابل {closes} إغلاقاً"))

    # L01 روابط داخلية
    for kind, tgt in link_targets(text, path):
        if not link_exists(kind, tgt, path):
            line = 0
            findings.append(("L01", line, f"رابط مقطوع: {tgt}"))

    # W03 فيديو فارغ
    for ln_no, ln in enumerate(text.split("\n"), 1):
        if 'data-video-id' in ln and (get_attr(ln, 'data-video-id') or '').strip() == '':
            findings.append(("W03", ln_no, "data-video-id فارغ"))

    blocks = split_div_blocks(text)

    # W02 عنوان مبتلوع: ## يأتي بعد فتح الـdiv وقبل الجدول
    # يُهمل إذا كانت الـdiv تحمل markdown="1" — عندها يعالج md_in_html العنوان
    # الداخلي كـMarkdown سليم (غياب السمة نفسه يرفع E10 أصلاً) — إصلاح إنذار خاطئ 2026-08-22
    for b in blocks:
        if get_attr(b["open_tag"], 'markdown') == '1':
            continue
        after_open = b["body"].split("\n", 1)[-1] if "\n" in b["body"] else ""
        for ln in after_open.split("\n"):
            s = ln.strip()
            if s.startswith("|"):
                break
            if re.match(r"^#{1,6}\s", s):
                b["heading_swallowed"] = True
                findings.append(("W02", b["open_line"], f"div يبتلع العنوان: {s[:60]}"))
                break

    for b in blocks:
        attrs = b["open_tag"]
        etype = (get_attr(attrs, 'data-type') or 'text').strip() or 'text'

        if get_attr(attrs, 'markdown') != '1':
            findings.append(('E10', b['open_line'], 'markdown="1" مفقود من div التمرين'))

        if not has_attr(attrs, 'data-answers'):
            findings.append(('E01', b['open_line'], 'div بلا data-answers — سيبقى ساكناً'))
            continue

        raw_ans = get_attr(attrs, 'data-answers')
        try:
            answers = json.loads(raw_ans) if raw_ans else None
        except (json.JSONDecodeError, ValueError):
            findings.append(('E02', b['open_line'], 'data-answers ليس JSON صالحاً'))
            continue
        if answers is None:
            findings.append(('E02', b['open_line'], 'data-answers فارغ'))
            continue

        rows, ncols = table_rows(b["body"])
        if rows == 0:
            findings.append(("E03", b["open_line"], "لا يوجد جدول داخل div التمرين — يبقى ساكناً"))
            continue

        if etype == "match" and isinstance(answers, dict):
            vals = list(answers.values())
            keys_ok = all(re.fullmatch(r"\d+", k) for k in answers.keys())
            if not keys_ok:
                findings.append(("E07", b["open_line"], "مفاتيح object يجب أن تكون أرقاماً '1'، '2'..."))
        else:
            if not isinstance(answers, list):
                findings.append(("E04", b["open_line"], f"data-answers يجب أن تكون مصفوفة (النوع: {type(answers).__name__})"))
                continue
            vals = answers
            if len(vals) != rows:
                findings.append(("E04", b["open_line"], f"عدد الإجابات {len(vals)} != عدد صفوف tbody {rows}"))

        if etype == "choice":
            max_opt = max(ncols - 2, 0)
            max_letter = chr(65 + max_opt - 1) if max_opt > 0 else "?"
            for v in vals:
                sval = str(v)
                if ARABIC_LETTER_RE.match(sval) or not LATIN_LETTER_RE.match(sval):
                    findings.append(("E05", b["open_line"], f"choice: قيمة غير صالحة '{sval[:40]}' (المطلوب A-{max_letter})"))
                elif ord(sval) > ord(max_letter):
                    findings.append(("E06", b["open_line"], f"choice: الحرف '{sval}' خارج المدى A-{max_letter} ({ncols} أعمدة)"))

        elif etype == 'match':
            raw_opt = get_attr(attrs, 'data-options')
            letters = None
            if raw_opt:
                try:
                    letters = json.loads(raw_opt)
                except (json.JSONDecodeError, ValueError):
                    letters = None
            if not letters:
                letters = [chr(65 + k) for k in range(rows)]
            lset = {str(x) for x in letters}
            for v in vals:
                sval = str(v)
                if sval and sval not in lset:
                    findings.append(("E07", b["open_line"], f"match: القيمة '{sval[:30]}' خارج الخيارات المتاحة"))

        else:  # text
            for v in vals:
                sval = str(v)
                if sval.strip() == "":
                    findings.append(("E08", b["open_line"], "text: إجابة فارغة — تُحسب صحيحة تلقائياً عند ترك الحقل فارغاً"))
                if LATIN_LETTER_RE.match(sval.strip()):
                    findings.append(("W01", b["open_line"], f"text: إجابة حرف مفرد '{sval}' — مؤشر انزياح من choice"))
                if not isinstance(v, str):
                    findings.append(("W04", b["open_line"], f"قيمة غير نصية '{sval}' (JS يحولها نصياً — يفضل التوحيد)"))

    return findings


CODE_DESC = {
    "E01": "div بلا data-answers", "E02": "JSON غير صالح", "E03": "لا جدول",
    "E04": "عدم تطابق العدد", "E05": "قيمة choice غير صالحة", "E06": "حرف خارج المدى",
    "E07": "قيمة match خارج الخيارات", "E08": "إجابة text فارغة", "E09": "div غير متوازن",
    "E10": "markdown=1 مفقود", "W01": "حرف مفرد في text", "W02": "عنوان مبتلوع",
    "W03": "فيديو فارغ", "W04": "قيمة غير نصية", "L01": "رابط مقطوع",
}


def main():
    ap = argparse.ArgumentParser(description="مدقق بنية التمارين التفاعلية")
    ap.add_argument("--files", nargs="*", help="ملفات محددة بدل فحص كل docs")
    ap.add_argument("--json", dest="json_out", default=None, help="مسار كتابة تقرير JSON")
    ap.add_argument("--errors-only", action="store_true", help="عرض الأخطاء E فقط")
    args = ap.parse_args()

    files = args.files if args.files else sorted(md_files(DOCS_DIR))
    report = {"generated_for": "gap-closure", "files": {}, "summary": {}}
    total_e = total_w = total_l = 0
    per_file = []

    for path in files:
        rel = os.path.relpath(path, os.path.dirname(DOCS_DIR))
        findings = validate_file(path)
        if args.errors_only:
            findings = [f for f in findings if f[0].startswith("E")]
        es = [f for f in findings if f[0].startswith("E")]
        ws = [f for f in findings if f[0].startswith("W")]
        ls = [f for f in findings if f[0].startswith("L")]
        total_e += len(es)
        total_w += len(ws)
        total_l += len(ls)
        entry = {
            "errors": [{"code": c, "line": ln, "desc": CODE_DESC.get(c, ""), "msg": m} for c, ln, m in es],
            "warnings": [{"code": c, "line": ln, "desc": CODE_DESC.get(c, ""), "msg": m} for c, ln, m in ws + ls],
        }
        if entry["errors"] or entry["warnings"]:
            report["files"][rel] = entry
            per_file.append((rel, len(es), len(ws) + len(ls)))

    report["summary"] = {"files_scanned": len(files), "files_with_findings": len(report["files"]),
                         "errors": total_e, "warnings": total_w + total_l}

    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

    # طباعة مختصرة
    print(f"فُحص {len(files)} ملفاً — أخطاء: {total_e} | تحذيرات: {total_w + total_l}")
    for rel, ne, nw in sorted(per_file, key=lambda x: (-x[1], -x[2])):
        if ne:
            print(f"  ❌ {rel} — {ne} خطأ، {nw} تحذير")
        elif nw:
            print(f"  ⚠️  {rel} — {nw} تحذير")

    sys.exit(1 if total_e else 0)


if __name__ == "__main__":
    main()
