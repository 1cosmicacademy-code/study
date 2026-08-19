# كتيّب توليد المحتوى — Content Generation Brief

> **الهدف:** عقد موحّد لكل ملف محتوى جديد في موقع "دراسة" (تعلم الألمانية A1–B1).
> أي ملف يتم إنشاؤه أو تحريره يجب أن يلتزم بهذا الكتيّب حرفياً. هو المرجع الذي يرجع إليه كل Subagent أو جلسة مستقبلية.

---

## 1. قيود غير قابلة للتفاوض (Hard Constraints)

### 1.1 حقوق النشر (الأهم)
- **ممنوع نهائياً:** نسخ نص حرفي من أي كتاب (Treffpunkt، Grammatik aktiv، إلخ).
- **المسموح:** استخدام *المواضيع* و*التمارين* كمصدر إلهام فقط، ثم كتابة محتوى أصلي مُعاد صياغته بأمثلة أصلية 100%.
- كل مثال يُكتب من رأسي — لا يُنسخ من الكتاب.
- المصادر المصدرية (`book/`) مجمّدة في `.gitignore` — لا تُنشر ولا تُرجع في الـ repo.

### 1.2 دقة القواعد (لا تبسيط مقصود)
- **"لا توجز بالقواعد إشرحها بدقة"** — لا تُبسّط قاعدة لدرجة فقدان معناها.
- اذكر الاستثناءات المهمة وحدّد بشكل صحيح.
- تحقق من التصريفات والعيوب النحوية قبل الكتابة.

### 1.3 ثنائية اللغة (إلزامية)
- **كل درس = ملفان:** `xxx.md` (عربي، RTL) + `xxx.en.md` (إنجليزي، LTR).
- نفس الهيكل، نفس العرض، نفس المعلومات، نفس الجودة في الملفين.
- لا تُظهر صفحة عربية أو إنجليزية يتيمة.
- في الملف العربي: الشرح بالعربية + الأمثلة بالألمانية + الترجمة العربية.
- في الملف الإنجليزي: الشرح بالإنجليزية + الأمثلة بالألمانية + الترجمة الإنجليزية.

### 1.4 نوع النظام التفاعلي (data-answers)
نظام التمارين يعتمد على `docs/assets/js/exercise-checker.js`:
- `data-type="choice"`: data-answers أحرف **لاتينية** A/B/C (وليست أ/ب/ج).
- `data-type="text"`: إجابات نصية، عدة إجابات مقبولة مفصولة بـ `|`.
- `data-type="match"`: حروف اختيار من قائمة.
- **عدد عناصر `data-answers` يجب أن يساوي عدد صفوف الجدول** (tbody tr).

---

## 2. القالب الموحّد لصفحة القواعد (Grammatik)

### 2.1 الملف العربي `xxx.md` — الهيكل بالترتيب:

```markdown
# {الموضوع} ({المصطلح الألماني}) في اللغة الألمانية

🎯 **{Akronym المصطلح}** {شرح أولي بجملة واحدة وواضحة}.

---

## 📺 فيديو توضيحي
فيديو تعليمي يشرح هذه القاعدة بشكل مبسط مع أمثلة تطبيقية.

<div class="video-container" data-video-id="{YT_ID}"></div>

## 💡 {مفهوم تمهيدي أو جدول مقارنة}

| الألمانية | الترجمة |
|-----------|---------|
| ... | ... |

---

## ⚠️ تكوين/القاعدة الأساسية

### القاعدة الأساسية:
> **{قاعدة مختصرة}**

```
[بنية صيغة]
```

**أمثلة:**
- `{German}.` — {عربي}.
- ...

### {جدول تصريف أو حالة}:

| الضمير/الحالة | {العنوان} |
|--------|------|
| ... | ... |

---

## ⚠️ {قسم ثانوي 1}

شرح دقيق مع جدول وأمثلة.

---

## ⚠️ {قسم ثانوي 2 — الاستثناءات/حالات خاصة}

📌 **انتبه:** {ملاحظة مهمة}.

---

## ✅ جمل أمثلة مع ترجمة

| الجملة | الترجمة |
|--------|---------|
| ... | ... |

---

## 📝 تمارين

✏️ **{تعليمة التمرين 1}:**

<div class="exercise" markdown="1" data-answers='["A","B","A",...]'>
| # | {السؤال} | {الخيار أ} | {الخيار ب} | {الخيار ج} |
|---|----------|----------|----------|----------|
| 1 | ... | ... | ... | ... |
</div>

✏️ **{تعليمة التمرين 2 — text}:**

<div class="exercise" markdown="1" data-answers='["Antwort1","Antwort2","Antwort3|Alternative"]'>
| # | الجملة | الإجابة |
|---|--------|---------|
| 1 | ... | |
</div>

---

## 📖 الدروس المرتبطة

<div class="lesson-links">

<a href="/a1/kursbuch/lektion-XX/" class="lesson-btn">🇩🇪 Lektion XX: {العنوان}</a>
<a href="/a2/ubungsbuch/lektion-XX/" class="lesson-btn">🇩🇪 Übungsbuch Lektion XX: {العنوان}</a>

</div>
---

💡 **نصيحة سريعة:** {نصيحة عملية للامتحان}.

🔙 [العودة إلى القواعد](index.md)
```

### 2.2 الملف الإنجليزي `xxx.en.md` — نفس الهيكل بالإنجليزية.
- H1: `# {Topic} ({German Term}) in German`
- كل `##` بالعربية → `##` بالإنجليزية.
- الترجمة في الجداول بالإنجليزية.
- الفيديو: `data-video-id` لنسخة إنجليزية.
- السؤال الأخير: `[Back to Grammar](index.md)`.

---

## 3. القالب الموحّد للدرس (Kursbuch)

### 3.1 الأسلوب الأحدث (B1 — يُفضَّل توحيده):
```
H1 # 📕 Lektion XX: {Title German} — {العنوان}
منعطف تقديمي (blockquote)
## 🎬 فيديو الدرس
## 1. 🆕 كلمات جديدة (مفردات مع جداول 3 أعمدة: الألمانية | النطق | العربية)
## 2. 📖 نص قراءة (قطعة + أسئلة)
## 3. 📚 القاعدة المرتبطة (شرح نحوي موجز + روابط)
## 4. 🏋️ تمارين تفاعلية (Exercise 1 Multiple Choice / Exercise 2 Fill / Exercise 3 Match)
## 5. 💬 محادثة (حوار)
عودة + روابط
```

### 3.2 النطق:
- الأسلوب B: `die Party | [دي بارتي] — dee PAR-tee | الحفلة`

---

## 4. مواضيع القواعد: خريطة التوسعة الحالية (71 → 85)

المواضيع الجديدة الإضافية 14 (كل موضوع = `.md` + `.en.md`):

| # | slug | الموضوع | الفئة | المستوى |
|---|------|---------|-------|:-------:|
| 71 | konjunktiv-1 | Konjunktiv 1 / Indirekte Rede (الخطاب غير المباشر) | Satzverbindung | B1 |
| 72 | passiv-ersatzformen | Passiversatzformen (man, sich lassen, sein + zu) | Verben | B1 |
| 73 | relativsaetze-mit-praepositionen | Relativsätze mit Präpositionen | Satzverbindung | B1 |
| 74 | konditionalsaetze | Konditionalsätze (wenn, falls) | Satzverbindung | B1 |
| 75 | konsekutivsaetze | Konsekutivsätze (sodass, so…dass) | Satzverbindung | B1 |
| 76 | adversative-konnektoren | aber, sondern, jedoch, dagegen | Konnektoren | B1 |
| 77 | konjunktionaladverbien | deshalb, deswegen, trotzdem, dann | Konnektoren | B1 |
| 78 | vergleichssaetze-je-desto | je…desto / je…umso | Satzverbindung | B1 |
| 79 | am-progressiv | am/beim + sein + Infinitiv (Progressiv) | Verben | A2–B1 |
| 80 | futur-2 | Futur 2 | Verben | B1 |
| 81 | nomen-verb-verbindungen | Feste Nomen-Verb-Verbindungen | Nomen | B1 |
| 82 | substantivierungen | Substantivableitungen (-ung, -heit, -keit, -schaft, -tion) | Nomen | B1 |
| 83 | adjektiv-suffixe | Adjektivsuffixe (-ig, -lich, -isch, -bar, -los, -voll) | Adjektive | B1 |
| 84 | modaladverbien | vielleicht, bestimmt, wahrscheinlich | Adverbien | A2–B1 |

*(الترقيم يتبع الفهرس؛ الموضع في `index.md` والأقسام يُضبط عند الإدراج.)*

---

## 5. قائمة التحقق قبل تسليم أي ملف

- [ ] المحتوى **أصلي** (لا نسخ حرفي من كتاب)؟
- [ ] القواعد **دقيقة** — لا تبسيط يفقد المعنى؟
- [ ] الإملاء والنحو سليمان عربياً وإنجليزياً؟
- [ ] الجداول 3 أعمدة على الأقل، بلا خلايا فارغة؟
- [ ] `data-answers` JSON صالح، حروف لاتينية، العدد = عدد الصفوف؟
- [ ] الصفحتان `.md` و `.en.md` موجودتان بنفس الجودة؟
- [ ] فيديو عربي (عربي يشرح) + فيديو إنجليزي (إنجليزي يشرح)؟
- [ ] روابط الدروس المرتبطة تشير لملفات قائمة فعلاً؟
- [ ] `mkdocs build --verbose` يمر بدون ERROR؟
- [ ] الصفحة العربية تبقى RTL والصفحة الإنجليزية LTR؟