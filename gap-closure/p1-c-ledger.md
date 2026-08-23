# دفتر تصعيدات جولة P0-A الثانية (وقود P1-C / P1-D)

> **المصدر:** تقارير وكلاء الجولة الثانية (2026-08-22). كل بند خارج نطاق إصلاح data-answers عمداً.
> **الاستخدام:** عند بوابة P0 يُدمج هذا الدفتر في أوصاف مهام P1-C/P1-D داخل tasks.json (أو مهام جديدة إن لزم).
> **الحالة:** ⬜ غير معالج | ✅ عولج لاحقاً

## من وكيل الدفعة 1 (G1 — dativ/prapositionen/lokale/satzbau/frage-nach)
- ⬜ روابط grammatik مقطوعة: konjunktionen، relativsaetze، relativpronomen → `p1-c-links`
- ⬜ عنوان percent-encoded مشوه: `hauptsaetze-verbinden.md:56` → `p1-c-garbled`
- ⬜ نصوص حلول مطبوعة قديمة تحت تمارين مصلحة (تناقض مع الحقول التفاعلية) → `p1-c-translations`
- ⬜ أسطر تعليمات ✏️ مكررة → `p1-c-garbled`
- ⬜ جملة ناقصة «zu» في finalsaetze → `p1-c-garbled`
- ⬜ نص مشوه «ين صفة» في partizip-1-als-adjektiv → `p1-c-garbled`

## من وكيل الدفعة 2 (G2 — perfekt/partizip/superlativ/komposita/genusregeln/n-deklination)
- ✅ مسافة ضيقة U+202F في genusregeln.md منعت Edit — عولجت بسكربت Python أثناء الموجة نفسها

## من وكيل الدفعة 5 (G5 — adjektive-als-nomen/lassen/werden/futur-i/passiv/praepositionaladverbien)
- ⬜ عنوان `passiv-vergangenheit.md:1` يقول «المبني للمستقبل» والموضوع مبني الماضي + نصوص عربية مشوهة بالملف → `p1-c-levels-title`/`p1-c-garbled`
- ⬜ تسميات مشوهة داخل أسئلة `funktionen-von-werden.md` («الموسمة»، «الجملة بالمبين») — أبقيتها حرفياً → `p1-c-garbled`
- ⬜ `praepositionaladverbien.en.md`: بلا رابط عودة لفهرس القواعد + جدول قاعدتها بلا معنى (da(r)+darauf…) → `p1-c-links`/محتوى
- ⬜ تلميحات الأقواس في lassen/werden تفصح عن اسم التركيب المطلوب (بالنسختين — تصميم سابق) → قرار محتوى
- ⬜ تعليمة «Write only one word» أعلى تمارين futur-i التحويلية بينما إجاباتها جمل كاملة (العرف السابق يقبل الجمل) → قرار محتوى

## من وكيل الدفعة 7 (G4 — adverbien/artikel/doppelkonnektoren/kausal/temporale/wortstellung)
- ⬜ **W01 ×16** في `adverbien(.en).md` L146: تمرين text إجاباته أحرف مفردة T/L/M (نمط choice منزلق — يعمل لكنه مضلل البنية) → مرشح تحويل choice
- ⬜ تمرينا richtig/falsch بخلايا أسئلة فارغة تماماً: `kausal-konzessivsatze(.en).md` آخر تمرين + `wortstellung-erweitert(.en).md` — البنية سليمة لكن لا محتوى تعليمي (يحتاج تأليف جمل) → محتوى جديد صغير
- ⬜ kausal تمريزان 2-3 بعنوان «ترجم الجملة» والأسطر ألمانية أصلاً بلا تلميح → غموض يستحق مراجعة محتوى
- ⬜ wortstellung تمرين Satzklammer الأول: الإجابات المتوقعة بأقواس حرفية `[muss]` لا يمكن تخمينها → قرار محتوى
- ⬜ `temporale-nebensaatze.md` L58 عنوان URL-encoded مشوه (`%D9%85…`) + L25 سطر جدول wenn مكسور البنية → `p1-c-garbled`
- ⬜ `doppelkonnektoren.en.md` L56/L58 تعليمة ✏️ مكررة مرتين → `p1-c-garbled`
- ⬜ **صفحة `artikel-interrogativ-demonstrativ` بلا نسخة `.en.md` أصلاً** (كسر قاعدة ثنائية اللغة) → مهمة جديدة مقترحة (P1-C أو P2-B)

## من وكيل a1/ub L09–L14
- ⬜ `lektion-10.md` ~L219 و`lektion-10.en.md` ~L204: بقايا `</div> |` بأنبوب زائد داخل جدول تمرين المحادثة → تنظيف تحريري
- ⬜ `lektion-10.md` تمرين 2: جدول تصريف fahren ثابت مكرر فوق div التمرين (عربية فقط، غير متقابل) → تنسيق
- ⬜ W02 ×6 (عناوين H2 داخل div) في l10/l14 بالنسختين — **نمط معتمد بالموقع**، تسجيل فقط

## من وكيل a1/ub L15–L20
- ⬜ **مفاتيح نصية جزئية صعبة التحقيق:** lektion-19 Ex4 وEx8 (بالنسختين) مفاتيحها شظايا («Wo»، «fliegen»، «mit dem Zug») — مستخدم يكتب جملة كاملة صحيحة يُحسب خطأ. تعبر المدقق (ليست أكواد E) → مراجعة محتوى/تحويل choice
- ⬜ **فجوة تكافؤ:** `lektion-16.en.md` التمرين 6 بلا div تفاعلي (جدول حلول مطبوع فقط) بينما العربي تفاعلي → تكافؤ ثنائي اللغة
- ⬜ div حوار بلا عنوان بين Ex4 وEx6 في lektion-18 (النسختان)، جدولها سليم 8/8 → عناوين W-class
- ⬜ `lektion-15.md`: لا يوجد عنوان «التمرين 4» قبل div الترتيب → عناوين
- ⬜ تجميلي: رؤوس أعمدة أ|ب|ج عربية في lektion-20 Ex4 العربي بينما قيم radio فعلياً A/B/C — الوظيفة سليمة → تجميلي

## بقايا P0-C اكتشفها المنسق عند البوابة وعولجت يدوياً (2026-08-22)
- ✅ «فيرkäuferin» كانت ما زالت في `docs/a1/kursbuch/lektion-16.md:179` (وصف المهمة قال a1/ub — الخطأ الفعلي في kursbuch فلم يمسه وكيل التنظيف) → أصبحت **die Verkäuferin**
- ✅ `docs/a1/ubungsbuch/lektion-19.md:101`: جملة ألمانية تنتهي بعلامة «؟» عربية (`Bahnhof؟`) → أصبحت `?` (بقية مواضع ؟ في الأسطر 114/116/177 داخل أقواس ترجمة عربية — سليمة)


## من تقارير موجة P1 الأولى (2026-08-22 مساءً)
- ⬜ **من P1-A (K17):** التراكيب الجديدة الثلاث (trotz+Genitiv / je…desto / anstatt…zu) **بلا تمارين مختبرة** — التمارين المحمية تغطي مفردات الديمقراطية فقط؛ إضافتها كانت ستخترق حظر تعديل divs → مرشح: تمارين ضمن صفحة je-desto في P2-B أو مهمة مستقلة
- ⬜ **من P1-F1:** عيب UX قائم سلفاً في نمط match بعمودين في `a2/kursbuch/lektion-01(.en)` — JS يخفي نصوص الخيارات بعد التحميل؛ الحل النمطي عمود فارغ ثالث (طبّقه F1 على تحويلاته كلها) → مرشح إصلاح تالٍ
- 📝 تصحيح معلومة تكليف: `a2/ubungsbuch/lektion-01` **بلا أي divs**؛ النموذج المرجعي الصحيح `a2/kursbuch/lektion-01` (3 divs). وصل التكليف لـP1-F2 بالخطأ نفسه — غير مؤثر على النتيجة
- 🔧 ملاحظة تشغيلية: بناء mkdocs متوازٍ من وكلاء متزامنين قد يفشل PermissionError مؤقتاً على `site/*` (قفل ملفات Windows) — إعادة المحاولة تكفي؛ ليس عيب محتوى

### من وكيل P1-D (أخطاء طباعية في b1/ub — نطاق p1-c-garbled)
- ⬜ `lektion-09.md`: حل التمرين 4 «الضيوف دائماً **ممtniون**» (خلط لاتيني/عربي) + تعليمة التمرين 2 «التصريف **المبسوط**» (طباعية)
- ⬜ IPA ينتهي بحرف عربي «ت»: `[ˈdaŋkbaʁت]` في l09، ونمط الـت يتكرر في l08 وl10
- ⬜ `lektion-10.md` تمرين 3 الصف الرابع يستخدم «d.» اللاتينية بينما بقية الصفوف «أ. ب. ج.» — عدم اتساق
- ✅ **حسم بند W02 القديم** («W02 ×6 نمط معتمد بالموقع، تسجيل فقط»): تبين أنها إنذارات خاطئة بنيوية — المدقق كان يعلّم العناوين داخل div دون فحص markdown="1"، وHTML المولد يثبت ظهورها h2 سليمة. أصلح المنسق الاستدلال في validate_exercises.py (2026-08-22) فانخفض ضجيج التحذيرات على كامل الشجرة مع بقاء صفر أخطاء E

### من وكيل P1-F2 (a2 kb05-06 + ub01-03 — 2026-08-22)
- ✅ رابط `/grammatik/wechselpraepositionen/` المقطوع في نسختي `a2/kursbuch/lektion-06:178` — **أصلحه المنسق فوراً** إلى `wechselprapositionen` (الاسم الفعلي للملف بلا 'e')؛ المدقق الآن 0 تحذيرات على الملفين
- ⬜ مفاتيح حلول مطبوعة شاذة تحت divs المحولة حديثاً: UB01 شرطات «—» بلا قيم + UB03 الإنجليزية مفاتيحها جمل إنجليزية تحت تمارين أُعيدت فيها الجمل الألمانية → يتبعها p1-c-translations أو متابعة لاحقة (خارج brief P1-C الحالي — عالجها بعد عودته)
- ⬜ `a2/ubungsbuch/lektion-03.md` مفتاح حل مطبوع بالسيريلية «укажи» + تناقض: المفتاح رقم 2 «höre Musik» بينما القاعدة والتمرين يقبلان «höre» فقط → p1-c-translations
- ⬜ قرار محتوى: `a2/kursbuch/lektion-06` تمرين 1 بند 3 «zu den Bahnhof» غير سليمة نحوياً (الصواب zum) — أبقاها الوكيل حرفياً وأضاف بديل «zu|in» في data-answers؛ تحتاج تصحيح نص الدرس نفسه لاحقاً

### من أسطول P1-B العشري (تقارير 2026-08-22 مساءً — دفعة a2g1/a2g4/b1g2)
- ⬜ `b1/kursbuch/lektion-07.md` ~سطر95: خلط عربي داخل مثال ألماني «Dieser Laden ist **der billigste** في المدينة.» (الإنجليزية سليمة) → p1-c-garbled
- ⬜ `b1/kursbuch/lektion-07` ar/en: حل التمرين 1 يذكر حرفاً مختلفاً بين النسختين لنفس data-answers (ترتيب الخيارات مختلف) → p1-c-translations
- ⬜ `b1/kursbuch/lektion-08.md`: IPA مخلوط بحروف عربية `[ɡəˈzʊnthaɪ̯ت]` + «الدواء (الustad)» → p1-c-garbled (يعمق بند IPA من P1-D)
- ⬜ `b1/kursbuch/lektion-09.md`: بقايا ترجمة آلية خارج المنطقة التي أصلحها الوكيل («التصريف المبسوط»، «أفعال ال obligation»، «ممtnاً») → p1-c-garbled
- ⬜ `b1/kursbuch/lektion-10.md` سطر78: `/forms تختلف` (شرطة زائدة) وسطر156 خليط «أ. ب. ج. d.» → p1-c-garbled (يتقاطع مع بند d. من P1-D)
- 📝 `b1/kursbuch/lektion-06` en vs ar: ترتيب خيارات match مختلف عمداً بين النسختين (data-answers مختلفة تبعاً لذلك) — مقصود لكنه مربك للمقارنة؛ قرار محتوى لا خطأ
- ✅ **أصلحه وكيل b1g2 أثناء جولته:** مفتاح حل مطبوع متناقض في `b1/kursbuch/lektion-11` (كان «1. A — was» بينما data-answers تقول B-wie) بالنسختين + رابط konjunktionen→hauptsaetze-verbinden المقطوع في «القواعد المرتبطة» — موثقة أعلاه في notes المهمة
- ⬜ `a2/kursbuch/lektion-05` النسختان: قسم «🎬 فيديو الدرس» فارغ بلا رابط → وقود P1-E
- ⬜ `a2/kursbuch/lektion-05.md` ~سطر137: علامة استفهام عربية «؟» داخل جملة ألمانية في حوار → نمط ؟ المعروف
- ⬜ صفحة قاعدة `relativsaetze-mit-praepositionen` يتيمة في mkdocs.yml (رابطها في المحتوى الجديد يعمل ويجتاز L01) → قرار nav عند بوابة P1

### من تقرير P1-C النهائي (2026-08-22 ليلًا)
- ⬜ **روابط مقطوعة تحتاج قراراً (إنشاء صفحة في P2-B أو إعادة توجيه):** `/grammatik/akusativ/` في b1/kb03 بالنسختين + `/grammatik/als-wenn/` في b1/kb14 بالنسختين
- ⬜ **تحذيرات ×6 في كل صفحة يتيمة** (adversative-konnektoren، konjunktiv-1، konsekutivsaetze، passiv-ersatzformen، relativsaetze-mit-praepositionen — بالنسختين) — تحتاج triage عند إدخالها nav في P2
- ✅ **konditionalsaetze(.en).md:98** — أصلحه المنسق مباشرة بعد تقرير P1-C: أضيف `data-type="choice"` (كان الاكتشاف خارج نطاق الوكيل الذي يمنع تعديل div قائم)؛ اختفت 5×W01 وبقي W03 (الفيديو) لمهمة p1-e-cond-video
- 📝 temporalkonnektoren/temporal-konnektoren في b1/kb15/16 — مؤجلة رسمياً لـP2-B (قرار معتمد، الوكيل أمرر بالترك)
- 📝 خلايا فارغة بتمرين richtig/falsch في wortstellung-erweitert (L284-288 عربي، L283-287 إنجليزي) — لا تُخترع جمل؛ تحتاج تأليف محتوى لاحق
- 📝 جدول praepositionaladverbien بلا معنى — قرار عدم إعادة التأليف الآن؛ مسجل

### من تحقق بوابة ما بين الموجات (2026-08-23 فجراً)
- 🔧 **b1/kb13:229+231+233 بالنسختين — 3 روابط تهجئة ميكانيكية (الصفحات موجودة بصيغ أخرى):** `praeteritum-haben-sein→prateritum`، `modalverben-praetatium→prateritum-modalverben` (ترتيب معكوس)، `reflexivverben→reflexive-verben`. ⏸️ مؤجل لانتهاء videos-3 (kb13 في نطاقه الآن)
- ✅ **نُفذت يدوياً 2026-08-23 (مدقق 0E/0W بعدها):** kb03:190 `akusativ→akkusativ` ×2 (تغيير href فقط) | kb05:193-194 `partizipien→partizip-1-als-adjektiv` و`adjektive→adjektivdeklination` ×2 (تغيير href فقط — النصوص كانت تصف الصفحات البديلة بدقة) | konditionalsaetze.md: سطر3 Konditionalsätze، سطر60 «الأفعال الشاذة المهمة عن ظهر قلب (wäre, hätte, käme)»، سطر89 «سنبقى في المتحف»

### من تقرير QA عينة P1-B (2026-08-22 ليلًا — 12 ملفاً، الحكم: الموجة سليمة بجودة عالية)
- 🔄 **حملة تصحيح مصغرة** أُطلق لها وكيل content-fixer (2026-08-22): روابط b1/kb04 (konnektoren→hauptsaetze-verbinden، nebensatz→nebesatze)، zu=a2/kb09:195، اله الشارد a2/kb09:130، توحيد Tafel + obligation + IPA مكسور في b1/kb09، mit einem Wörterbuch + [laʊت] في b1/kb11 بالنسختين، تلقّق→تليق + خلية نطق مشروحة في a1/kb16
- ⏸️ **مؤجل لحين انتهاء b1g3 (ملف محجوز):** b1/kb16:123 بالنسختين رابط `/grammatik/temporal-konnektoren/` — قراره أصلاً مؤجل لـP2-B (إنشاء الصفحة)
- ⬜ **جرد الروابط المقطوعة في B1 (تحقق Glob كامل 2026-08-22):**
  - 🔧 **إصلاح تهجئة ميكانيكي — الصفحة موجودة:** `akusativ→akkusativ` في b1/kb03:190 بالنسختين (الصفحة docs/grammatik/akkusativ.md موجودة!) — مؤجل لانتهاء curator-1 (kb03 في نطاقه)
  - 🔧 **إصلاح إعادة توجيه مباشر — الصفحات البديلة موجودة (كلها kb05:193-194، ضمن نطاق curator-1):** `partizipien→partizip-perfekt` و`partizip-1-als-adjektiv` (زرّان يغطيها معاً)، `adjektive→adjektivdeklination`
  - ⏸️ **قرار P2-B إنشاء أو توجيه (بلا صفحة مناسبة حالياً):** `als-wenn` في kb14:189+ub14:124 بالنسختين (×4 مواضع)، `partizipialattribute` في kb18:178، `wuensche-vorschlaege` في kb19:161 (مرشح للتوجيه إلى konjunktiv-2 الموجودة)، `nebensatz-indem` في kb20:161 (لا توجد أي صفحة indem)، `temporal-konnektoren` في kb16:123 (مؤجل أصلاً لانتهاء b1g3)
  - 🔄 **خارج القائمة (يعالجه الوكيل المصغر الآن):** konnektoren→hauptsaetze-verbinden وnebensatz→nebensatze في kb04
- ⬜ **تصحيحات مصغرة في konditionalsaetze.md (مؤجلة لانتهاء curator-1 — الملف في نطاقه):** سطر 3 «KONDitionalsätze» تهجئة غريبة، سطر 60 «الأشهر المهمة» → «الأفعال الشاذة المهمة»، سطر 89 «سيبقى في المتحف» → «سنبقى في المتحف» (خطأ فاعل: wir)
- ⬜ ملاحظة أسلوبية معتمدة بالنسختين: "Der Text ist schwer, aber mit einem Wörterbuch gut lesbar." (الأداة ناقصة كانت) — ضمن الحملة المصغرة
- ✅ **تحقق الروابط داخل العينة:** كل روابط /grammatik/ في الأقسام المضافة الستة تشير لملفات موجودة — صفر مقطوع داخل الإضافات نفسها

### من بلاغ المستخدم الميداني + إصلاح video-switcher.js (2026-08-23)
- ✅ **بلاغ المستخدم:** دروس B1 1–10 عرضت فيديوهات A1 على السيرفر المحلي — التشخيص المؤكد: `video-switcher.js` في صفحات الدروس يطلب `/videos.json` بمفتاح مشتق من URL، و`getLessonKey()` لم يكن يميز B1 فولّد `'lektion-XX'` ذاته مثل A1 → درس B1 ورث فيديو A1. كما أن JS كان يتجاهل `data-video-id` في صفحات الدروس (يقرؤها على /grammatik/ فقط)
- ✅ **الإصلاح (js-developer، أقل تعديل):** (1) DOM-first في `init()`: أي `.video-container[data-video-id]` في صفحات الدروس يُضمَّن مباشرة، بحماية من حلقة MutationObserver (`container.querySelector('iframe')`)؛ (2) `getLessonKey()` يعيد `b1-lektion-XX`. node --check ✅
- ✅ **فحص الانحدار:** A1 kb01 div مطابق لvideos.json (`CPa4pXBlB4w`)؛ A1 kb12 en مطابق (`lvYIxKye_7s`)، ar الـdiv (`DJDhM28AlAo`) أحدث من videos.json (`38E_4EL5HKE` — JSON من 2026-07-08) → أولوية المصدر الأحدث، مراجعة خفيفة عند V؛ بقية A1/A2 (بلا divs) fallback سليم
- ✅ **mkdocs build** exit 0 (~34s)؛ HTML المبنية تؤكد divs B1 (kb01: `VNH6kO3AbQQ`) وgrammatik (`OE-qk_nBLU4`). ⚠️ درس منهجي: قراءة site/ متوازية مع build أعطت نتائج فارغة زائفة — لا تُفحص مخرجات البناء أثناء تشغيله
- ✅ **kb13 الثلاثي نُفذ** (بعد تحرره من حجز videos-3): praeteritum-haben-sein→prateritum، modalverben-praeteritum→prateritum-modalverben (الدفتر كان يسجله خطأً praetatium)، reflexivverben→reflexive-verben — بالنسختين، مدقق 0E/0W بعدها

### بوابة P1/P2-A — اكتملت الموجة والبوابة الصارمة تمرّ (2026-08-23)
- ✅ **P2-A Magazin مكتملة 6/6 وكلاء:** آخر وكيلين (writer-1: a1/magazin-01..05، writer-5: b1/magazin-01..05) سلّما 20 ملفاً؛ التحقق الثلاثي لكل دفعة: مدقق 0E/0W exit0 + وجود الملفات + روابط مطابقة تغطي الوحدات 1–10 بلا تكرار
- ✅ **nav محدّث مركزياً:** أقسام Magazin الثلاثة (10 مدخلات × 3 مستويات = 30 صفحة ×لغتين) + ترجمات عربية كاملة للعناوين الـ30 + «Magazin: المجلة/Magazine» — mkdocs.yml فقط بين الموجات وفق القاعدة
- ✅ **triage اليتائم الخمس:** كلها محتوى كامل ثنائي اللغة (137–209 سطراً) → سُجلت في الأقسام المنطقية: adversative-konnektoren + konsekutivsaetze + relativsaetze-mit-praepositionen → قسم 9 (Verben 3)، konjunktiv-1 → بجانب Konjunktiv 2 في قسم 11، passiv-ersatzformen → بعد Passiv (Vergangenheit) في قسم 11. **صفر يتائم الآن**
- 🎯 **`mkdocs build --strict` يمر بصفر تحذيرات/أخطاء (exit 0)** — أول بناء صارم نظيف كامل للمشروع؛ 60 صفحة magazin HTML تولّدت (30 عربي + 30 إنجليزي)
- ✅ **المدقق الشامل:** 487 ملفاً، **صفر أخطاء**، 106 تحذيرات غير قاتلة مصنفة: W01×72 (حرف مفرد A/B في text — مراجعة يدوية عند V)، L01×24، W03×10 (data-video-id فارغ بالنسختين للصفحات الخمس المسجلة حديثاً — بند P1-E متبقٍ لهنّ)
- 📝 ملاحظة تنظيف: ملف غريب باسم `-` في الجذر (تقرير JSON أثر جانبي لإعادة توجيه خاطئة سابقة) — لم يُحذف ولم يُضف للcommit، يحتاج قرار المستخدم

## بنود P1-C الأصلية (من الخطة — للتذكير)
تناقضات المستويات (negationswoerter/lokale-adverbien/futur-i→B1، partikeln→A2)، روابط a1/ub l18:204→index وl19 ذاتية، ترجمات خاطئة (Tafel/Guten Tag/Küchenzeile/Lebenslauf/was-wie)، جمل مشوهة ×4، تناقض حلول a2/ub المطبوعة، قرار temporal-konnektoren.
