# 🛠️ دليل التطوير | Development Guide

هذا الدليل يشرح كل ما تحتاجه لتعديل الموقع وتشغيله محلياً ونشره: طريقة التعديل، المواصفات التقنية، وطريقة النشر على Cloudflare Pages.

This guide covers everything you need to edit, run, and deploy the site: how to make changes, the technical specs, and deployment to Cloudflare Pages.

---

## 1️⃣ المواصفات التقنية / Technical specifications

| المكوّن / Component | الإصدار / Version |
|---|---|
| Python (مُختبَر / tested) | 3.14 |
| MkDocs | 1.6.1 |
| Material for MkDocs | 9.7.6 |
| mkdocs-static-i18n | 1.3.1 (`docs_structure: suffix`) |
| pymdown-extensions | 11.0 |

كل الإصدارات مثبّتة في `requirements.txt` — لا تُحدّث إصداراً دون اختبار بناء كامل.

All versions are pinned in `requirements.txt` — never bump a version without a full build test.

### بنية ثنائية اللغة / Bilingual structure

نمط اللاحقة (`suffix`): كل صفحة عربية ملف `.md` عادي، ومقابلها إنجليزي بنفس الاسم + `.en.md`:

The suffix pattern: every Arabic page is a plain `.md` file with an English twin at the same name plus `.en.md`:

```
docs/a1/kursbuch/lektion-01.md      ← العربية (الافتراضي على /)
docs/a1/kursbuch/lektion-01.en.md   ← English (تحت /en/)
```

**قاعدة ذهبية:** كل تعديل على صفحة يجب أن يُطبَّق على توأمها باللغتين معاً.

**Golden rule:** any content change must be applied to both language twins.

---

## 2️⃣ الإعداد والتشغيل محلياً / Setup & local run

```bash
# 1) استنساخ المشروع / clone
git clone https://github.com/1cosmicacademy-code/study.git
cd study

# 2) بيئة افتراضية / virtual environment
python -m venv .venv

# 3) التثبيت / install
.venv/Scripts/pip install -r requirements.txt    # ويندوز
source .venv/bin/activate && pip install -r requirements.txt   # لينكس/ماك

# 4) خادم المعاينة الحي / live preview server
.venv/Scripts/mkdocs serve        # ثم افتح http://localhost:8000
```

---

## 3️⃣ هيكل المشروع / Project structure

```
study/
├── docs/                      ← محتوى الموقع (يُنشر) — published site content
│   ├── index.md / index.en.md ← الصفحة الرئيسية AR/EN
│   ├── about.md / about.en.md ← صفحة «عن الموقع»
│   ├── a1/ a2/ b1/
│   │   ├── kursbuch/          ← دروس كتاب الدروس (20 درساً × 3 مستويات)
│   │   └── ubungsbuch/        ← دفتر التمارين التفاعلي
│   ├── grammatik/             ← 98 موضوع قواعد
│   ├── einstufungstest/       ← فحص المستوى (90 سؤالاً من بنك 274)
│   ├── plan/                  ← الخطط الدراسية Smart · Intensive · Turbo
│   ├── assets/js/             ← سكربتات التمارين والفيديو وفحص المستوى
│   └── videos.json            ← بيانات فيديوهات الدروس (يقرأها video-switcher.js)
├── overrides/                 ← تخصيصات قالب Material (التذييل وغيره)
├── scripts/verify-nav.py      ← حارس الاتساق الآلي (إلزامي قبل كل دفع)
├── internal/                  ← أوراق عمل داخلية — لا تُنشر أبداً
├── mkdocs.yml                 ← إعدادات الموقع وقائمة nav
└── requirements.txt           ← اعتمادات بايثون المثبّتة الإصدارات
```

### السكربتات الرئيسية في `docs/assets/js/`

| الملف | وظيفته |
|---|---|
| `exercise-checker.js` | تصحيح التمارين التفاعلية لحظياً (choice / text / match) |
| `level-test.js` | تشغيل فحص المستوى وخلط الخيارات وبناء تقرير الفجوات |
| `question-bank.js` | بنك الأسئلة (274 سؤالاً) مع روابط الدروس والقواعد المقفلة لكل فجوة |
| `video-switcher.js` | تضمين فيديو الدرس المناسب للغة الموقع عبر `data-video-id` |

---

## 4️⃣ طريقة التعديل / How to edit

### تعديل محتوى درس أو قاعدة

1. عدّل ملف `.md` العربي **وتوأمه** `.en.md` في التعديل نفسه.
2. إن كانت الصفحة جديدة: سجّلها في `mkdocs.yml` تحت القسم المناسب من `nav`.
3. شغّل بوابة الجودة (أدناه).

### إضافة/تعديل تمرين تفاعلي

التمارين تُعرَّف بسمات HTML داخل الـ Markdown:

```html
<div class="exercise" data-type="choice" data-answers="A,C,B"> ... </div>
```

- `data-type`: `choice` أو `text` أو `match`
- `data-answers`: الإجابات الصحيحة — بحروف **لاتينية** (`A/B/C`) وليست عربية
- عدد القيم في `data-answers` = عدد الأسئلة في التمرين تماماً

### ربط فيديو بدرس

1. أضف مدخل الدرس في `docs/videos.json` بمعرّف يوتيوب لكل لغة.
2. في ملف الدرس ضع السمة `data-video-id` على العنصر المخصص.
3. `video-switcher.js` يتكفل بالباقي تلقائياً.

### قواعد صارمة

- ❌ لا تعدّل ملفات JS/CSS إلا إذا كانت المشكلة في كيفية عملها نفسها.
- ❌ لا تحذف صفحة موجودة دون تحديث `nav` ومعالجة الروابط الواردة إليها.
- ✅ أي مسار داخلي بين الصفحات: اختبر أنه يعمل بعد التعديل.

---

## 5️⃣ بوابة الجودة قبل أي دفع / Quality gate before pushing

```bash
# 1) البناء يجب أن يمر نظيفاً (0 ERROR)
.venv/Scripts/mkdocs build

# 2) الحارس الآلي — يفحص:
#    - سلامة YAML وصحة mkdocs.yml
#    - وجود كل مسارات nav + توائم .en.md
#    - عدم وجود صفحات يتيمة
#    - روابط بنك الأسئلة (134 هدفاً)
.venv/Scripts/python.exe scripts/verify-nav.py
```

إن أعاد `verify-nav.py` رمز خطأ غير صفري → **لا تدفع**؛ أصلح أولاً.

If `verify-nav.py` exits non-zero → **do not push**; fix first.

---

## 6️⃣ النشر على Cloudflare Pages / Deployment

النشر آلي بالكامل عبر **تكامل Git** في Cloudflare Pages:

Deployment is fully automatic via Cloudflare Pages' **Git integration**:

1. ادفع إلى `main` →
2. Cloudflare Pages يلتقط الدفع ويبني تلقائياً (~90 ثانية):
   - **Build command:** `mkdocs build`
   - **Output directory:** `site`
3. الموقع الحي يتحدث فور نجاح البناء: [study-german.pages.dev](https://study-german.pages.dev)

### ملاحظات النشر

- لا حاجة لأي خطوة يدوية — «الدفع إلى main هو النشر».
- مجلد `internal/` موجود في المستودع لكنه خارج `docs/` فلن يظهر في الموقع المنشور أبداً.
- ملف `netlify.toml` متبقٍّ لتوجيه قديم فقط؛ الاستضافة الفعلية هي Cloudflare Pages.
- بعد أي دفع: افتح رابطاً أو اثنين من المعدَّل وتحقق أن التغيير ظهر فعلاً.

No manual step is needed — "pushing to main is deploying". The `internal/` folder lives in the repo but outside `docs/`, so it is never published.

---

## 7️⃣ سير عمل Git المقترح / Suggested Git workflow

```bash
# فرع لكل مهمة / one branch per task
git checkout -b feat/my-feature     # أو fix/my-fix

# ... عدّل ثم تحقق من البوابة ...
.venv/Scripts/mkdocs build && .venv/Scripts/python.exe scripts/verify-nav.py

git add <files>
git commit -m "feat: وصف واضح للتغيير"
git push origin feat/my-feature     # ثم دمجه في main عبر PR أو مباشرة
```
