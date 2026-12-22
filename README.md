# ⚡ استوديو جدولة مهام بايثون غير المتزامنة | Python Async Scheduler Studio

**المبرمج مرتضى / Programmer Mortada**

🔗 المعاينة الحية | Live preview: https://murtaza-omr.github.io/python-async-scheduler-studio/
📦 المستودع | Repository: https://github.com/Murtaza-omr/python-async-scheduler-studio
🏠 منصة المبرمج مرتضى | Mortada Platform: https://murtaza-omr.github.io/

## العربية

استوديو حقيقي لضبط تزامن بايثون `asyncio` — من أدوات هندسة الأداء المنتشرة في أمريكا وأوروبا ونادرة بالعربي في الشرق الأوسط. التنفيذ حقيقي بالكامل: المهام تعمل على جهازك بمؤقّتات فعلية، والزمن يُقاس بـ `performance.now()`، ولا توجد أي أرقام وهمية.

### الميزات
- **تنفيذ غير متزامن حقيقي**: حدّ تزامن Semaphore (1–10)، أولويات (عالية/عادية/منخفضة)، مهلة Timeout تلغي المهمة فعلياً، إعادة محاولة مع Backoff متضاعف، وزر ⚡ يجعل المحاولة الأولى تفشل عمداً لاختبار الإعادة.
- **لوحة تحكم حية بارزة**: 10 مؤشرات محسوبة من التشغيل الفعلي (اكتملت/تعمل/بالطابور/فشلت، الزمن المنقضي، التسريع مقابل التسلسلي، متوسط الانتظار، الإنتاجية، استغلال التزامن) + عدّاد اكتمال دائري.
- **مخطط Gantt حقيقي**: انتظار مخطط + تنفيذ ملوّن لكل مهمة بأزمنة مقاسة، ومنحنى التزامن الفعلي يُقاس كل 100ms.
- **توليد كود بايثون حقيقي**: كود `asyncio` كامل يتولّد حياً من مهامك وإعداداتك (Semaphore + `wait_for` + إعادة محاولة + ملخص مقاس) — انسخه أو نزّله `.py` وشغّله.
- **4 سيناريوهات جاهزة**: جلب API متوازٍ، معالجة صور، دفعة ETL، تسلسلي للمقارنة. تصدير/استيراد JSON متوافق مع سكربت بايثون.
- ثنائي اللغة عربي RTL / إنجليزي LTR، مساعد **صابونة AI** 🔴 يجيب عن المشروع وأرقام لوحتك الحالية محلياً والأسئلة العامة من موقع صابونة، بلا أي مفتاح API.

### طريقة الاستخدام
1. افتح رابط المعاينة واختر سيناريو جاهزاً أو عدّل المهام (الاسم، المدة بالمللي ثانية، الأولوية، ⚡ للفشل الأول).
2. اضبط التزامن والمهلة وإعادة المحاولة والـBackoff من الإعدادات.
3. اضغط «▶ تشغيل المهام» وراقب اللوحة والـGantt ومنحنى التزامن أثناء التنفيذ الفعلي؛ «■ إيقاف» يلغي التشغيل.
4. قارن التسريع: جرّب التزامن 1 ثم 3 ثم 8 على نفس المهام.
5. نزّل كود بايثون المولّد وشغّله: `python3 async_scheduler.py` (بايثون 3.8+، بلا مكتبات خارجية).
6. أو شغّل السكربت المرفق مباشرة: `python3 async_scheduler.py --concurrency 5 --timeout 1.2 --retries 2`، أو بمهامك المصدرة: `python3 async_scheduler.py --tasks async-tasks.json`.

## English

A real studio for tuning Python `asyncio` concurrency — performance-engineering tooling common in the US/EU and rare in Arabic in the Middle East. Execution is fully real: tasks run on your device with actual timers, time is measured with `performance.now()`, and there are no fake numbers.

### Features
- **Real async execution**: Semaphore concurrency limit (1–10), priorities (high/normal/low), a timeout that really cancels the task, retries with doubling backoff, and a ⚡ toggle that makes the first attempt fail on purpose to test retries.
- **Prominent live dashboard**: 10 indicators computed from the actual run (done/running/queued/failed, elapsed, speedup vs sequential, average wait, throughput, concurrency utilization) + a circular completion gauge.
- **Real Gantt chart**: striped wait + colored execution per task with measured times, plus an actual-concurrency curve sampled every 100ms.
- **Real Python code generation**: complete `asyncio` code generated live from your tasks and settings (Semaphore + `wait_for` + retries + measured summary) — copy it or download the `.py` and run it.
- **4 ready presets**: parallel API fetch, image pipeline, ETL batch, sequential baseline. JSON export/import compatible with the Python script.
- Fully bilingual Arabic RTL / English LTR, with the **Sabouna AI** 🔴 assistant answering project and live-dashboard questions locally and general questions from the Sabouna site, with no API key.

### How to use
1. Open the live preview, pick a preset or edit the tasks (name, duration in ms, priority, ⚡ for first-attempt failure).
2. Set concurrency, timeout, retries and backoff in the settings.
3. Press “▶ Run tasks” and watch the dashboard, Gantt and concurrency curve during real execution; “■ Stop” cancels the run.
4. Compare speedup: try concurrency 1, then 3, then 8 on the same tasks.
5. Download the generated Python code and run it: `python3 async_scheduler.py` (Python 3.8+, no external libraries).
6. Or run the bundled script directly: `python3 async_scheduler.py --concurrency 5 --timeout 1.2 --retries 2`, or with your exported tasks: `python3 async_scheduler.py --tasks async-tasks.json`.

## التواصل | Contact
- Instagram: [@hd34](https://instagram.com/hd34)
- Phone / WhatsApp: [+17633422732](tel:+17633422732) · [+447576061496](tel:+447576061496)

**المبرمج مرتضى / Programmer Mortada** — مشروع حقيقي من برنامج 10 مشاريع يومياً: أمن سيبراني، بايثون، طائرات مسيّرة، ذكاء اصطناعي، هندسة كمبيوتر.
