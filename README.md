# 🇩🇪 تعلّم الألمانية | Learn German

منصة مجانية ومفتوحة المصدر لتعلّم اللغة الألمانية من المستوى A1 حتى B1 — بالعربية والإنجليزية.

A free, open-source platform for learning German from A1 to B1 — in Arabic and English.

🌐 **الموقع الحي / Live site:** [study-german.pages.dev](https://study-german.pages.dev)

---

## ✨ ماذا تجد هنا؟ / What's inside?

| | العربية | English |
|---|---------|---------|
| 📚 **كتاب الدروس** | 60 درساً (Kursbuch) من A1 حتى B1 مع دفتر تمارين تفاعلي ومجلة قراءة واختبارات دورية لكل مستوى | 60 coursebook lessons (A1–B1) with an interactive exercise book, a reading magazine, and periodic tests per level |
| 🧩 **القواعد** | 98 موضوعاً في القواعد — شرح مبسط بأمثلة وتمارين تصحّح إجابتك لحظة حلّها | 98 grammar topics — simple explanations with examples and self-correcting exercises |
| 🧪 **فحص المستوى** | نظام تقييم ذكي: 90 سؤالاً من بنك 274 سؤالاً تفحص مستواك وترسم خريطة نقاط ضعفك ثم تسلمك روابط الدروس التي تغلق كل فجوة | A smart assessment system: 90 questions drawn from a bank of 274 map your weak points and hand you links to the exact lessons that close each gap |
| 🗓️ **خطط دراسية** | ثلاث خطط: Smart · Intensive · Turbo — مهما كان وقتك هناك خطة تناسبه | Three study plans: Smart · Intensive · Turbo — whatever your schedule |
| 🎬 **فيديوهان لكل درس** | مدرّب عربي يشرح بالعربية + مدرّب إنجليزي يشرح بالإنجليزية، ويتبدلان تلقائياً مع لغة الموقع | Every lesson has two videos — an Arabic-speaking and an English-speaking instructor — switching automatically with the site language |

---

## 🛠️ التقنيات / Tech stack

- [MkDocs](https://www.mkdocs.org/) 1.6.1 + [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) 9.7.6
- [mkdocs-static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/) 1.3.1 (ثنائية اللغة بنمط اللاحقة / suffix-based bilingual structure)
- تمارين تفاعلية بجافاسكربت خالص (بدون أُطر) / Interactive exercises in vanilla JavaScript
- النشر / Deployment: [Cloudflare Pages](https://pages.cloudflare.com/)

## 🚀 التطوير محلياً / Local development

```bash
git clone https://github.com/1cosmicacademy-code/study.git
cd study
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt   # على ويندوز / on Windows
.venv/Scripts/mkdocs serve                       # المعاينة على http://localhost:8000
```

للتعديل والمواصفات وطريقة النشر الكاملة راجع: **[DEVELOPMENT.md](DEVELOPMENT.md)**

For editing guidelines, specs, and full deployment instructions see **[DEVELOPMENT.md](DEVELOPMENT.md)**.

---

## 📄 الترخيص / License

هذا المشروع مرخّص بموجب رخصة [MIT](LICENSE) — يمكنك استخدام الكود والمحتوى وتعديله وإعادة نشره بحرية، حتى لأغراض تجارية، مع الإبقاء على إشعار الحقوق. (فيديوهات الدروس المدمجة ملك قنوات أصحابها على يوتيوب ولا تغطيها الرخصة.)

This project is licensed under the [MIT License](LICENSE) — free to use, modify, and redistribute, even commercially, provided the copyright notice is retained. (Embedded lesson videos belong to their respective YouTube channels and are not covered by the license.)

---

## 📮 تواصل / Contact

📧 [1Cosmicacademy@gmail.com](mailto:1Cosmicacademy@gmail.com)
