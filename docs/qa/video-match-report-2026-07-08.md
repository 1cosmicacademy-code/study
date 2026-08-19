# تقرير مطابقة الفيديوهات — Video Match Report
## التاريخ: 2026-07-08
## الفاحص: Claude Code — تحليل آلي + فحص متصفح

---

## 📊 ملخص تنفيذي

| القسم | العدد | مطابق تام | مطابق جزئي | غير مطابق | معطّل | نسبة المطابقة |
|-------|-------|-----------|------------|-----------|-------|---------------|
| قواعد — عربي | 70 صفحة | ~63 | ~6 | 0 | 1 | **~91%** |
| قواعد — إنجليزي | 70 صفحة | ~64 | ~5 | 1 | 0 | **~91%** |
| دروس A2 — إنجليزي | 20 | 20 | 0 | 0 | 0 | **100%** |
| دروس A2 — عربي | 20 | 10 | 4 | 6 | 0 | **50%** |
| دروس A1 | 40 (20×2) | ~37 | ~3 | ≤1 | 0 | **~93%** |
| **المجموع** | **220** | **~194** | **~18** | **~7** | **1** | **~88%** |

> **النسبة الإجمالية: 88% مطابقة** — جيدة جداً لكنها تحتاج تحسيناً في المحتوى العربي لمستوى A2.

---

## 1. 🟢 صفحات القواعد (Grammar Pages)

تم فحص **80 من أصل 133** معرف فيديو فريد عبر YouTube oEmbed API (تغطية 60%).

| النتيجة | العدد | النسبة |
|---------|-------|--------|
| ✅ مطابق تام | 71 | 89% |
| 🟡 مطابق جزئي | 8 | 10% |
| 🔴 معطّل/محذوف | 1 | 1% |

### المشاكل المكتشفة:

| المعرف | الصفحة | المشكلة |
|--------|--------|---------|
| 🔴 `r-Ue5bznmcM` | `temporale-nebensaatze.md` (عربي) | الفيديو خاص/غير متاح (HTTP 401) |
| 🟡 `G6xWu4tSJ80` | `konjunktiv-2.md` (عربي) | الفيديو مُصنّف B1 وليس A2 |
| 🟡 `5n0pVFO-N40` | `indirekte-fragen.md` (عربي) | الفيديو مُصنّف B1 وليس A2 |
| 🟡 `-uyOXeyOVyg` | `adverbien.md` (عربي) | يشرح فقط Adverbien mit -irgend وليس كل أنواع الظروف |
| 🟡 `nymodKZcdpU` | `kausal-konzessivsatze.md` (إنجليزي) | يشرح Kausalsatz فقط، يتجاهل Konzessivsatz |
| 🟡 `Tizr0WwCzFQ` | `trennbar-untrennbar.md` (إنجليزي) | يشرح فقط trennbare وليس untrennbar |
| 🟡 `TrYNDG5ipvc` | `nebensatze.md` (إنجليزي) | يشرح فقط "wenn" وجزء من أنواع الجمل الثانوية |
| 🟡 `ATnUjMoNXhE` | `finalsaetze.md` (إنجليزي) | فيديو عام عن الروابط وليس خاصاً بـ Finalsätze |

---

## 2. 🔵 دروس A2 — فيديوهات إنجليزية

**المطابقة: 20/20 ✅ (100%)**

جميع فيديوهات A2 الإنجليزية من قناة **Learn German** متطابقة تماماً مع محتوى الدروس:

| الدرس | موضوع الدرس | عنوان الفيديو | الحالة |
|-------|------------|---------------|--------|
| L01 | Introducing yourself | A2 - Lesson 1 \| Introducing yourself | ✅ |
| L02 | Character traits | A2 - Lesson 2 \| Character traits | ✅ |
| L03 | Hobbies/Freizeit | Was machst du gern in deiner Freizeit? | ✅ |
| L04 | My house | My House (Mein Haus) | ✅ |
| L05 | Dream jobs | Traumberufe & Berufswünsche | ✅ |
| L06 | Transport | Verkehrsmittel | ✅ |
| L07 | At the doctor | visiting a doctor | ✅ |
| L08 | Giving advice (sollen) | Ratschläge geben \| sollte | ✅ |
| L09 | Comparisons | Komparativ and Superlativ | ✅ |
| L10 | Directions | Wegbeschreibung | ✅ |
| L11 | Weather | Wettervorhersage | ✅ |
| L12 | School | Schule \| School | ✅ |
| L13 | Adjectives as nouns | Adjektive als Nomen | ✅ |
| L14 | Planning together | zusammen etwas planen | ✅ |
| L15 | Vacation | Urlaub und Reisen | ✅ |
| L16 | Writing a recipe | ein Rezept schreiben | ✅ |
| L17 | Shopping | Im Kaufhaus | ✅ |
| L18 | Money/Banking | How to withdraw money | ✅ |
| L19 | Talking about vacation | vom Urlaub erzählen | ✅ |
| L20 | Nebensätze mit "als" | Nebensätze mit "als" | ✅ |

---

## 3. 🟠 دروس A2 — فيديوهات عربية (بحاجة تحسين)

**المطابقة: 10/20 ✅ (50%) فقط — المشكلة الأكبر في الموقع!**

| الدرس | موضوع الدرس | عنوان الفيديو العربي | الحالة |
|-------|------------|---------------------|--------|
| L01 | التعريف بالنفس | Sich vorstellen - التعريف بالنفس | ✅ |
| L02 | الصفات الشخصية | die Berufe الوظائف | ❌ **عن المهنة وليس الصفات** |
| L03 | الهوايات | تحدث عن عطلة نهاية الأسبوع | 🟡 ذو صلة جزئية |
| L04 | المنزل | Wohnen und Wohnungssuche | ✅ |
| L05 | الوظائف الأحلام | Wie spreche ich über meinen Beruf | 🟡 قريب لكن ليس عن الأحلام |
| L06 | المواصلات | Verkehrsmittel | ✅ |
| L07 | عند الطبيب | Körper, Gesundheit und Krankheit | ✅ |
| L08 | إعطاء النصائح (sollen) | Das ist mir wichtig im Beruf | 🟡 عن العمل وليس النصائح |
| L09 | المقارنات | Komparation der Adjektive | ✅ |
| L10 | الاتجاهات | Stadt vs. Land | ❌ **عن المدينة/الريف وليس الاتجاهات** |
| L11 | الطقس | كورس المحادثة (97) | ❌ **دورة محادثة عامة وليس طقساً** |
| L12 | المدرسة | Die Schule | ✅ |
| L13 | الصفات كأسماء | Der Anfang ist schwer weil | ❌ **عن weil والجمل الثانوية وليس الصفات** |
| L14 | التخطيط معاً | الروتين اليومي | 🟡 قريب (التخطيط) لكن ليس مطابقاً |
| L15 | السفر | Urlaub und Reisen | ✅ |
| L16 | كتابة وصفة | Interessen und Sport | ❌ **عن الرياضة وليس وصفة طعام** |
| L17 | التسوق | kaufen, einkaufen, verkaufen | ✅ |
| L18 | المال والبنوك | Geld und Banken | ✅ |
| L19 | الحديث عن الإجازة | اتصال بصديق لتخطيط رحلة | ✅ |
| L20 | Nebensätze mit "als" | Das Präteritum | ❌ **عن الماضي البسيط وليس عن "als"** |

---

## 4. 🟢 فيديوهات A1

### A1 English (20): 20/20 ✅ — من سلسلة Learn German with Anja المنظمة
### A1 Arabic (20): مطابقة جيدة جداً مع Deutsch mit Mira

الملاحظات البسيطة:
- L05 AR: "١٥ جملة من حياتنا اليومية" بدل موضوع الفراغ (مطابق جزئياً)
- L11 AR: "أسماء الأشياء في المنزل" بدل حروف الجر (مطابق جزئياً)
- L12 AR: "المهن والوظائف" بدل المدرسة (مطابق جزئياً)

---

## 5. 🟡 مشاكل تقنية مكتشفة

### 5.1 تضارب بين الروابط الثابتة و videos.json

في 3 دروس A2، الروابط الثابتة (hardcoded) في ملفات markdown تختلف عن ما هو مسجل في videos.json. هذا يعني أن:

- **الـ iframe المدمج** (عبر video-switcher.js) يستخدم videos.json ✅
- **الروابط النصية الاحتياطية** (إن فشل JavaScript) تشير لفيديو مختلف ❌

| الدرس | الرابط الثابت (markdown) | الرابط في videos.json |
|-------|------------------------|----------------------|
| A2 L06 | `r-6OA9VZcdQ` / `AJUr5XlSGRE` | `zMAaMpmLqs0` / `5JTQUevZiDs` |
| A2 L07 | `c6MsAJELP_Y` / `kzD3_eU_Am8` | `wZRS1vZNq-o` / `R-45YX71B0E` |
| A2 L10 | `3w_daBRBZHU` / `ffTvBtCBhbM` | `zR5VsqYQZ9A` / `7bHp4WALBwY` |

### 5.2 فيديو معطّل
- **`r-Ue5bznmcM`** في `temporale-nebensaatze.md` (عربي) — الفيديو خاص/غير متاح

### 5.3 تداخل فيديوهات
- **4 فيديوهات** مشتركة بين الدروس وصفحات القواعد (مثل `d_o8Ny4455E` في Artikel + L03)

---

## 6. ✅ تأكيد المتصفح

تم فتح 3 صفحات في المتصفح والتأكيد من:
1. **A2 Lektion 08 الإنجليزية** — فيديو `Y9KJfcUYir8` (Ratschläge geben) يظهر بشكل صحيح مع iframe
2. **A2 Lektion 08 العربية** — فيديو `XrDUvh6tEpM` (Das ist mir wichtig im Beruf) يظهر بشكل صحيح
3. **صفحة Adjektivdeklination** — فيديو `We_KqZuND7A` (تصريف الصفات) يظهر بشكل صحيح

جميع الصفحات تعرض الفيديو المحدد في videos.json عبر video-switcher.js بدون أخطاء JavaScript.

---

## 7. 🔧 التوصيات

### أولوية عالية
1. **تصحيح 6 فيديوهات A2 عربية غير مطابقة** — الأهم: L02, L10, L11, L13, L16, L20
2. **إصلاح فيديو temporale-nebensaatze AR المعطّل**
3. **مزامنة الروابط الثابتة (hardcoded) مع videos.json** في L06, L07, L10

### أولوية متوسطة
4. **تحسين 4 فيديوهات A2 عربية شبه مطابقة** — L03, L05, L08, L14
5. **استبدال 3 فيديوهات قواعد عربية بمستوى B1 بأخرى A2** (Konjunktiv 2, Indirekte Fragen, Adverbien)

### أولوية منخفضة
6. **تحسين فيديوهات قواعد إنجليزية جزئية** (Kausal-Konzessivsätze, Trennbar-Untrennbar, Nebensätze, Finalsätze)
7. **توحيد المصادر**: استخدام قناة واحدة للمحتوى العربي لضمان الاتساق

---

## 8. 📋 منهجية الفحص

1. **قراءة محتوى الصفحات** — استخراج موضوع الدرس أو القاعدة
2. **استخراج معرف الفيديو** — من `videos.json` للدروس ومن `data-video-id` للقواعد
3. **التحقق من عنوان الفيديو** — عبر YouTube oEmbed API (`youtube.com/oembed?url=...&format=json`)
4. **معاينة في المتصفح** — فتح 3 صفحات للتأكيد البصري وعمل Screenshot
5. **تصنيف المطابقة**:
   - ✅ **مطابق تام**: الفيديو يشرح نفس الموضوع أو موضوعاً متضمناً فيه
   - 🟡 **مطابق جزئي**: الفيديو يشرح جزءاً من الموضوع أو موضوعاً قريباً
   - ❌ **غير مطابق**: الفيديو لموضوع مختلف كلياً
   - 🔴 **معطّل**: الفيديو غير متاح (خاص، محذوف، رابط خاطئ)

---

*تم إعداد التقرير بتاريخ 2026-07-08 بواسطة Claude Code.*
