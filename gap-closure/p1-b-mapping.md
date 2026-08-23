# P1-B — جدول تعيينات «إعادة تموضع القواعد الرسمية» (إضافة لا استبدال)

**التاريخ:** 2026-08-22
**الفرع:** `feat/gap-closure`
**المرجع:** تقرير الفجوة الشامل 2026-08-22 §4.1 — أعيد التحقق من كل بند بـgrep مباشرة على دروس الموقع الحالية (بعد إصلاحات P0)
**المصدر الرسمي للقواعد:** الفهرس المطبوع داخل كتب Treffpunkt كما هو مسجل في `book/*_Content.md` (الأداة الموثوقة regenerate_content_md.py):
- A1: `book/Treffpunkt_A1_Gesamtband_Content.md` (سطور الفهرس 232–452)
- A2: `book/Treffpunkt_A2_Teilband1_Content.md` (فهرس 211–324) + `book/Treffpunkt_A2_Teilband2_Content.md` (فهرس 330–422)
- B1: `book/Treffpunkt_B1_Content.md` (فهرس 231–481)

## قواعد الموجة (ملزمة للوكلاء الكتابيين)

1. **إضافة فقط:** كل مهمة = إضافة قسم/أقسام شرح جديدة إلى الدرس في موضعه الصحيح. **ممنوع** حذف أو تعديل المحتوى القائم أو التمارين (`data-*`) أو إعادة ترتيب الأقسام.
2. **استثنيات خارج الموجة:**
   - **Perfekt/Partizip II** بأي مستوى — مملوكة لمهمة P0-B المنجزة (درس A2-M1 الجديد). حيث تظهر هنا كُتبت بين قوسين «مستثناة» ولا يُخطط لها شيء.
   - **`docs/b1/kursbuch/lektion-17(.en).md` بأكمله** — يعاد كتابته الآن بمهمة موازية (EU/AGG/trotz+Genitiv/je…desto/anstatt…zu داخلها). صفه محفوظ أدناه للتوثيق فقط.
   - **تمارين الدروس الموجودة** محمية — الموجة أقسام شروح فقط.
3. **تعارض جارٍ:** ملفات `docs/a2/kursbuch/lektion-02..06(.en).md` قيد تحويل تفاعلي بمهام أخرى الآن — صفوفها معلّمة «نعم» وتُنفَّذ آخراً أو تُؤجَّل لموجة لاحقة. (ملاحظة: `docs/a2/ubungsbuch/lektion-01..03(.en).md` أيضاً قيد التعديل لكنها لا تدخل هذا الجدول أصلاً لأن الجدول kursbuch فقط والتمارين محمية.)
4. عند الإضافة: الربط بصفحات `/grammatik/` الموجودة حيث تتوفر (مذكورة في عمود الإضافة)، والحفاظ على اصطلاحات Bidi والنطق المعتمدة في الدرس.

---

## الجدول 1 — المستوى A1 (20 وحدة)

| # | عنوان الوحدة بالكتاب | النقاط القواعدية الرسمية | درس الموقع (ar + en) | الحكم | ما يجب إضافته باختصار | تعارض جارٍ؟ |
|---|---|---|---|---|---|---|
| U1 | Willkommen! | Verben: Präsens ich, du, Sie • Präposition aus • Verben im Satz | `docs/a1/kursbuch/lektion-01.md` + `.en.md` | موجودة (شبه كاملة) | قسم مصغر «الفعل دائماً في المركز الثاني» (Satzbau)؛ إضافة **es** لجدول الضمائر (مفقود حالياً) | لا |
| U2 | Berufe | Wortbildung: صيغة المؤنث auf ‑in • Verben: Präsens (er/sie) | `docs/a1/kursbuch/lektion-02.md` + `.en.md` | موجودة | لا شيء — مغطاة (قسم «الجنس والمؤنث في المهن» + تصريف sein/arbeiten) | لا |
| U3 | Orte und Dinge | Nomen: Artikel • Personalpronomen er, es, sie | `docs/a1/kursbuch/lektion-03.md` + `.en.md` | جزئية | قسم قصير: الضمائر er/es/sie كإحلال للأسماء (جدول L1 ينقصه es أيضاً) | لا |
| U4 | Familie | Nomen: Plural • Präposition von • haben • Nomen: Akkusativ • Possessivartikel | `docs/a1/kursbuch/lektion-04.md` + `.en.md` | جزئية (Possessivartikel فقط في موضعها) | قسم von (von + Dativ للملكية) + تمهيد مبسط لـAkkusativ؛ الإحالة لـhaben (درس 5) وPlural (درس 7) | لا |
| U5 | Alltag und Freizeit | unregelmäßige Verben • Präposition am • Ja‑/Nein‑Fragen | `docs/a1/kursbuch/lektion-05.md` + `.en.md` | جزئية (haben الشاذ + am موجودة؛ الأسئلة بنعم/لا غائبة؛ الأفعال الشاذة كنظام غير مفصلة) | قسم Ja‑/Nein‑Fragen (صيغة السؤال بقلب الفعل) + توسيع جدول الأفعال الشاذة الشائعة | لا |
| U6 | Arbeitszeiten | trennbare Verben • Präpositionen um, von … bis … | `docs/a1/kursbuch/lektion-06.md` + `.en.md` | جزئية (um/von…bis مغطاة بقسم حروف الجر الزمنية؛ trennbare منزاحة إلى درس 5) | قسم مراجعة قصير للأفعال المنفصلة في سياق دوام العمل + إحالة `/grammatik/trennbare-verben/` | لا |
| U7 | Essen | Nullartikel • mögen, möchte‑ • Präpositionen mit, ohne | `docs/a1/kursbuch/lektion-07.md` + `.en.md` | غائبة كلياً (الدرس يعلم جمع+نيفاً بدلاً منها؛ möchte/ohne عابرة في الحوار فقط؛ Nullartikel=0 بالموقع كله) | قسم Nullartikel (الأسماء غير المعدودة والجمع العام في سياق الطعام) + قسم mögen/möchte + mit/ohne | لا |
| U8 | Eine Party | Komposita • Modalverb: können • Nomen: Artikel im Akkusativ | `docs/a1/kursbuch/lektion-08.md` + `.en.md` | غائبة كلياً (الدرس يعلم Perfekt — مستثناة من الموجة) | قسم Komposita (الكلمات المركبة: die Party + der Tag) + قسم können + ein/eine في Akkusativ؛ دون المساس بشرح Perfekt القائم | لا |
| U9 | Termine | möchte‑ • Modalverb: müssen • Präpositionen ab, bis, zwischen, zu • Personalpronomen: Akkusativ | `docs/a1/kursbuch/lektion-09.md` + `.en.md` | جزئية (möchte في جمل المواعيد فقط) | أقسام: müssen • ab/bis/zwischen/zu الزمنية والمكانية • الضمائر الشخصية بالأكوزاتيف (mich/dich…) | لا |
| U10 | Mit Bus und Bahn | Nomen: Dativ • Präpositionen mit, in, bei • Position 1 im Satz • Modalverb: dürfen | `docs/a1/kursbuch/lektion-10.md` + `.en.md` | جزئية (mit + Dativ مغطاة؛ dürfen منزاحة إلى درس 18؛ Position 1 غائبة) | قسم Position 1 (فتح الجملة بعنصر غير الفاعل) + قسم in/bei وسائط النقل + إحالة dürfen لدرس 18 | لا |
| U11 | Wohnen | Possessivartikel unser, euer • (Perfekt mit haben — مستثناة) | `docs/a1/kursbuch/lektion-11.md` + `.en.md` | غائبة من موضعها (unser/euer لا يُدرَّسان إلا ضمن جدول عام في درس 4؛ Perfekt-haben في درس 8) | قسم unser/euer في سياق السكن المشترك (unsere Wohnung) | لا |
| U12 | Ausbildung | Modalverben: können, wollen • (Perfekt mit sein — مستثناة) • Präpositionen seit, vor, in | `docs/a1/kursbuch/lektion-12.md` + `.en.md` | غائبة كلياً (wollen = 0 بالمستوى كلّه! seit = 0 بالمستوى!) | قسم wollen كمودال + قسم seit/vor/in الزمنية (seit + Dativ منذ) | لا |
| U13 | Beim Arzt | Imperativ mit Sie • Präteritum: sein, haben | `docs/a1/kursbuch/lektion-13.md` + `.en.md` | غائبة كلياً (war/hatte = 0؛ Imperativ زر قواعد فقط) | قسم Präteritum war/hatte (وصف الأعراض بالماضي: Gestern hatte ich Fieber) + قسم Imperativ mit Sie (Bleiben Sie bitte zu Hause) + إحالة `/grammatik/imperativ/` | لا |
| U14 | Die Krankschreibung | Präpositionen vor, nach • Modalverb: sollen | `docs/a1/kursbuch/lektion-14.md` + `.en.md` | غائبة كلياً (vor/nach/sollen = 0 في الدرس) | قسم vor/nach الزمنيتان (vor dem Essen / nach dem Essen) + قسم sollen للتوجيه الطبي (Du sollst Medikamente nehmen) | لا |
| U15 | Wege in der Stadt | es gibt • Wechselpräpositionen (+ Dativ) • und, aber, oder | `docs/a1/kursbuch/lektion-15.md` + `.en.md` | غائبة كلياً (**es gibt = 0 في الموقع بأكمله**؛ zum/zur تُشرح دون تسمية Wechselpräpositionen؛ الروابط und/aber/oder غير مدرسة) | قسم es gibt + قسم Wechselpräpositionen an/auf/in (+Dativ) بتسميتها الرسمية + إحالة `/grammatik/wechselprapositionen/` + قسم روابط und/aber/oder | لا |
| U16 | Im Geschäft | Verben mit Dativ • Personalpronomen: Dativ • welche‑ und der, das, die | `docs/a1/kursbuch/lektion-16.md` + `.en.md` | غائبة كلياً (gefallen/passen/Dativ-ضمائر/welche = 0 في الدرس) | قسم أفعال الميل بالDativ (gefallen, passen, stehen) + ضمائر mir/dir/Ihnen + قسم welch- (Welchen Mantel?) | لا |
| U17 | Arbeiten | (Perfekt: trennbare Verben und Verben auf ‑ieren — مستثناة) • Sätze mit denn | `docs/a1/kursbuch/lektion-17.md` + `.en.md` | جزئية شكلية (روابط قواعد فقط؛ denn = 0 بالمستوى) | قسم denn (السبب: Ich lerne Deutsch, denn ich brauche einen Job) | لا |
| U18 | Beim Amt | Könnten/Würden Sie …? • Präposition für • Datum, Ordinalzahlen | `docs/a1/kursbuch/lektion-18.md` + `.en.md` | جزئية (Modalverben الرسمية بصيغها الأساسية können/dürfen/müssen/sollen موجودة؛ Könnten/Würden = 0؛ Ordinalzahlen = 0 بالمستوى) | قسم Könnten/Würden Sie …? (الطلب المهذب) + قسم الأعداد الترتيبية والتاريخ + إحالة `/grammatik/ordinalzahlen/` | لا |
| U19 | Unterwegs in Deutschland | Pronomen es • Präpositionen nach, in, zu | `docs/a1/kursbuch/lektion-19.md` + `.en.md` | جزئية (nach مثالاً في أمثلة fahren؛ لا تعليم منهجي؛ es الأحوالية غائبة) | قسم nach/in/zu الاتجاهية نظامياً (nach Berlin / in die Schweiz / zum Bahnhof) + قسم es الأحوالية (Es regnet / Wie geht es dir?) | لا |
| U20 | Feste und Feiertage | wer, was im Akkusativ • Imperativ mit du, ihr • ja, nein, doch | `docs/a1/kursbuch/lektion-20.md` + `.en.md` | غائبة كلياً (wer/was الاستفهامية بالأكوزاتيف = 0؛ doch = 0) | قسم wen/was (Wen lädst du ein?) + قسم Imperativ du/ihr (Kauf bitte ein! / Kommt vorbei!) + قسم ja/nein/**doch** (الرد النافي للنفي) | لا |

---

## الجدول 2 — المستوى A2 (Teilband 1 = U1–U10، Teilband 2 = U11–U20 — تحقق بالعناوين الفعلية ✅)

| # | عنوان الوحدة بالكتاب | النقاط القواعدية الرسمية | درس الموقع (ar + en) | الحكم | ما يجب إضافته باختصار | تعارض جارٍ؟ |
|---|---|---|---|---|---|---|
| U1 | Unser neuer Kurs | (Perfekt: Partizip II untrennbar be-/er-/ver- — مستثناة P0-B) • alle, viele, einige, niemand | `docs/a2/kursbuch/lektion-01.md` + `.en.md` | غائبة كلياً (Quantoren = 0 بالمستوى؛ الدرس مراجعة تصريف) | قسم Quantoren (alle/viele/einige/kein/niemand + تصريفها) | لا |
| U2 | Arbeiten und lernen | Modalverben: Präteritum • Nomen auf ‑ung | `docs/a2/kursbuch/lektion-02.md` + `.en.md` | غائبة من موضعها (Präteritum Modalverben في درس 10! ‑ung = 0) | قسم تكوين الأسماء بـ‑ung (die Ausbildung, die Bewerbung) + إحالة Präteritum-Modalverben لدرس 10 | **نعم** |
| U3 | In der Freizeit | Verben: basteln, sammeln • Nebensätze mit weil | `docs/a2/kursbuch/lektion-03.md` + `.en.md` | غائبة (weil سطر واحد عابر داخل قسم الأفعال المنفصلة؛ ليست موضوعاً) | قسم weil-Nebensätze (الفعل في الآخر) في سياق الهوايات + إحالة `/grammatik/nebensatze/` | **نعم** |
| U4 | Wohnen und Nachbarn | Wechselpräpositionen • Verben: stehen, stellen, liegen, legen, hängen, stecken | `docs/a2/kursbuch/lektion-04.md` + `.en.md` | غائبة من موضعها (Wechselpräpositionen تُدرَّس في درس 6! أفعال الموضع/الاتجاه = 0) | قسم أفعال الموضع والاتجاه (stellen/stehen…) + إحالة `/grammatik/positions-direktionsverben/`؛ الإحالة لو Wechselpräp لدرس 6 | **نعم** |
| U5 | Mein neuer Job | Nebensätze mit dass • welch‑ und dies‑ | `docs/a2/kursbuch/lektion-05.md` + `.en.md` | غائبة من موضعها (dass في درس 11؛ welch-/dies- في درس 15 كضمائر إشارة) | قسم welch-/dies- قبل الأسماء (Welchen Vertrag? / diesen Job) + إحالة dass لدرس 11 | **نعم** |
| U6 | Auf dem Weg zur Arbeit | Nebensätze mit wenn • Datum | `docs/a2/kursbuch/lektion-06.md` + `.en.md` | غائبة من موضعها (wenn-Sätze تُدرَّس في درس 4! Datum عابر في درسَي 9 و12) | قسم كتابة التاريخ الألماني (am 11.6. / den 3. Oktober) + إحالة wenn لدرس 4 | **نعم** |
| U7 | Gesund bleiben | indirekte W‑Fragen • Verben: wissen | `docs/a2/kursbuch/lektion-07.md` + `.en.md` | غائبة كلياً (wissen = 0 كموضوع؛ الدرس يعلم Konjunktiv II) | قسم indirekte W-Fragen (Können Sie mir sagen, wie …?) + قسم wissen/weiß التصريفي + إحالة `/grammatik/indirekte-fragen/` | لا |
| U8 | Sicher am Arbeitsplatz | reflexive Verben • Modalverb sollte‑ | `docs/a2/kursbuch/lektion-08.md` + `.en.md` | جزئية (**sollte- موجودة وممتازة في درسها الصحيح**؛ reflexive Verben = 0) | قسم reflexive Verben (sich entspannen, sich verletzen, sich fühlen) + إحالة `/grammatik/reflexive-verben/` | لا |
| U9 | Große und kleine Dinge | Adjektive vor Nomen mit definitivem Artikel: Nom/Akk • Präposition aus | `docs/a2/kursbuch/lektion-09.md` + `.en.md` | غائبة من موضعها (التصريف الكامل موجود بالمستوى في درس 2 كمراجعة وفي درس 17 — ليس في درسه) | قسم مصغر: الصفة قبل الاسم مع الأداة المعرفة (Nom/Akk فقط، إحالة للدرس 17) + قسم aus المادي (eine Tasche aus Leder) | لا |
| U10 | Durch die Stadt | Präpositionen an … vorbei, gegenüber von, durch, über • indirekte Fragen mit ob | `docs/a2/kursbuch/lektion-10.md` + `.en.md` | غائبة من موضعها (ob في درس 11؛ حروف مسار المدينة = 0) | قسم an … vorbei / gegenüber von / durch / über (وصف الموقع) + قسم ob بإحالة لدرس 11 | لا |
| U11 | Informationen und Unterhaltung | Adjektive vor Nomen mit indefinitem Artikel: Nom/Akk | `docs/a2/kursbuch/lektion-11.md` + `.en.md` | غائبة في موضعها (مغطاة ضمن مراجعة درس 2 ودرس 17) | قسم مصغر: الصفة مع النكرة ein/eine/keine (Nom/Akk) + إحالة للدرس 17 | لا |
| U12 | In der Schule | Komposita (Nomen + Nomen) • Verben mit Präpositionen | `docs/a2/kursbuch/lektion-12.md` + `.en.md` | غائبة كلياً (كلاهما = 0 بالمستوى؛ الدرس يعلم وصف الصور) | قسم Komposita (das Schulzeugnis, der Elternabend) + قسم أفعال بحروف جر مثبتة (teilnehmen an, denken an) + إحالة `/grammatik/komposita/` و`/grammatik/verben-mit-praepositionen/` | لا |
| U13 | Selbstständig arbeiten | Relativsätze: Nominativ, Akkusativ | `docs/a2/kursbuch/lektion-13.md` + `.en.md` | غائبة في موضعها (= 0 بالمستوى إلا زر قواعد في درس 20) | قسم Relativsätze بالضمائر der/die/das وden/die/das (Ein Kollege, der Autos repariert…) + إحالة `/grammatik/relativsatze/` | لا |
| U14 | Zusammen wohnen | Präpositionen mit Dativ • Verben: werden | `docs/a2/kursbuch/lektion-14.md` + `.en.md` | غائبة كلياً (werden = 0؛ الدرس يعلم damit/um…zu — قاعدة منزاحة من U16) | قسم werden (aus/future/Passive تمهيد: Die Mülltonne wird geleert) + مراجعة مصغرة لحروف الجر مع Dativ (mit, nach, bei…) | لا |
| U15 | Mit dem Auto unterwegs | Sätze mit deshalb • Präpositionen mit Akkusativ | `docs/a2/kursbuch/lektion-15.md` + `.en.md` | غائبة كلياً (deshalb = 0 بالمستوى؛ الدرس يعلم Dieser/Diese — قاعدة منزاحة من U5) | قسم deshalb (نتيجة) + قسم حروف الجر بالأكوزاتيف (für, ohne, gegen, durch, um) | لا |
| U16 | Sport und Ernährung | Sätze mit trotzdem, damit • Verben: (sich) … lassen | `docs/a2/kursbuch/lektion-16.md` + `.en.md` | غائبة كلياً (trotzdem/lassen = 0؛ الدرس يعلم Imperativ وكتابة الوصفة) | قسم trotzdem/damit + قسم lassen ((sich) etwas schneiden lassen) + إحالة `/grammatik/das-verb-lassen/`؛ ملاحظة: damit موجودة أصلاً في درس 14 | لا |
| U17 | Geschäfte | Adjektive: Komparativ, Superlativ • Adjektive mit un‑ | `docs/a2/kursbuch/lektion-17.md` + `.en.md` | جزئية (Komparativ/Superlativ تُدرَّسان في درس 9 — منزاحتان؛ un‑ = 0 — ظهورها السابق كان false-positive لكلمة unbestimmter) | قسم Adjektive mit un‑ (unbillig, unfreundlich, unpünktlich) + قسم مصغر Superlativ قبل الاسم (der billigste Copyshop) + إحالة للدرس 9 | لا |
| U18 | Rund ums Geld | Verben mit Dativ und Akkusativ | `docs/a2/kursbuch/lektion-18.md` + `.en.md` | غائبة كلياً (= 0؛ الدرس يعلم التخمين Vermutungen) | قسم الأفعال بمفعولين (jemandem etwas erklären/geben/schicken/empfehlen) + إحالة `/grammatik/verben-mit-akkusativ-dativ/` | لا |
| U19 | Auf Reisen | Adjektive vor Nomen ohne Artikel: Nom/Akk | `docs/a2/kursbuch/lektion-19.md` + `.en.md` | غائبة كلياً (= 0؛ الدرس يعلم Perfekt — مستثناة) | قسم مصغر: الصفة بلا أداة (Gutes Wetter macht gute Laune) — دون تعديل شرح Perfekt القائم | لا |
| U20 | Erinnerungen und Wünsche | Wiederholung: Perfekt, Präteritum, Relativsätze | `docs/a2/kursbuch/lektion-20.md` + `.en.md` | جزئية (als-Nebensätze تُعلَّم — منزاحة من K1/K13 بـB1؛ Perfekt متوفر بدرس 19؛ Präteritum/Relativsätze غائبتان) | قسم مراجعة Präteritum (sein/haben + Modalverben بإحالة لدرس 10) + قسم Relativsatz واحد مركّب بإحالة `/grammatik/relativsatze/` | لا |

---

## الجدول 3 — المستوى B1 (20 وحدة)

| # | عنوان الوحدة بالكتاب | النقاط القواعدية الرسمية | درس الموقع (ar + en) | الحكم | ما يجب إضافته باختصار | تعارض جارٍ؟ |
|---|---|---|---|---|---|---|
| K1 | Beziehungen | zum + Verb als Nomen • temporale Nebensätze mit als und wenn | `docs/b1/kursbuch/lektion-01.md` + `.en.md` | غائبة من موضعها (als/wenn تُدرَّسان في درس 14؛ zum+Verb als Nomen = 0 بالمستوى) | قسم das + Verb als Nomen (das Schwimmen, das Lesen) + قسم مصغر als/wenn بإحالة لدرس 14 و`/grammatik/temporale-nebensaatze/` | لا |
| K2 | Auf der Arbeit | Infinitiv mit zu • nicht brauchen zu (nicht müssen) | `docs/b1/kursbuch/lektion-02.md` + `.en.md` | غائبة من موضعها (Infinitiv mit zu في درس 9 — منزاح؛ nicht brauchen zu = 0 بالمستوى) | قسم nicht brauchen zu = nicht müssen (Man braucht hier nicht zu warten) + إحالة Infinitiv-zu لدرس 9 | لا |
| K3 | Nachrichten aus aller Welt | Präpositionalpronomen da(r)+Präposition • Verben: Präteritum • Fragewörter mit Präpositionen • etwas/nichts + Adjektiv als Nomen | `docs/b1/kursbuch/lektion-03.md` + `.en.md` | غائبة كلياً (الأربع نقاط = 0) | قسم praepositionaladverbien (daran/darauf/darüber) + Fragewörter mit Präp (Worüber berichtet die Zeitung?) + etwas/nichts + Adj (nichts Neues) + إحالة `/grammatik/praepositionaladverbien/` | لا |
| K4 | Zusammenleben | Adjektive vor Nomen (def./indef.): Dativ • Reflexivpronomen im Akkusativ und Dativ | `docs/b1/kursbuch/lektion-04.md` + `.en.md` | غائبة كلياً (الدرس يعلم Konnektoren obwohl/trotzdem/deshalb/weil) | قسم الصفات في Dativ (mit einem guten Nachbarn) + قسم Reflexivpronomen Akk/Dat (ich freue mich / ich wasche mir die Hände) | لا |
| K5 | Klima und Umwelt | Nomen auf ‑heit, ‑keit, ‑ion • Futur I | `docs/b1/kursbuch/lektion-05.md` + `.en.md` | غائبة كلياً (-keit/-heit تظهر ككلمات مفردة عابرة لا كتكوين؛ Futur I زر قواعد في درس 10 فقط) | قسم Wortbildung ‑heit/‑keit/‑ion (die Gesundheit, die Möglichkeit, die Diskussion) + قسم Futur I (werden + Infinitiv) + إحالة `/grammatik/futur-i/` و`/grammatik/wortbildung/` | لا |
| K6 | Gut versichert! | Artikel und Nomen: Genitiv • innerhalb/außerhalb (temporal) • sondern | `docs/b1/kursbuch/lektion-06.md` + `.en.md` | جزئية (**Genitiv موجودة في درسها الصحيح** — أفضل تطابق في B1؛ النقطتان الأخريان = 0) | قسم innerhalb/außerhalb الزمنيتان (innerhalb von drei Tagen) + قسم sondern (nicht nur … sondern auch) + إحالة `/grammatik/hauptsaetze-verbinden/` | لا |
| K7 | Konsum | Adjektive im Superlativ vor Nomen • Nebensätze mit obwohl | `docs/b1/kursbuch/lektion-07.md` + `.en.md` | جزئية (Komparation موجودة في درسها؛ obwohl منزاحة إلى درس 4؛ Superlativ قبل الاسم غير مفصَّل) | قسم مصغر: صيغة التفضيل قبل الاسم (der günstigste Preis / am billigsten) + قسم obwohl بإحالة لدرس 4 | لا |
| K8 | Gesundheit | Passiv Präsens und Präteritum • Passiv Präsens mit Modalverben | `docs/b1/kursbuch/lektion-08.md` + `.en.md` | غائبة من موضعها (Passiv كله منقول إلى درس 2؛ الدرس يعلم dass/ob) | قسم Passiv مع Modalverben (Das Medikament muss eingenommen werden) + إحالة `/grammatik/passiv/` و`/grammatik/passiv-vergangenheit/` لدرس 2 | لا |
| K9 | Engagement | Wörter auf ‑los • Relativpronomen im Dativ | `docs/b1/kursbuch/lektion-09.md` + `.en.md` | غائبة كلياً (‑los = 0؛ denen = 0؛ الدرس يعلم Infinitiv mit zu المنزاح من K2) | قسم Wörter auf ‑los (arbeitslos, hilflos, sinnlos) + قسم ضمائر الوصول في Dativ (dem/denen: Die Leute, denen wir helfen…) | لا |
| K10 | Wünsche | Konjunktiv II: würde gern + Inf., wäre gern / hätte gern • höfliche Vorschläge/Ratschläge (können, müssen, sollen) | `docs/b1/kursbuch/lektion-10.md` + `.en.md` | جزئية (wenn+KII الوهمي موجودة — وهي رسمياً K13؛ صيغ الرغبة würde gern/wäre gern/hätte gern غائبة؛ الاقتراحات المهذبة في درس 19) | قسم الرغبات: würde gern / wäre gern / hätte gern (Ich wäre gern verliebt) + إحالة الاقتراحات المهذبة لدرس 19 | لا |
| K11 | Sprache und Kommunikation | Wörter auf ‑bar • Relativsätze mit Präpositionen | `docs/b1/kursbuch/lektion-11.md` + `.en.md` | غائبة كلياً (‑bar = 0؛ Rel mit Präp = 0؛ الدرس يعلم الأسئلة غير المباشرة) | قسم Wörter auf ‑bar (lernbar, machbar, essbar) + قسم Relativsätze mit Präpositionen (Die Sprache, über die wir sprechen…) + إحالة `/grammatik/relativsaetze-mit-praepositionen/` (صفحة موجودة لكنها يتيمة بالتنقل) | لا |
| K12 | Meine Bewerbung | temporale Nebensätze mit seitdem, während und bevor | `docs/b1/kursbuch/lektion-12.md` + `.en.md` | غائبة في موضعها (bevor/nachdem في درس 16؛ seitdem = 0 بالمستوى) | قسم seitdem/während/bevor في سياق السيرة الذاتية (Seitdem ich in Deutschland bin…) + إحالة لدرس 16 | لا |
| K13 | Aus dem Leben | irreale Bedingungssätze mit wenn • Präposition während • Diminutiva ‑chen/‑lein • (Perfekt mit sein — مستثناة) | `docs/b1/kursbuch/lektion-13.md` + `.en.md` | غائبة كلياً (irreale wenn في درس 10؛ während عابرة؛ Diminutiva = 0 بالمستوى) | قسم irreale Bedingungssätze بإحالة لدرس 10 + قسم während (Während des Studiums) + قسم Diminutiva (das Mädchen, Brüderchen) | لا |
| K14 | Digitale Welt | Infinitivsätze mit um … zu … • sowohl … als auch / weder … noch | `docs/b1/kursbuch/lektion-14.md` + `.en.md` | غائبة كلياً (الكل = 0؛ الدرس يعلم als-Nebensätze المنزاحة من K1) | قسم um … zu (Ich nutze die App, um Nachrichten zu prüfen) + قسم both/neither (sowohl … als auch / weder … noch) + إحالة `/grammatik/finalsaetze/` و`/grammatik/doppelkonnektoren/` | لا |
| K15 | Rund ums Wohnen | Relativsätze mit wo und was • N‑Deklination • falls • nachdem (Vorzeitigkeit) | `docs/b1/kursbuch/lektion-15.md` + `.en.md` | جزئية ضئيلة (nachdem موجودة لكن بأزمنة مبسطة بلا Plusquamperfekt؛ wo/was-rel وN-Dekl وfalls = 0) | قسم Rel wo/was (die Stadt, wo ich wohne / alles, was wichtig ist) + قسم N‑Deklination (der Mieter → den Mieter(n)) + قسم falls + إحالة `/grammatik/n-deklination/` | لا |
| K16 | Arbeit und Mobilität | Präpositionen innerhalb/außerhalb (lokal), wegen • nachdem (Plusquamperfekt) | `docs/b1/kursbuch/lektion-16.md` + `.en.md` | جزئية (nachdem موجودة لكن بلا Plusquamperfekt؛ wegen/innerhalb-lokal = 0) | قسم wegen + Genitiv (wegen des Streiks) + قسم nachdem مع Plusquamperfekt + إحالة `/grammatik/plusquamperfekt/` | لا |
| K17 | Politik und Gesellschaft | trotz + Genitiv • anstatt … zu • je … desto | `docs/b1/kursbuch/lektion-17.md` + `.en.md` | **مستثنى — يعاد كتابته الآن بمهمة موازية** (EU/AGG/trotz+Genitiv/je…desto/anstatt…zu داخلها) | لا شيء لهذه الموجة — التنسيق مع المهمة الموازية فقط | **نعم (مستثنى)** |
| K18 | Zusammenarbeit | Doppelkonjunktion zwar … aber • Komposita mit Fugen‑s • Infinitivsätze mit ohne … zu | `docs/b1/kursbuch/lektion-18.md` + `.en.md` | غائبة كلياً (الكل = 0؛ الدرس يعلم Partizipialattribute) | قسم zwar … aber (Er ist jung, aber erfahren → zwar jung, aber unerfahren) + قسم بدون … zu (Ohne Pause zu machen…) + قسم Fugen‑s (Lebenslauf, Arbeitsplatz) + إحالة `/grammatik/infinitiv-ohne-zu/` و`/grammatik/adversative-konnektoren/` | لا |
| K19 | Ämter und Behörden | entweder … oder / nicht nur … sondern auch • derselbe/dieselbe/dasselbe | `docs/b1/kursbuch/lektion-19.md` + `.en.md` | غائبة كلياً (الدرس يعلم Wünsche/Vorschläge المنزاحة من K10؛ nicht nur…sondern auch تظهر عابرة في نصوص القراءة بدروس 1/7/9 دون تدريس) | قسم doppelkonnektoren (Entweder … oder / Nicht nur … sondern auch) في سياق المتطلبات الرسمية + قسم derselbe/dieselbe/dasselbe + إحالة `/grammatik/doppelkonnektoren/` | لا |
| K20 | Veränderungen | irgendwo, irgendwann, irgendwie • Wiederholung: Verbposition | `docs/b1/kursbuch/lektion-20.md` + `.en.md` | غائبة كلياً (irgend‑ = 0 بالمستوى؛ الدرس يعلم indem — وهي ليست قاعدة أي وحدة رسمية في الكتاب!) | قسم عائلة irgend‑ + قسم مراجعة موقع الفعل (Position 2 / Nebensatz-Ende) + إحالة `/grammatik/wortstellung-erweitert/` | لا |

---

## الملخص الإحصائي (بعد التحقق المباشر بـgrep — لا اعتماد على تقرير 2026-08-22 وحده)

| المستوى | نقاط قواعدية رسمية | مستثناة من الموجة | غائبة/منزاحة عن موضعها فعلاً | موجودة كاملة في موضعها | صفوف بتعارض جارٍ |
|---|---|---|---|---|---|
| A1 | 56 نقطة / 20 وحدة | ~4 (Perfekt×4 مواضع) | ≈ 43 (77%) | وحدتان فقط (U1, U2) | 0 |
| A2 | 33 نقطة / 20 وحدة | 1 (Perfekt U1) | ≈ 30 (91%) | **صفر وحدات** (أقربها U8: sollte فقط) | 5 (U2–U6) |
| B1 | 50 نقطة / 20 وحدة | 3 (K17 كاملة) | ≈ 44 (88%) | **صفر وحدات** (أقربها K6: Genitiv فقط) | 1 (K17 — مستثنى أصلاً) |
| **المجموع** | **139 نقطة** | **8** | **≈ 117 (84%)** | **2 وحدة** | **6 صفوف** |

**أنماط الغياب الأشد (grep = صفر على مستوى الموقع كاملاً، وليس الدرس فقط):**
- `es gibt` (A1-U15) — صفر مواضع في كل الموقع
- `wollen` و`seit` كمواضيع (A1-U12) — صفر
- `ja/nein/doch`، `denn`، `Könnten/Würden`، `Ordinalzahlen`، `Nullartikel`، `mögen`، `Komposita` (A1) — صفر
- Quantoren alle/viele/einige/niemand، `wissen`، reflexive Verben، `stellen/legen`، `dass` في موضعها، `ob` في موضعها، Datum، `-ung`، `werden`، `deshalb`، `trotzdem`، `lassen`، D+A verbs، Adj-ohne-Artikel (A2) — صفر
- `nicht brauchen zu`، praepositionaladverbien da(r)، Reflexivpronomen Akk/Dat، `-los`، `-bar`، `seitdem`، Diminutiva، `um…zu`، `sowohl/weder`، `zwar`، `falls`، `derselbe`، عائلة `irgend-`، N-Deklination (B1) — صفر

---

## توصيات التقسيم على وكلاء كتابيين (9 وكلاء × ≤6 أزواج ar/en)

**قاعدة عامة لكل وكيل:** يضيف أقسام شروح فقط في نهاية الجزء القواعدي من الدرس (قبل قسم القواعد المرتبطة إن وجد)، بنفس أسلوب الدرس (جدول + أمثلة مترجمة + ملاحظة ذهبية)، يربط بصفحات `/grammatik/` المذكورة في عمود الإضافة، **لا يلمس** `data-answers` أو أي تمرين، ويشغّل `mkdocs build --verbose` بعد كل دفعة. الوكلاء الذين تلامس صفوفهم «تعارض جارٍ» يبدأون بغيرها ويُنفذون تلك الصفوف أخيراً بعد تحرر الملفات.

| الوكيل (اسم مقترح) | النطاق (أزواج ar+en) | عدد الأزواج | ملاحظات |
|---|---|---|---|
| `p1b-restorer-a1-nord` | A1 lektion-01 → lektion-06 | 6 | يشمل U7/U8 الغائبتين كلياً (Nullartikel، Komposita+können) |
| `p1b-restorer-a1-mitte` | A1 lektion-07 → lektion-12 | 6 | يشمل U12 الحرجة (wollen/seit = 0 بالمستوى) |
| `p1b-restorer-a1-sued` | A1 lektion-13 → lektion-18 | 6 | يشمل Präteritum war/hatte وes gibt وImperativ-Sie |
| `p1b-restorer-a1-end` | A1 lektion-19 → lektion-20 + A2 lektion-01 + A2 lektion-07 | 4 | خيط ربط عبر حدود المستوى؛ يشمل Quantoren وindirekte W-Fragen |
| `p1b-restorer-a2-kern` | A2 lektion-08 → lektion-12 | 5 | يشمل reflexive وRelativsätze وKomposita+Verben-mit-Präp |
| `p1b-restorer-a2-west` | A2 lektion-13 → lektion-17 | 5 | يشمل werden/deshalb/trotzdem/lassen/D+A |
| `p1b-restorer-a2-ost` | A2 lektion-18 → lektion-20 + **دفعة مؤجلة**: A2 lektion-02 → lektion-06 | 3 + 5 مؤجلة | الدفعة المؤجلة تُنفذ بعد تحرر ملفات التحويل التفاعلي فقط (تحقق `git status`) |
| `p1b-restorer-b1-nord` | B1 lektion-01 → lektion-06 | 6 | يشمل K3/K4/K5 الغائبة كلياً وGenitiv-Sonderfall في K6 |
| `p1b-restorer-b1-sued` | B1 lektion-07 → lektion-12 + lektion-14 → lektion-16 | 9 ← **يُقسم**: 07–12 (6) الآن، و13–16 تنتقل لوكيل عاشر أو دفعة تانية | تجاوز حد الـ6 — انظر البديل أدناه |

**بديل أنظف (يحافظ على ≤6 صراحة):** اجعل `p1b-restorer-b1-nord` يأخذ B1 01–05 (5 أزواج)، ووكيل جديد `p1b-restorer-b1-mitte` يأخذ B1 06–11 (6 أزواج)، و`p1b-restorer-b1-sued` يأخذ B1 12–16 (5 أزواج)، و`p1b-restorer-b1-end` يأخذ B1 18–20 + A2 18–20 (6 أزواج). المجموع حينها **10 وكلاء**؛ إذا كان 9 حدّاً صارماً فدمج `p1b-restorer-a2-ost` الدفعة المؤجلة في موجة لاحقة وأعطِ B1 18–20 لأي وكيل ينتهي مبكراً.

**ترتيب التنفيذ المقترح:** ابدأ بـ`a1-mitte` و`a2-kern` و`b1-nord` (أعلى كثافة غياب مطلق = 0)، وأجّل `a2-ost` (تعارض جارٍ)، وK17 خارج الجميع.

---

*أُعد هذا الجدول بقراءة مباشرة من فهارس الكتب في `book/*_Content.md` وتحقق grep ثنائي الاتجاه على كل درس موقع مقابل (ar+en). لم يُعدَّل أي ملف آخر.*
