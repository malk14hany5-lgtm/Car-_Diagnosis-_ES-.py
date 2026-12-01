# Car Fault Diagnosis Expert System | نظام خبير لتشخيص أعطال العربية

نظام خبير مكتوب بالكامل بـ **Python**، بيشخّص أعطال العربية من الأعراض (أصوات، لمبات الطبلون، سخونة، دخان...) باستخدام **Forward Chaining** و**Certainty Factors**، ومعاه شرح لكل تشخيص.

## هيكل المشروع
```
├── python/
│   ├── car_diagnosis_expert_system.py   # النظام كامل (قاعدة المعرفة + المحرك + الشرح) - terminal
│   ├── app.py                           # واجهة الويب (Streamlit)
│   └── test_expert_system.py            # اختبارات
├── requirements.txt                     # المكتبات المطلوبة للواجهة (streamlit)
├── LICENSE
└── README.md
```

## ربط الملفات بمكونات النظام الخبير
| المكون | الموقع في الكود |
| --- | --- |
| Knowledge Base | SYMPTOMS + FAULTS + RULES |
| Inference Engine | دالة infer |
| User Interface | ask_user (terminal) و app.py (ويب) |
| Explanation Facility | دالة explain وقسم "ليه رشحنا التشخيص ده؟" |

## التشغيل
**النسخة النصية (من غير مكتبات):**
```
cd python
python car_diagnosis_expert_system.py
```
**واجهة الويب:**
```
pip install -r requirements.txt
streamlit run python/app.py
```
**الاختبارات:** `cd python` ثم `python -m unittest`
