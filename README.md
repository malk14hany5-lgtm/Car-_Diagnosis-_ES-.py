# Car Fault Diagnosis Expert System | نظام خبير لتشخيص أعطال العربية

نظام خبير بيشخّص أعطال العربية من الأعراض (أصوات، لمبات الطبلون، سخونة، دخان...) باستخدام **Forward Chaining** و**Certainty Factors**، ومعاه شرح لكل تشخيص.

## هيكل المشروع
```
car-diagnosis-expert-system/
├── python/
│   ├── car_diagnosis_expert_system.py   # النظام كامل (terminal)
│   └── test_expert_system.py            # اختبارات
├── docs/                                # موقع الويب (GitHub Pages)
│   ├── index.html                       # هيكل الصفحة
│   ├── style.css                        # الشكل والألوان
│   ├── knowledge.js                     # قاعدة المعرفة (أعراض/أعطال/قواعد)
│   ├── engine.js                        # محرك الاستدلال
│   └── app.js                           # الواجهة والنتائج والشرح
├── .gitignore
└── README.md
```

## التشغيل
**Python** (محتاج Python 3 بس، من غير مكتبات):
```
cd python
python car_diagnosis_expert_system.py
python -m unittest        # تشغيل الاختبارات
```
**الويب:** افتح `docs/index.html` في المتصفح مباشرة 

## ربط الملفات بمكونات النظام الخبير
| المكون | Python | الويب |
| --- | --- | --- |
| Knowledge Base | SYMPTOMS + FAULTS + RULES | knowledge.js |
| Inference Engine | دالة infer | engine.js |
| User Interface | ask_user | index.html + style.css + app.js |
| Explanation Facility | دالة explain | قسم "ليه رشحنا التشخيص ده؟" |


