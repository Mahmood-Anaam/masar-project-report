# توثيق المراجع المستخدمة في التقرير والتحقق منها

**المشروع:** نظام دعم قرار لاستمرارية الأعمال وترتيب أولويات استعادة الخدمات الحرجة (مسار / TDRP)  
**الغرض:** لكل مرجع في قائمة المراجع: أين ذُكر في التقرير، وماذا قيل بالتحديد، وما الذي في المرجع نفسه (القسم/الصفحة) الذي يبرّر هذا الذكر، مع الحكم على مدى الدعم.  
**آخر تحديث:** 30 نوفمبر 2026 (بعد حذف الأجزاء التي أشارت إليها غرام: عدد المراجع الآن 25).

## 1. كيف جرى التحقق

- المراجع الثلاثة الحكومية العربية موجودة محليًا في المجلد `docs/sources/` وقرأتُها مباشرة (نصًّا وصورًا للصفحات، لأن النص المستخرج من الـ PDF مشوَّه في الإطار الوطني).
- باقي المراجع **لم أتمكن من تنزيلها إلى المجلد**، لأن بيئة العمل تحجب الاتصال المباشر بمواقع الناشرين (NIST وSpringer وMDPI وIEEE وDOI). بدلًا من ذلك فتحتُ صفحات المراجع نفسها (الملخص أو النص الظاهر على الصفحة) وسجلتُ ما وجدته. لذلك:
  - ما ذُكر من الملخصات يعني أنني تحققت من **الملخص** وليس من كامل متن الورقة.
  - أوصي بتنزيل نسخ الأوراق الأربع المدفوعة/غير المفتوحة (Torabi، Sahebjamnia، Rinaldi، Hevner/Peffers) إن لزم إبراز أرقام صفحات في المناقشة.
- جميع الاستشهادات حُدِّدت آليًا من ملفات LaTeX (المقدمة والفصل الثاني فقط). **الفصلان الثالث والرابع لا يحتويان أي استشهاد مرجعي** بعد حذفها بطلبك.
- رموز الحكم: ✅ مدعوم = ما كُتب في التقرير موجود في المرجع؛ ⚠️ مدعوم جزئيًا = المعنى قريب لكن ثمة تحفظ مذكور في الملاحظة.

## 2. ملخص النتائج

| # | المرجع | عدد مواضع الاستشهاد | الحكم |
|---|--------|:---:|:---:|
| [1] | الإطار الوطني لإدارة المخاطر والطوارئ واستمرارية الأعمال – قسم استمرارية الأعم… | 10 | ✅ مدعوم |
| [2] | الدليل الاسترشادي لإدارة المخاطر واستمرارية الأعمال للحكومة الرقمية – نظام إدا… | 9 | ✅ مدعوم |
| [3] | Hevner, March, Park, Ram – «Design Science in Information Systems Research»، M… | 1 | ✅ مدعوم |
| [4] | Peffers, Tuunanen, Rothenberger, Chatterjee – «A Design Science Research Metho… | 1 | ✅ مدعوم |
| [5] | Torabi, Rezaei Soufi, Sahebjamnia – «A new framework for business impact analy… | 2 | ✅ مدعوم |
| [6] | Sahebjamnia, Torabi, Mansouri – «Integrated BC and DR planning: Towards organi… | 2 | ⚠️ مدعوم جزئيًا |
| [7] | ISO 22301:2019 – Business continuity management systems – Requirements (سجل ال… | 3 | ✅ مدعوم |
| [8] | NIST SP 800-34 Rev. 1 – Contingency Planning Guide for Federal Information Sys… | 5 | ✅ مدعوم |
| [9] | Aghabegloo, Rezaie, Torabi, Khalili – «A BIA-Based Quantitative Framework for … | 1 | ✅ مدعوم |
| [10] | NIST IR 8286D-upd1 – Using Business Impact Analysis to Inform Risk Prioritizat… | 4 | ✅ مدعوم |
| [11] | ISO 22313:2020 – Guidance on the use of ISO 22301 (سجل الفهرس العام) | 2 | ✅ مدعوم |
| [12] | ISO/TS 22317:2021 – Guidelines for business impact analysis (سجل الفهرس العام) | 2 | ✅ مدعوم |
| [13] | DGA – Guideline of Risk and BCM for Digital Government، الإصدار الإنجليزي 1.0 … | 3 | ⚠️ مدعوم جزئيًا |
| [14] | Podaras, Antlová, Motejlek – «Information Management Tools for Implementing an… | 2 | ✅ مدعوم |
| [15] | Shahverdi, Miller-Hooks, Isaac – «Decision support for prioritizing critical s… | 1 | ✅ مدعوم |
| [16] | Rinaldi, Peerenboom, Kelly – «Identifying, understanding, and analyzing critic… | 1 | ✅ مدعوم |
| [17] | Raptaki, Stergiopoulos, Gritzalis – «Automated Cybersecurity Impact Propagatio… | 2 | ✅ مدعوم |
| [18] | Idrees, El Seddawy, El Moaaz – «A Proposed Mining Based Business Continuity In… | 1 | ⚠️ مدعوم جزئيًا |
| [19] | ServiceNow – Business impact analysis (توثيق المنتج، إصدار Yokohama) | 1 | ✅ مدعوم |
| [20] | ServiceNow – Calculating RTO and RPO | 1 | ✅ مدعوم |
| [21] | Fusion Risk Management – Business Continuity Management (صفحة المنتج) | 1 | ✅ مدعوم |
| [22] | Riskonnect – Business Continuity Management Software (صفحة المنتج) | 1 | ✅ مدعوم |
| [23] | GlobalSuite Solutions – Pre-BIA (دليل المستخدم) | 1 | ✅ مدعوم |
| [24] | GRASP GRC (DextraData) – BCM: Business Impact Analysis: Assessment | 1 | ✅ مدعوم |
| [25] | SerNet – Business Continuity Management with verinice (صفحة المنتج) | 1 | ⚠️ مدعوم جزئيًا |

**ملاحظات عامة مهمة قبل المناقشة**

1. المراجع [1] الإطار الوطني و[2] دليل هيئة الحكومة الرقمية هما الأكثر استشهادًا (10 و9 مواضع) وهما محمّلان ومقروءان بالكامل في مواضع الاستشهاد؛ ركّزي عليهما في الاستعداد.
2. المراجع [7] و[11] و[12] (ISO) ذُكرت بوصف الفهرس العام فقط، والتقرير ينص على ذلك صراحةً؛ لا تنسبي إليها بنودًا من المعيار.
3. المراجع التجارية [19]–[25] مصادر على الوظائف المعلنة فقط وليست دليلًا على الفعالية، والتقرير يذكر ذلك.
4. [13] النسخة الإنجليزية لدليل هيئة الحكومة الرقمية لم أتمكن من فتحها؛ المضمون مؤكَّد من النسخة العربية [2].
5. قاعدة «أعلى حرجية عند مشاركة الاعتمادية بين خدمات» اقتراح من الباحث وليست من مرجع؛ أقرب سند لها مبدأ «الأصول ترث حرجية الوظائف التي تدعمها» في [10] NIST IR 8286D، ومبدأ «الأخذ بالمستوى الأعلى عند تفاوت العوامل» في [2] لتصنيف المنصات.
6. شكل مصفوفة المخاطر (الشكل 3.2) بيانات توضيحية؛ نموذجها يشبه «مثال استرشادي لمصفوفة الأثر على الأعمال» ص 237 في [1]، لكن التقرير لا يستشهد به، فإن سُئلتِ فاذكري أنه مثال مستوحى من هذا النوع من المصفوفات.

## 3. التفصيل لكل مرجع

### [1] الإطار الوطني لإدارة المخاطر والطوارئ واستمرارية الأعمال – قسم استمرارية الأعمال (المجلس الوطني للمخاطر، السعودية)

- **النوع:** وثيقة حكومية (عربي)
- **الاطّلاع:** **محمّل محليًا:** `docs/sources/National Risk Council-Business Continuity Section-ar.pdf` (75 صفحة، ترقيم الإطار 216–272؛ رقم الصفحة في الـ PDF = الرقم المطبوع − 212)
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 1.1** (Motivation and Scope): «For this reason, business continuity management calls on organizations to identify their priority services, to understand how the impacts of an interruption grow over time, and to set recovery requirements they can defend before any disruption takes place .» _(مذكور معه: [2])_
- **القسم 1.1** (Motivation and Scope): «The two are related but serve different purposes, and each has to be set with reference to the impacts the organization has assessed and the recovery requirements it has identified .» _(مذكور معه: [2])_
- **القسم 1.2** (Problem Statement and Significance for Information Systems): «National business continuity guidance names BIA, recovery requirements, and dependencies as important components of continuity management .» _(مذكور معه: [2])_
- **القسم 1.3** (Importance of the Problem and the Big Picture): «The Saudi National Framework for Risk, Emergency and Business Continuity Management treats business continuity as one part of a broader framework, relates it to the ability of an organization to withstand disruption, and calls for its alignment with the organization's own strategy .»
- **القسم 2.1.3** (Saudi National and Digital-Government Guidance): «Its BCM material connects essential services and products with enabling processes, impact assessment, recovery requirements, resources, and dependencies .»
- **القسم 2.1.3** (Saudi National and Digital-Government Guidance): «Its example recovery classes illustrate how requirements may be expressed; they should not be adopted as universally mandatory cutoffs .»
- **القسم 2.2** (Business Impact Analysis and Recovery Requirements): «National guidance, DGA guidance, and NIST all treat the relationship among business outcomes, time, and enabling resources as central to the analysis .» _(مذكور معه: [2]، [10])_
- **القسم 2.2.1** (The BIA Process): «The organization then identifies the processes and activities that support those services, assesses impact over time, establishes priorities and recovery time frames, identifies required resources and dependencies, and approves the results .»
- **القسم 2.2.3** (Data Quality and Governance): «The national and DGA guidance likewise require organizational participation and approval rather than treating BIA as a calculation performed by the continuity team alone .» _(مذكور معه: [2])_
- **القسم 2.4** (Dependency Modeling and Supporting-Resource Criticality): «The national framework and NIST guidance both include supporting resources and dependencies within continuity analysis .» _(مذكور معه: [8])_

**ما يقوله المرجع (الدليل)**

- ص 216 (مقدمة 1-1): إدارة استمرارية الأعمال تعزّز قدرة الجهة على مواصلة مهامها وقت الطوارئ والأزمات، وتشمل تحديد الخدمات والمنتجات الأساسية وتحليل الأثر وتقييم المخاطر؛ والشكل 1 يذكر «دعم الأهداف الاستراتيجية للجهة» و«المساهمة في تعزيز القدرة على الصمود». ← يدعم جملة القسم 1.3 (استمرارية الأعمال جزء من إطار أوسع، تتصل بقدرة الجهة على الصمود وبمواءمتها مع استراتيجيتها).
- ص 230–231 (3-2 تحليل الأثر على الأعمال): الخطوات: تحديد الخدمات والمنتجات الأساسية، العمليات والأنشطة الداعمة، معايير الأثر، تقييم الأثر بمرور الوقت، MTPD / MBCO / RTO / RPO، الأولويات، الموارد، الاعتماديات، رفع التقرير للاعتماد. وتنص على جمع البيانات بـ«المقابلات الفردية وورش العمل وتعبئة الاستبانات». ← يدعم القسم 2.1.3 (طرق جمع البيانات) والقسم 2.2.1 (مسار BIA).
- ص 232–233 (جدول خطوات تحليل الأثر، الخطوات 1–9): معايير الأثر = المالي، القانوني والتنظيمي، السمعة، المستفيدين، التشغيلي، الصحة والسلامة، تنفيذ العقود؛ الخطوة 4 «تقييم الأثر بمرور الوقت»؛ الخطوة 5 تعرّف MTPD وMBCO وRTO وRPO؛ الخطوة 8 «تحديد الاعتمادية والاعتمادية المتبادلة»؛ الخطوة 9 «إعداد تقرير تحليل الأثر واعتماده من صاحب الصلاحية». ← يدعم جمل 1.1 و1.2 و2.1.3 و2.2.1 و2.2.3 و2.4.
- ص 234: «مثال استرشادي لمعايير تحديد أوقات التعافي المستهدفة» (RTO): كارثي 0–8 ساعات، مرتفع 8–24 ساعة، متوسط يوم إلى يومين، منخفض أسبوع، منخفض جدًا أسبوعان؛ والعنوان «مثال استرشادي». ← يدعم جملة 2.1.3 أن الفئات أمثلة توضيحية وليست حدودًا إلزامية.
- ص 237: «مثال استرشادي لمصفوفة الأثر على الأعمال» بخمسة مستويات (منخفض جدًا … كارثي) وفئات أثر (مالي، قانوني وتنظيمي، سمعة، مستفيدين، تشغيلي، …). ← لا يُستشهد بها صراحةً في النص الحالي، لكنها مرجع مناسب لمصفوفة المخاطر الموضحة في الشكل 3.2 (النموذج المعروض بيانات توضيحية).
- ص 238–239: أنواع الاعتمادية (أولية/داخلية/نهائية) وفئاتها (مادية، رقمية، جغرافية، منطقية). ← تدعم القسم 2.4 (الإطار الوطني يتناول الموارد الداعمة والاعتماديات).

> **ملاحظة:** الجملة التي تقول إن «الفئات المثالية لا ينبغي اعتمادها حدودًا إلزامية» هي استنتاج الباحث من وصفها بأنها «مثال استرشادي»، وليست نصًا حرفيًا في الإطار.

### [2] الدليل الاسترشادي لإدارة المخاطر واستمرارية الأعمال للحكومة الرقمية – نظام إدارة استمرارية الأعمال (هيئة الحكومة الرقمية، DGA-1-2-5-231، الإصدار 3.0، 13/01/2025)

- **النوع:** وثيقة حكومية (عربي)
- **الاطّلاع:** **محمّل محليًا:** `docs/sources/Digital Government Authority-Business Continuity Section-ar.pdf` والدليل الكامل `Guideline of Risk and Business Continuity Management for Digital Government.V1.0-ar.pdf`
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 1.1** (Motivation and Scope): «For this reason, business continuity management calls on organizations to identify their priority services, to understand how the impacts of an interruption grow over time, and to set recovery requirements they can defend before any disruption takes place .» _(مذكور معه: [1])_
- **القسم 1.1** (Motivation and Scope): «The two are related but serve different purposes, and each has to be set with reference to the impacts the organization has assessed and the recovery requirements it has identified .» _(مذكور معه: [1])_
- **القسم 1.1** (Motivation and Scope): «The business continuity guidance of the Digital Government Authority (DGA), for instance, presents impact-based classifications and recovery targets for government digital platforms, and at the same time recognizes that the time intervals used for assessment should follow the sensitivity of the activities concerned .»
- **القسم 1.2** (Problem Statement and Significance for Information Systems): «National business continuity guidance names BIA, recovery requirements, and dependencies as important components of continuity management .» _(مذكور معه: [1])_
- **القسم 1.3** (Importance of the Problem and the Big Picture): «The DGA likewise stresses sustained service delivery and the alignment of recovery arrangements with organizational objectives .»
- **القسم 2.1.3** (Saudi National and Digital-Government Guidance): «Its outputs include MTPD, RTO, RPO, minimum business continuity objective (MBCO), and necessary resources .» _(مذكور معه: [13])_
- **القسم 2.2** (Business Impact Analysis and Recovery Requirements): «National guidance, DGA guidance, and NIST all treat the relationship among business outcomes, time, and enabling resources as central to the analysis .» _(مذكور معه: [1]، [10])_
- **القسم 2.2.2** (Impact over Time): «DGA guidance explicitly connects service classification and recovery targets to time-dependent impact, while NIST relates mission-essential functions and enabling assets to impact values and protection requirements .» _(مذكور معه: [10]، [13])_
- **القسم 2.2.3** (Data Quality and Governance): «The national and DGA guidance likewise require organizational participation and approval rather than treating BIA as a calculation performed by the continuity team alone .» _(مذكور معه: [1])_

**ما يقوله المرجع (الدليل)**

- قسم 5.2.1 «أهمية نظام إدارة استمرارية الأعمال»: يركز على «استدامة أعمال وخدمات الجهة»، ومن فوائده «دعم تحقيق الأهداف الاستراتيجية» و«تعزيز صمود واستدامة الأعمال» (الشكل 52). ← يدعم جملة 1.3 (التركيز على استدامة تقديم الخدمة وموائمة الترتيبات مع أهداف الجهة).
- قسم 5.2.5.2.1 «تحليل أثر انقطاع الأعمال (BIA)» (ص 115): تحليل الأثر «مع مرور الوقت بناءً على مصفوفة تقييم أثر الانقطاع المعتمدة للجهة»؛ مخرجاته: تصنيف الإجراءات الحرجة، RTO، RPO، MTPD، MBCO، والموارد اللازمة (بشرية، معدات، أنظمة تقنية، مرافق). ← يدعم جمل 1.1 و2.1.3 و2.2.
- ص 115: «يتم تحديد التسلسل الزمني لأثر انقطاع الأعمال بناءً على حساسية أعمال وخدمات الجهة»؛ مثال: بعض الجهات يبدأ الأثر عندها بعد نصف ساعة وأخرى بعد يوم أو يومين. ← يدعم بالضبط جملة 1.1 (الفترات الزمنية للتقييم تتبع حساسية الأنشطة) وجملة 2.1.3.
- ص 116 (الشكل 59): مصفوفة تصنيف المنصات والتطبيقات الحكومية بمستويات أثر (قانوني وتنظيمي، مالي، سمعة، مستفيدين) مع وقت الاسترداد المستهدف RTO لكل مستوى، و«يتم الأخذ بالمستوى الأعلى في حال تفاوت مستوى التأثير بين العوامل». ← يدعم جملة 1.1 (تصنيفات قائمة على الأثر وأهداف استعادة للمنصات الحكومية).
- ص ~72 و~391 في النص: من مهام الجهات «اعتماد نتائج تحليل أثر انقطاع الأعمال». ← يدعم جملة 2.2.3 (مشاركة الجهة واعتماد النتائج).

> **ملاحظة:** تنبيه صغير: تذكر الوثيقة «الإجراءات التي تعتمد عليها» والموارد، لكنها لا تفرد اعتماديات بالتفصيل كما يفعل الإطار الوطني؛ لذلك جملة «تسمية الاعتماديات» في 1.2 يسندها الإطار الوطني أساسًا.

### [3] Hevner, March, Park, Ram – «Design Science in Information Systems Research»، MIS Quarterly 28(1):75–105، 2004

- **النوع:** ورقة محكّمة (مدفوعة/مفتوحة عبر AISeL)
- **الاطّلاع:** لم تُحمَّل (الشبكة محجوبة). اطُّلع على الملخص عبر جامعة أريزونا وAISeL
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 1.2** (Problem Statement and Significance for Information Systems): «Designing and evaluating a purposeful artifact of this kind is in line with design-science research, which is concerned with building and assessing artifacts that address identified organizational problems .» _(مذكور معه: [4])_

**ما يقوله المرجع (الدليل)**

- الملخص: «في نموذج علم التصميم تتحقق المعرفة والفهم لمجال المشكلة وحلها عبر بناء وتطبيق المُنتَج المصمَّم»، ويعرض إطارًا مفاهيميًا وإرشادات لتنفيذ وتقييم هذا البحث. ← يدعم جملة 1.2: علم التصميم يُعنى ببناء وتقييم مُنتجات تعالج مشكلات تنظيمية محددة.

### [4] Peffers, Tuunanen, Rothenberger, Chatterjee – «A Design Science Research Methodology for IS Research»، JMIS 24(3):45–77، 2007

- **النوع:** ورقة محكّمة
- **الاطّلاع:** لم تُحمَّل. اطُّلع على المقدمة والملخص عبر نسخة JMIS المتاحة
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 1.2** (Problem Statement and Significance for Information Systems): «Designing and evaluating a purposeful artifact of this kind is in line with design-science research, which is concerned with building and assessing artifacts that address identified organizational problems .» _(مذكور معه: [3])_

**ما يقوله المرجع (الدليل)**

- الملخص/المنهجية: عملية من ست مراحل: تحديد المشكلة والدافع، أهداف الحل، التصميم والتطوير، العرض (Demonstration)، التقييم، التواصل. ← يدعم جملة 1.2 (التوافق مع بحث علم التصميم).

> **ملاحظة:** الاستشهاد مشترك مع Hevner في جملة واحدة.

### [5] Torabi, Rezaei Soufi, Sahebjamnia – «A new framework for business impact analysis in BCM (with a case study)»، Safety Science 68:309–323، 2014

- **النوع:** ورقة محكّمة (Elsevier)
- **الاطّلاع:** لم تُحمَّل. اطُّلع على الملخص وبياناتها الببليوغرافية
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 1.3** (Importance of the Problem and the Big Picture): «Research on business impact analysis and on integrated continuity planning gives a broader basis for studying the link between organizational impacts and recovery planning .» _(مذكور معه: [6])_
- **القسم 2.2.4** (MTPD, RTO, and Related Recovery Parameters): «Torabi et al. use a multi-criteria BIA framework to examine process criticality and continuity requirements .»

**ما يقوله المرجع (الدليل)**

- الملخص: BIA جزء أساسي من نظام BCMS تُحدَّد فيه المنتجات/الخدمات والوظائف الحرجة ومؤشراتها (MTPD وMBCO)؛ الإطار يستخدم أدوات متعددة المعايير (Fuzzy DEMATEL وANP حسب الكلمات المفتاحية). ← يدعم جملة 2.2.4 (إطار BIA متعدد المعايير لحرجية العمليات ومتطلبات الاستمرارية) وجملة 1.3.

### [6] Sahebjamnia, Torabi, Mansouri – «Integrated BC and DR planning: Towards organizational resilience»، EJOR 242(1):261–273، 2015

- **النوع:** ورقة محكّمة (Elsevier)
- **الاطّلاع:** لم تُحمَّل. اطُّلع على الملخص عبر EconPapers/IDEAS ونسخة المؤلفين
- **الحكم:** ⚠️ مدعوم جزئيًا

**أين وكيف ذُكر في التقرير**

- **القسم 1.3** (Importance of the Problem and the Big Picture): «Research on business impact analysis and on integrated continuity planning gives a broader basis for studying the link between organizational impacts and recovery planning .» _(مذكور معه: [5])_
- **القسم 2.1.1** (Continuity, Recovery, and Organizational Resilience): «Sahebjamnia et al. connect continuity and recovery planning through the loss of operating capability over time and the resources needed to regain it .»

**ما يقوله المرجع (الدليل)**

- الملخص: إطار متكامل لتخطيط استمرارية الأعمال والتعافي من الكوارث لاستئناف العمليات الحرجة؛ نموذج يهدف إلى «التحكم في فقدان المرونة (resilience) بتعظيم نقطة التعافي وتقليل أهداف زمن التعافي» مع نموذج لتخصيص الموارد. ← يدعم جملة 2.1.1 (ربط الاستمرارية بالتعافي عبر الفقد التشغيلي والموارد).

> **ملاحظة:** الصياغة في التقرير («فقدان القدرة التشغيلية عبر الزمن») أقرب إلى المعنى منها إلى نص الملخص الحرفي («فقدان المرونة»). المعنى متقارب لكن إن سُئلتِ فاذكري أنه «فقدان المرونة/القدرة التشغيلية».

### [7] ISO 22301:2019 – Business continuity management systems – Requirements (سجل الفهرس العام)

- **النوع:** معيار دولي (لم يُقرأ نصه الكامل)
- **الاطّلاع:** الصفحة الرسمية لـISO لم تُفتح (خطأ من الموقع). تحقّقتُ من نص النطاق عبر نسخ الفهارس الرسمية (ANSI، AFNOR، BSI)
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.1** (Continuity, Recovery, and Organizational Resilience): «The scope of ISO 22301 places continuity within such a system rather than treating it as an isolated technical plan .»
- **القسم 2.1.2** (International Standards and Guidance): «ISO/TS 22317:2021 focuses on a documented BIA adapted to organizational needs, objectives, resources, and constraints .» _(مذكور معه: [11]، [12])_
- **القسم 2.1.2** (International Standards and Guidance): «[TABLE] ISO 22301:2019 & Establishing and maintaining a business continuity management system suited to the organizational context. & Not stated in the published scope descri»

**ما يقوله المرجع (الدليل)**

- النطاق: يحدد متطلبات تنفيذ وصيانة وتحسين نظام إدارة للحماية من الانقطاعات والاستعداد لها والاستجابة لها والتعافي منها؛ ينطبق على جميع أنواع وأحجام المنظمات. ← يدعم الجدول 2.1 وجملة 2.1.1 (يضع الاستمرارية داخل نظام إدارة لا خطة تقنية معزولة).

> **ملاحظة:** الاستشهاد قائم على وصف الفهرس العام فقط وليس على بنود المعيار، وهذا مذكور صراحةً في التقرير (قسم 2 المقدمة والجدول 2.1).

### [8] NIST SP 800-34 Rev. 1 – Contingency Planning Guide for Federal Information Systems (2010)

- **النوع:** وثيقة حكومية أمريكية (PDF متاح)
- **الاطّلاع:** لم تُحمَّل (الشبكة محجوبة)؛ قُرئت عبر WebFetch على الرابط الرسمي في nvlpubs.nist.gov
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.1** (Continuity, Recovery, and Organizational Resilience): «NIST SP 800-34 distinguishes information-system contingency planning from business continuity, crisis communications, incident response, and other related plans .»
- **القسم 2.1.2** (International Standards and Guidance): «[TABLE] NIST SP 800-34 Rev. 1 & Contingency planning for federal information systems; comprehensive business-process continuity is outside its scope. & Three analysis tasks (process»
- **القسم 2.1.2** (International Standards and Guidance): «RPO concerns the acceptable point to which data can be recovered; it is not an additional forward-running component of the outage budget .»
- **القسم 2.2.4** (MTPD, RTO, and Related Recovery Parameters): «NIST uses related terminology, including maximum tolerable downtime, and emphasizes that technical restoration may need to occur before the business process can resume fully .»
- **القسم 2.4** (Dependency Modeling and Supporting-Resource Criticality): «The national framework and NIST guidance both include supporting resources and dependencies within continuity analysis .» _(مذكور معه: [1])_

**ما يقوله المرجع (الدليل)**

- القسم 3.2 (ص 15–16): BIA بثلاث خطوات: تحديد العمليات وحرجية الاستعادة، تحديد متطلبات الموارد، تحديد أولويات استعادة موارد النظام. ← الجدول 2.1.
- القسم 3.2.1 (ص 17): تعريفات MTD وRTO وRPO؛ «RTO يجب عادةً أن يكون أقصر من MTD» وزمن إعادة المعالجة «يضاف إلى RTO». ← يدعم فقرات 2.1.2 و2.2.4 (RTO أقصر من MTD؛ الاستعادة التقنية قد تسبق استئناف الأعمال).
- القسم 2.2 (ص 7–10): تمييز خطة طوارئ نظم المعلومات (ISCP) عن خطة استمرارية الأعمال (BCP) وخطة الاتصال في الأزمات وخطة الاستجابة للحوادث. ← يدعم جملة 2.1.1.
- القسم 1.2 (ص 2): «لا تتناول هذه الوثيقة استمرارية العمليات…»؛ والشكل 3-2 يحمل التذييل «Notional Times» (أزمنة افتراضية). ← يدعم ملاحظة الجدول 2.1 أن أزمنة وتكاليف الدليل توضيحية.
- ما يخص الموارد المساندة: خطوة تحديد متطلبات الموارد في BIA. ← يدعم جملة 2.4 (الموارد والاعتماديات).

> **ملاحظة:** الجملة «RPO ليس مكونًا إضافيًا في ميزانية التعطل» تفسير للباحث؛ التعريف نفسه («نقطة زمنية قبل الانقطاع») مؤكد.

### [9] Aghabegloo, Rezaie, Torabi, Khalili – «A BIA-Based Quantitative Framework for Built Physical Asset Criticality Analysis under Sustainability and Resilience»، Buildings 13(1):264، 2023

- **النوع:** ورقة مفتوحة الوصول (MDPI)
- **الاطّلاع:** لم تُحمَّل. قُرئت من صفحة MDPI
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.1** (Continuity, Recovery, and Organizational Resilience): «The asset-criticality framework of Aghabegloo et al., for example, considers absorptive, adaptive, and restorative capacities alongside sustainability criteria .»

**ما يقوله المرجع (الدليل)**

- ملخص الورقة: إطار كمي لحرجية الأصول المادية «قائم على تحليل أثر الأعمال (BIA)»؛ القسم 3.2.1 يعرّف السعات الامتصاصية والتكيفية والترميمية، ويستخدم أبعاد الاستدامة الثلاثة (بيئي، اجتماعي، اقتصادي). ← يدعم جملة 2.1.1 حرفيًا.

### [10] NIST IR 8286D-upd1 – Using Business Impact Analysis to Inform Risk Prioritization and Response (فبراير 2025)

- **النوع:** وثيقة حكومية أمريكية (PDF متاح)
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch على الرابط الرسمي
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.1** (Continuity, Recovery, and Organizational Resilience): «NIST IR 8286D connects BIA results to enterprise risk prioritization, distinguishing availability-related criticality from sensitivity associated with confidentiality and integrity .»
- **القسم 2.2** (Business Impact Analysis and Recovery Requirements): «National guidance, DGA guidance, and NIST all treat the relationship among business outcomes, time, and enabling resources as central to the analysis .» _(مذكور معه: [1]، [2])_
- **القسم 2.2.2** (Impact over Time): «DGA guidance explicitly connects service classification and recovery targets to time-dependent impact, while NIST relates mission-essential functions and enabling assets to impact values and protection requirements .» _(مذكور معه: [2]، [13])_
- **القسم 2.2.3** (Data Quality and Governance): «NIST emphasizes the connection among mission objectives, enabling assets, impact values, and responsible risk decisions .»

**ما يقوله المرجع (الدليل)**

- القسم 2.2 الخطوة F (ص 8): نتائج BIA تُستخدم لترتيب أولويات الاستجابة للمخاطر حسب أثرها المالي والمهمة والسمعة. ← جملة 2.1.1.
- القسم 2.4 والقسم 2.5: الأثر التاريخي لـBIA في التعطّل (الإتاحة)، وتوسيعه ليشمل السرية والسلامة؛ «الحرجية» ترتبط بفقد الإتاحة و«الحساسية» بفقد السرية/السلامة. ← جملة 2.1.1 (تمييز الحرجية المرتبطة بالإتاحة عن الحساسية).
- القسم 2.2 الخطوة A (ص 7–8): تحديد المنتجات والعمليات الأساسية ثم الأصول الممكّنة لها، و«هذه الأصول ترث حرجية/أولوية الوظائف التي تدعمها». ← يدعم جملة 2.2.2 (علاقة الوظائف الأساسية والأصول بقيم الأثر) وجملة 2.2/2.2.3 (ربط أهداف المهمة بالأصول وقيم الأثر وقرارات المخاطرة)، وهو أيضًا سند جيد لمبدأ وراثة الحرجية في TDRP.

> **ملاحظة:** قاعدة «أعلى حرجية عند المشاركة» مقترحة من الباحث وليست من NIST (التقرير يذكر ذلك صراحةً في 1.3)؛ NIST يؤكد مبدأ الوراثة فقط.

### [11] ISO 22313:2020 – Guidance on the use of ISO 22301 (سجل الفهرس العام)

- **النوع:** معيار دولي (لم يُقرأ نصه الكامل)
- **الاطّلاع:** الصفحة الرسمية لـISO قُرئت (iso.org/standard/75107.html)
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.2** (International Standards and Guidance): «ISO/TS 22317:2021 focuses on a documented BIA adapted to organizational needs, objectives, resources, and constraints .» _(مذكور معه: [7]، [12])_
- **القسم 2.1.2** (International Standards and Guidance): «[TABLE] ISO 22313:2020 & Guidance on applying ISO 22301 to organizations of different types and contexts, so that delivery is sustained at a predefined acceptable capacity. & Not stat»

**ما يقوله المرجع (الدليل)**

- الملخص: «يقدّم إرشادات وتوصيات لتطبيق متطلبات نظام إدارة استمرارية الأعمال»؛ للمنظمات التي تحتاج إلى مواصلة تقديم المنتجات والخدمات «بقدرة مقبولة محددة مسبقًا أثناء الانقطاع»؛ ينطبق على جميع القطاعات والأحجام. ← يدعم صف ISO 22313 في الجدول 2.1 وجملة 2.1.2.

### [12] ISO/TS 22317:2021 – Guidelines for business impact analysis (سجل الفهرس العام)

- **النوع:** مواصفة فنية (لم يُقرأ نصها الكامل)
- **الاطّلاع:** الصفحة الرسمية لـISO قُرئت (iso.org/standard/79000.html)
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.2** (International Standards and Guidance): «ISO/TS 22317:2021 focuses on a documented BIA adapted to organizational needs, objectives, resources, and constraints .» _(مذكور معه: [7]، [11])_
- **القسم 2.1.2** (International Standards and Guidance): «[TABLE] ISO/TS 22317:2021 & Guidance on conducting a documented business impact analysis. & Adapts the analysis to organizational needs, objectives, resources, and constraints, and ex»

**ما يقوله المرجع (الدليل)**

- الملخص: «يقدّم إرشادات لتنفيذ وصيانة عملية رسمية وموثّقة لتحليل أثر الأعمال»؛ «لا تفرض عملية موحدة لتنفيذ BIA»؛ ويمكن تكييفها بحسب «احتياجات المنظمة وأهدافها ومواردها وقيودها». ← يدعم حرفيًا جملة 2.1.2 وصف الجدول 2.1.

> **ملاحظة:** هذا أقوى سند لعبارة أن BIA «تتكيّف مع المنظمة ولا تفرض عملية واحدة».

### [13] DGA – Guideline of Risk and BCM for Digital Government، الإصدار الإنجليزي 1.0 (DGA-1-2-5-210)، يناير 2025

- **النوع:** وثيقة حكومية (إنجليزي)
- **الاطّلاع:** **غير متاح محليًا ولم أتمكن من فتح موقع الهيئة (الصفحة رفضت الاتصال).** تحققتُ من المضمون عبر النسخة العربية المحمّلة (v3.0)
- **الحكم:** ⚠️ مدعوم جزئيًا

**أين وكيف ذُكر في التقرير**

- **القسم 2.1.3** (Saudi National and Digital-Government Guidance): «Its outputs include MTPD, RTO, RPO, minimum business continuity objective (MBCO), and necessary resources .» _(مذكور معه: [2])_
- **القسم 2.1.3** (Saudi National and Digital-Government Guidance): «The English issue also presents platform-impact tiers with associated target recovery times and adopts the highest level where impact factors produce different classifications .»
- **القسم 2.2.2** (Impact over Time): «DGA guidance explicitly connects service classification and recovery targets to time-dependent impact, while NIST relates mission-essential functions and enabling assets to impact values and protection requirements .» _(مذكور معه: [2]، [10])_

**ما يقوله المرجع (الدليل)**

- ما يقابله في النسخة العربية: مخرجات BIA (MTPD, RTO, RPO, MBCO والموارد)، ومصفوفة تصنيف المنصات بمستويات وأوقات استرداد مستهدفة، والأخذ بالمستوى الأعلى عند تفاوت العوامل (ص 115–116). ← يدعم جمل 2.1.3 و2.2.2.

> **ملاحظة:** **يلزم من غرام أو من الدكتور تزويدي بالنسخة الإنجليزية** (أو مراجعتها يدويًا) لتأكيد أرقام الصفحات الإنجليزية إن طُلبت في المناقشة. المضمون نفسه مؤكَّد من النسخة العربية.

### [14] Podaras, Antlová, Motejlek – «Information Management Tools for Implementing an Effective Enterprise Business Continuity Strategy»، E&M Economics and Management 19(1):165–182، 2016

- **النوع:** ورقة محكّمة (مفتوحة عبر مستودع الجامعة)
- **الاطّلاع:** لم تُحمَّل. اطُّلع على الملخص ونصوص من النسخة المتاحة
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.2.4** (MTPD, RTO, and Related Recovery Parameters): «Podaras et al. propose Business Continuity Testing Points, adapting Use Case Points to estimate the effort required to recover IT-supported business functions .»
- **القسم 2.5.1** (Research Prototypes): «Podaras et al. connect analytical logic with continuity practice through recovery scenarios and effort estimation .»

**ما يقوله المرجع (الدليل)**

- الملخص: يهدف العمل إلى تطوير طريقة «Business Continuity Testing Points» لمساعدة مديري تقنية المعلومات والأعمال في تحديد استراتيجية استمرارية فعّالة؛ وهي مبنية على Use Case Points وتُستخدم في تمارين تعافٍ لوظائف تقنية المعلومات الحرجة وسيناريوهات الأزمات. ← يدعم جملتي 2.2.4 و2.5.1.

### [15] Shahverdi, Miller-Hooks, Isaac – «Decision support for prioritizing critical societal services in optimal post-disaster critical lifeline recovery»، OR Spectrum 47:605–641، 2025

- **النوع:** ورقة محكّمة (Springer)
- **الاطّلاع:** لم تُحمَّل. اطُّلع على الملخص والمقدمة
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.3.1** (From Criticality to Relative Priority): «Shahverdi et al. demonstrate the additional complexity involved when mathematical optimization coordinates restoration across power, water, transportation, and dependent societal services .»

**ما يقوله المرجع (الدليل)**

- الملخص: صياغة رياضية ونهج خوارزمي دقيق لأولويات الخدمات المجتمعية الحرجة في إعادة الخدمات الحيوية (كهرباء، ماء، نقل) بعدة طواقم متخصصة، وإمكانية تضمينها في أداة دعم قرار. ← يدعم جملة 2.3.1 (التعقيد الإضافي عند تنسيق الاستعادة عبر الكهرباء والمياه والنقل والخدمات المعتمدة عليها).

### [16] Rinaldi, Peerenboom, Kelly – «Identifying, understanding, and analyzing critical infrastructure interdependencies»، IEEE Control Systems Magazine 21(6):11–25، 2001

- **النوع:** ورقة محكّمة (IEEE)
- **الاطّلاع:** لم تُحمَّل (الموقع محجوب)؛ تحققتُ من نص مقتبس ومن مراجع ثانوية موثوقة (Argonne/OSTI، INL)
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.4.1** (Service and Dependency Relationships): «Rinaldi et al. distinguish several forms of infrastructure interdependency and show that failures can propagate through physical, cyber, geographic, and logical relationships .»

**ما يقوله المرجع (الدليل)**

- تعرّف الورقة أربع فئات غير متعارضة للاعتمادية: المادية (physical)، الرقمية (cyber)، الجغرافية (geographic)، المنطقية (logical)، وتبحث انتشار الإخفاقات (cascading) بين البنى. ← يدعم جملة 2.4.1.

> **ملاحظة:** تتطابق هذه الفئات الأربع مع الفئات الواردة في الإطار الوطني (ص 239).

### [17] Raptaki, Stergiopoulos, Gritzalis – «Automated Cybersecurity Impact Propagation across Business Processes Using Process Mining Techniques»، Int. J. of Information Security 24:129، 2025

- **النوع:** ورقة محكّمة (Springer)
- **الاطّلاع:** لم تُحمَّل. قُرئ الملخص من صفحة Springer
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.4.1** (Service and Dependency Relationships): «Raptaki et al. extend this concern to cybersecurity BIA by using process mining and event logs to construct business dependency graphs and identify high-risk paths .»
- **القسم 2.5.1** (Research Prototypes): «Raptaki et al. automate dependency discovery from process data .»

**ما يقوله المرجع (الدليل)**

- الملخص: أتمتة BIA (التي تُجرى تقليديًا بمقابلات استشاريين) عبر التنقيب في سجلات أحداث النظم لبناء رسوم بيانية للاعتماديات التجارية وقياس انتشار حادث سيبراني، واختبارها على مسارات المشتريات في شركة نقل (أكثر من نصف مليون حدث) و«اكتشاف مسارات عالية الخطورة». ← يدعم جملتي 2.4.1 و2.5.1.

### [18] Idrees, El Seddawy, El Moaaz – «A Proposed Mining Based Business Continuity Information System for Educational Institutes»، Journal of Computer Science 15(8):1133–1149، 2019

- **النوع:** ورقة محكّمة (مفتوحة عبر Science Publications)
- **الاطّلاع:** لم تُحمَّل. قُرئ الملخص
- **الحكم:** ⚠️ مدعوم جزئيًا

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.1** (Research Prototypes): «Idrees et al. propose a business continuity information system for educational institutions and use association rules to identify patterns in BCM data .»

**ما يقوله المرجع (الدليل)**

- الملخص: إطار ذكي يطبّق عملية BCM على مؤسسة تعليمية ويكشف وعي أصحاب المصلحة بمستوى الاستمرارية؛ خطوة التنقيب استخرجت 93 قاعدة ارتباط بثقة 94%؛ العيّنة بثقة 93%. ← يدعم جملة 2.5.1 (نظام معلومات استمرارية لمؤسسات تعليمية باستخدام قواعد الارتباط).

> **ملاحظة:** عبارة «organizational survey» في التقرير مستنتجة من وجود عيّنة وقياس وعي أصحاب المصلحة؛ الملخص لا يستخدم كلمة «استبيان». يُنصح بالتحقق من النص الكامل إذا وُجّه سؤال دقيق عنه.

### [19] ServiceNow – Business impact analysis (توثيق المنتج، إصدار Yokohama)

- **النوع:** وثيقة منتج تجاري
- **الاطّلاع:** لم تُحمَّل؛ قُرئت الصفحة عبر WebFetch
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «ServiceNow documents BIA functions and configurable RTO and RPO calculations .» _(مذكور معه: [20])_

**ما يقوله المرجع (الدليل)**

- الصفحة: عملية منظَّمة لتقييم أثر الانقطاعات على الخدمات والعمليات والأصول التقنية، وتعبئة استبيانات، وتحليل الاعتماديات، ومرحلة مراجعة واعتماد؛ ويُعدّ المسؤول قوالب فئات الأثر. ← يدعم جملة 2.5.2.

> **ملاحظة:** مصدر تجاري: يثبت الوظائف المعلنة لا الفعالية.

### [20] ServiceNow – Calculating RTO and RPO

- **النوع:** وثيقة منتج تجاري
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «ServiceNow documents BIA functions and configurable RTO and RPO calculations .» _(مذكور معه: [19])_

**ما يقوله المرجع (الدليل)**

- الصفحة: يحسب التطبيق RTO وRPO من إجابات الاستبيان؛ المسؤول يحدد فئات الأثر وتقييماتها وحد «عدم التحمل» لكل فئة وجدول تحويل الدرجات إلى أطر زمنية وتعريفات مستويات التعافي. ← يدعم جملة 2.5.2 (حسابات RTO وRPO قابلة للضبط) وهي أيضًا مثال مباشر على فكرة «إعدادات النظام» لدى المسؤول.

> **ملاحظة:** مصدر تجاري.

### [21] Fusion Risk Management – Business Continuity Management (صفحة المنتج)

- **النوع:** صفحة منتج تجاري
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «Fusion and Riskonnect describe broader BCM workflows and program management .» _(مذكور معه: [22])_

**ما يقوله المرجع (الدليل)**

- الصفحة: «مسارات عمل قابلة للضبط»، وإدارة تحليلات الأثر وخطط الاستمرارية واستراتيجيات التعافي والتمارين في نظام واحد، ولوحات متابعة، وتصوّر الاعتماديات. ← يدعم جملة 2.5.2 (مسارات عمل وإدارة برنامج).

> **ملاحظة:** مصدر تسويقي.

### [22] Riskonnect – Business Continuity Management Software (صفحة المنتج)

- **النوع:** صفحة منتج تجاري
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «Fusion and Riskonnect describe broader BCM workflows and program management .» _(مذكور معه: [21])_

**ما يقوله المرجع (الدليل)**

- الصفحة: «منشئ مسارات عمل قابل للتخصيص»، بناء برنامج بقوالب وتحليل فجوات وإجراءات تصحيحية، خطط تُراجَع وتُعتمد آليًا، لوحات متابعة وتقارير، رسم اعتماديات. ← يدعم جملة 2.5.2.

> **ملاحظة:** مصدر تسويقي.

### [23] GlobalSuite Solutions – Pre-BIA (دليل المستخدم)

- **النوع:** توثيق منتج
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «GlobalSuite, GRASP, and verinice provide further examples of structured assessment and BCM records .» _(مذكور معه: [24]، [25])_

**ما يقوله المرجع (الدليل)**

- الصفحة: تقييم منظَّم لأثر الانقطاع بمرور الوقت بقيم من «منخفض جدًا» إلى «مرتفع جدًا» مع رسم بياني، وقائمة تحليلات مسجّلة قابلة للتصدير (xlsx/pdf)، وحساب MTPD يدويًا أو آليًا. ← يدعم جملة 2.5.2 (تقييم منظّم وسجلات BCM).

### [24] GRASP GRC (DextraData) – BCM: Business Impact Analysis: Assessment

- **النوع:** توثيق منتج
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch
- **الحكم:** ✅ مدعوم

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «GlobalSuite, GRASP, and verinice provide further examples of structured assessment and BCM records .» _(مذكور معه: [23]، [25])_

**ما يقوله المرجع (الدليل)**

- الصفحة: تسجيل نمو الضرر (مالي/قانوني/سمعة) عبر آفاق زمنية مضبوطة (مثال: منخفض حتى ساعتين، متوسط من 4 ساعات، عالٍ من 8، مرتفع جدًا من 24)، واستخلاص RTO وMTPD، ومراجعة الاعتماديات ونقاط الفشل الوحيدة، وتوثيق مبررات التقييم. ← يدعم جملة 2.5.2، وهو مثال قريب جدًا من فكرة «الأثر عبر الزمن» في TDRP.

### [25] SerNet – Business Continuity Management with verinice (صفحة المنتج)

- **النوع:** صفحة منتج تجاري
- **الاطّلاع:** لم تُحمَّل؛ قُرئت عبر WebFetch
- **الحكم:** ⚠️ مدعوم جزئيًا

**أين وكيف ذُكر في التقرير**

- **القسم 2.5.2** (Commercial Continuity Platforms): «GlobalSuite, GRASP, and verinice provide further examples of structured assessment and BCM records .» _(مذكور معه: [23]، [24])_

**ما يقوله المرجع (الدليل)**

- الصفحة: يدعم ISO 22301 ومعيار BSI 200-4؛ BIA للعمليات الحرجة زمنيًا مع MTD وRTO، ومقارنة الأزمنة المخططة بالفعلية، وتقييم الاستراتيجيات وفق إطار موحد. ← يدعم جملة 2.5.2 (أمثلة على تقييم منظَّم).

> **ملاحظة:** الصفحة لا تصف «سجلات» بهذا الاسم؛ تصف توثيق الطوارئ وإنتاج الخطط. عبارة «سجلات BCM» في التقرير عامة وتكفي.
