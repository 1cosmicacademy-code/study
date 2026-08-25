#!/usr/bin/env python3
"""
verify-nav.py — حارس اتساق الموقع (يعمل محلياً وفي CI قبل البناء)

الفحوصات:
  1) صلاحية YAML لملف mkdocs.yml
  2) كل مسار في nav: يشير لملف موجود فعلاً (بمقارنة حالة الأحرف حرفياً)
  3) ثنائية اللغة: كل صفحة .md لها توأم .en.md (بنية i18n suffix)
  4) الأيتام: كل .md في مجلدات المحتوى مسجَّل في nav (وكل .en.md له أصل)
  5) روابط بنك الأسئلة: كل lessonLink/grammarLink/exerciseLink في
     question-bank.js وكل رابط توصية في level-test.js يشير لهدف
     موجود بنسختيه .md و.en.md

الخروج: رمز 0 عند النجاح، 1 عند وجود أي ERROR (يوقف النشر في CI).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CONFIG = ROOT / "mkdocs.yml"

# مجلدات المحتوى التي يجب أن يكون كل .md فيها مسجلاً في nav
# (assets/ ثابتة ولا تُفحص — internal/ انتقلت خارج docs/)
CONTENT_DIRS = [
    "a1", "a2", "b1",
    "grammatik", "phonetik",
    "plan", "references", "einstufungstest",
]

JS_FILES = [
    DOCS / "assets" / "js" / "question-bank.js",
    DOCS / "assets" / "js" / "level-test.js",
]

errors: list[str] = []
warnings: list[str] = []


def load_config() -> dict:
    """قراءة mkdocs.yml بأمان. نستبدل !!python/name: قبل التحليل لأن
    yaml.safe_load يرفض وسوم PyYAML الخاصة المستخدمة في markdown_extensions."""
    try:
        import yaml
    except ImportError:
        sys.stderr.write("ERROR: pyyaml غير مثبت — شغّل: pip install pyyaml\n")
        sys.exit(2)

    raw = CONFIG.read_text(encoding="utf-8").replace("!!python/name:", "pyname:")
    return yaml.safe_load(raw)


def collect_nav_paths(nav, out: set, seen_titles: dict) -> None:
    """استخراج كل المسارات (قيم نصية) من بنية nav المتداخلة."""
    if isinstance(nav, str):
        out.add(nav.replace("\\", "/"))
    elif isinstance(nav, list):
        for item in nav:
            collect_nav_paths(item, out, seen_titles)
    elif isinstance(nav, dict):
        for _title, value in nav.items():
            collect_nav_paths(value, out, seen_titles)


def exact_case_exists(path: Path) -> bool:
    """فحص الوجود بحساسية حالة الأحرف (Windows غير حسّاس لكن git حسّاس!)."""
    if not path.exists():
        return False
    try:
        siblings = {p.name for p in path.parent.iterdir()}
    except OSError:
        return True
    return path.name in siblings


def check_nav_files(nav_paths: set) -> None:
    missing = sorted(p for p in nav_paths if not exact_case_exists(DOCS / p))
    if missing:
        for p in missing:
            errors.append(f"[nav→files] مسار nav غير موجود: {p}")

    # ثنائية اللغة: كل صفحة أساس (.md) تحتاج توأماً إنجليزياً (.en.md)
    no_twin = sorted(
        p for p in nav_paths
        if p.endswith(".md") and not p.endswith(".en.md")
        and not exact_case_exists(DOCS / (p[:-3] + ".en.md"))
    )
    if no_twin:
        for p in no_twin:
            errors.append(f"[bilingual] لا يوجد توأم إنجليزي لـ: {p} (المطلوب: {p[:-3]}.en.md)")


def find_orphans(nav_paths: set) -> None:
    """كل .md في مجلدات المحتوى يجب أن يكون في nav، وكل .en.md له أصل عربي."""
    nav_set = nav_paths
    for d in CONTENT_DIRS:
        base = DOCS / d
        if not base.is_dir():
            errors.append(f"[structure] مجلد المحتوى مفقود: docs/{d}/")
            continue
        for f in sorted(base.rglob("*.md")):
            rel = f.relative_to(DOCS).as_posix()
            if rel.endswith(".en.md"):
                arabic = rel[:-6] + ".md"
                if not exact_case_exists(DOCS / arabic):
                    errors.append(f"[orphan-en] نسخة إنجليزية بلا أصل عربي: {rel}")
            elif rel not in nav_set:
                errors.append(f"[orphan] صفحة غير مسجلة في nav: {rel}")


def check_question_bank_links() -> None:
    """كل رابط درس/قاعدة/تمارين في JS يشير لملف .md و.en.md موجودَين.

    الروابط بصيغة '../<section>/<slug>/' نسبية من صفحات einstufungstest؛
    نبسّطها بمسح بادئات ../ ثم نمثلها إلى docs/<section>/<slug>.md
    (use_directory_urls يحول lektion-01.md إلى /lektion-01/).
    """
    link_re = re.compile(
        r"(?:lessonLink|grammarLink|exerciseLink)\s*:\s*['\"]([^'\"]+)['\"]"
        r"|href=[\"']((?:\.\./)+[^\"']+)[\"']"
    )
    targets: set[str] = set()
    sources_checked = 0

    for js in JS_FILES:
        if not js.exists():
            errors.append(f"[js] ملف بنك الأسئلة مفقود: {js.relative_to(ROOT)}")
            continue
        sources_checked += 1
        text = js.read_text(encoding="utf-8")
        for m in link_re.finditer(text):
            raw = m.group(1) or m.group(2)
            norm = raw.replace("\\", "/")
            while norm.startswith("../"):
                norm = norm[3:]
            norm = norm.rstrip("/")
            if not norm:
                continue
            if norm.endswith("/index"):
                norm = norm[: -len("/index")]
            targets.add(norm)

    broken = []
    for t in sorted(targets):
        ar = DOCS / f"{t}.md"
        en = DOCS / f"{t}.en.md"
        if not exact_case_exists(ar):
            broken.append(f"{t}  (مفقود: {t}.md)")
        elif not exact_case_exists(en):
            broken.append(f"{t}  (مفقود: {t}.en.md)")
    if broken:
        for b in broken:
            errors.append(f"[question-bank] رابط اختبار المستوى يشير لهدف غير موجود: {b}")

    print(f"  روابط بنك الأسئلة: {len(targets)} هدفاً مميزاً من {sources_checked} ملف JS")


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

    print("=" * 62)
    print("verify-nav.py — فحص اتساق mkdocs.yml والروابط")
    print("=" * 62)

    cfg = load_config()
    print("[1/5] YAML syntax ......................... OK")

    nav = cfg.get("nav")
    if not nav:
        errors.append("mkdocs.yml: لا يوجد مفتاح nav")
    nav_paths: set = set()
    collect_nav_paths(nav, nav_paths, {})
    print(f"[2/5] استخراج nav ......................... {len(nav_paths)} مساراً")

    check_nav_files(nav_paths)
    n_missing = sum(1 for e in errors if e.startswith("[nav→files]"))
    n_twin = sum(1 for e in errors if e.startswith("[bilingual]"))
    print(f"[3/5] وجود الملفات + التوائم .............. "
          f"{n_missing} مفقود، {n_twin} بلا توأم")

    find_orphans(nav_paths)
    n_orphan = sum(1 for e in errors if e.startswith(("[orphan]", "[orphan-en]", "[structure]")))
    print(f"[4/5] الصفحات اليتيمة ..................... {n_orphan} يتيمة")

    check_question_bank_links()
    print("[5/5] روابط بنك الأسئلة ................... "
          f"{sum(1 for e in errors if e.startswith('[question-bank]'))} مقطوعة")

    if warnings:
        print("\n--- تحذيرات ---")
        for w in warnings:
            print(f"  ⚠ {w}")

    if errors:
        print(f"\n✗ فشل الفحص: {len(errors)} خطأ\n")
        for e in errors:
            print(f"  ✗ {e}")
        return 1

    print("\n✓ نجاح: nav متسق، ثنائية اللغة كاملة، لا أيتام، روابط الاختبار سليمة.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
