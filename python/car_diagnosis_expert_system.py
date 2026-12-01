"""
Car Fault Diagnosis Expert System
- Knowledge Base  : SYMPTOMS + FAULTS + RULES
- Inference Engine: forward chaining + certainty factors (CF)
- Explanation     : shows which rules fired and why
"""

THRESHOLD = 0.4  # minimum certainty for a premise to count as true

# ---------------- Knowledge Base ----------------
SYMPTOMS = {
    "knocking_noise": "طرق أو دق في المحرك",
    "squeal_brake": "صوت صفير عند الفرامل",
    "grinding_brake": "صوت احتكاك/طحن معدني عند الفرامل",
    "whine_steering": "أزيز عند لف الدركسيون",
    "clicking_start": "تكّة عند التشغيل والمارش مش بيدور",
    "engine_no_crank": "المحرك مش بيدور خالص",
    "slow_crank": "المارش بطيء عند التشغيل",
    "overheating": "الحرارة بتعلى / لمبة الحرارة",
    "coolant_low": "مياه الرادياتير بتنقص",
    "steam_hood": "بخار طالع من الكبوت",
    "white_smoke": "دخان أبيض من العادم",
    "blue_smoke": "دخان أزرق من العادم",
    "black_smoke": "دخان أسود من العادم",
    "check_engine": "لمبة Check Engine منورة",
    "oil_light": "لمبة الزيت منورة",
    "battery_light": "لمبة البطارية منورة",
    "brake_light": "لمبة الفرامل منورة",
    "soft_pedal": "دواسة الفرامل طرية",
    "dim_lights": "إضاءة العربية ضعيفة",
    "rough_idle": "المحرك بيهتز أو مش منتظم في السكون",
    "low_power": "ضعف في عزم العربية",
    "high_fuel": "استهلاك بنزين عالي",
    "pulling_side": "العربية بتسحب لجنب",
    "vibration_steering": "اهتزاز في الدركسيون",
}

# (arabic name, do, avoid, urgent) - urgent = True means avoid driving until checked
FAULTS = {
    "Weak or dead battery": ("بطارية ضعيفة أو فاضية", "اشحن البطارية أو غيّرها وافحص الأقطاب", "تكرار محاولات التشغيل ورا بعض", False),
    "Alternator failure": ("عطل في الدينامو", "افحص الدينامو وسيره", "تشغيل أجهزة كهربا زيادة والسواقة لمسافات طويلة", False),
    "Starter motor problem": ("مشكلة في المارش", "افحص المارش والتوصيلات", "تكرار محاولات التشغيل", False),
    "Worn brake pads": ("تآكل في طقم الفرامل", "غيّر طقم الفرامل وافحص الاسطوانات", "السواقة بسرعة والفرملة العنيفة", True),
    "Brake fluid leak / air in brakes": ("تسريب في زيت الفرامل أو هوا في الدائرة", "افحص زيت الفرامل والخراطيم فوراً", "السواقة قبل الفحص", True),
    "Low engine oil / engine wear": ("نقص في زيت المحرك أو تآكل في المحرك", "وقّف المحرك وافحص مستوى الزيت", "تشغيل المحرك قبل ما تتأكد من الزيت", True),
    "Coolant leak": ("تسريب في مياه الرادياتير", "افحص الرادياتير والخراطيم وغطاء الرادياتير", "فتح غطاء الرادياتير والمحرك سخن", True),
    "Thermostat / water pump / fan fault": ("عطل في الثرموستات أو طلمبة المياه أو المروحة", "افحص الثرموستات ومروحة الرادياتير وطلمبة المياه", "السواقة والحرارة عالية", True),
    "Blown head gasket": ("احتراق في جوان السلندر", "روح الورشة فوراً", "تكملة السواقة", True),
    "Spark plugs / ignition fault": ("مشكلة في البوجيهات أو الكويلات", "غيّر البوجيهات وافحص الكويلات", "تجاهل لمبة Check Engine", False),
    "Clogged air or fuel filter": ("انسداد في فلتر الهوا أو البنزين", "غيّر فلتر الهوا والبنزين", "تأجيل الصيانة الدورية", False),
    "Power steering fault": ("مشكلة في الباور دركسيون", "افحص زيت الباور وطلمبته", "لف الدركسيون لآخره بشكل متكرر", False),
    "Wheel alignment / tire balance": ("مشكلة في زوايا العجل أو ترصيص الإطارات", "اعمل ضبط زوايا وترصيص للإطارات", "السواقة بسرعة عالية", False),
    "Oil burning (rings / valve seals)": ("حرق زيت في المحرك", "افحص استهلاك الزيت وحالة الشنابر", "تأخير الكشف أو تغيير الزيت", False),
}

# "derived" rules create intermediate facts, "fault" rules create diagnoses
RULES = [
    {"id": "D1", "if": ["overheating", "coolant_low"], "then": "coolant_loss", "cf": 0.9, "type": "derived"},
    {"id": "D2", "if": ["rough_idle", "low_power"], "then": "engine_performance", "cf": 0.85, "type": "derived"},
    {"id": "R1", "if": ["slow_crank", "dim_lights"], "then": "Weak or dead battery", "cf": 0.85, "type": "fault"},
    {"id": "R2", "if": ["clicking_start", "dim_lights"], "then": "Weak or dead battery", "cf": 0.8, "type": "fault"},
    {"id": "R3", "if": ["battery_light", "dim_lights"], "then": "Alternator failure", "cf": 0.75, "type": "fault"},
    {"id": "R4", "if": ["clicking_start", "engine_no_crank"], "then": "Starter motor problem", "cf": 0.6, "type": "fault"},
    {"id": "R5", "if": ["squeal_brake"], "then": "Worn brake pads", "cf": 0.7, "type": "fault"},
    {"id": "R6", "if": ["grinding_brake"], "then": "Worn brake pads", "cf": 0.9, "type": "fault"},
    {"id": "R7", "if": ["brake_light", "squeal_brake"], "then": "Worn brake pads", "cf": 0.8, "type": "fault"},
    {"id": "R8", "if": ["soft_pedal", "brake_light"], "then": "Brake fluid leak / air in brakes", "cf": 0.85, "type": "fault"},
    {"id": "R9", "if": ["oil_light"], "then": "Low engine oil / engine wear", "cf": 0.8, "type": "fault"},
    {"id": "R10", "if": ["oil_light", "knocking_noise"], "then": "Low engine oil / engine wear", "cf": 0.9, "type": "fault"},
    {"id": "R11", "if": ["coolant_loss", "steam_hood"], "then": "Coolant leak", "cf": 0.9, "type": "fault"},
    {"id": "R12", "if": ["coolant_loss"], "then": "Coolant leak", "cf": 0.7, "type": "fault"},
    {"id": "R13", "if": ["overheating"], "then": "Thermostat / water pump / fan fault", "cf": 0.5, "type": "fault"},
    {"id": "R14", "if": ["overheating", "white_smoke"], "then": "Blown head gasket", "cf": 0.85, "type": "fault"},
    {"id": "R15", "if": ["coolant_loss", "white_smoke"], "then": "Blown head gasket", "cf": 0.9, "type": "fault"},
    {"id": "R16", "if": ["engine_performance", "check_engine"], "then": "Spark plugs / ignition fault", "cf": 0.85, "type": "fault"},
    {"id": "R17", "if": ["rough_idle", "check_engine"], "then": "Spark plugs / ignition fault", "cf": 0.7, "type": "fault"},
    {"id": "R18", "if": ["low_power", "high_fuel"], "then": "Clogged air or fuel filter", "cf": 0.7, "type": "fault"},
    {"id": "R19", "if": ["black_smoke", "high_fuel"], "then": "Clogged air or fuel filter", "cf": 0.8, "type": "fault"},
    {"id": "R20", "if": ["whine_steering"], "then": "Power steering fault", "cf": 0.85, "type": "fault"},
    {"id": "R21", "if": ["pulling_side"], "then": "Wheel alignment / tire balance", "cf": 0.8, "type": "fault"},
    {"id": "R22", "if": ["pulling_side", "vibration_steering"], "then": "Wheel alignment / tire balance", "cf": 0.9, "type": "fault"},
    {"id": "R23", "if": ["blue_smoke"], "then": "Oil burning (rings / valve seals)", "cf": 0.85, "type": "fault"},
]


# ---------------- User Interface ----------------
def parse_numbers(text, keys):
    chosen = []
    for part in text.replace("،", ",").split(","):
        part = part.strip()
        if part.isdigit() and 1 <= int(part) <= len(keys):
            chosen.append(keys[int(part) - 1])
    return chosen


def ask_user():
    keys = list(SYMPTOMS)
    print("الأعراض:")
    for i, k in enumerate(keys, 1):
        print(f"{i:2}. {SYMPTOMS[k]}")
    yes = parse_numbers(input("\nأرقام الأعراض الموجودة بالتأكيد (مفصولة بفاصلة): "), keys)
    maybe = parse_numbers(input("أرقام الأعراض الموجودة أحياناً: "), keys)
    facts = {k: 0.5 for k in maybe}
    facts.update({k: 1.0 for k in yes})
    return facts


# ---------------- Inference Engine ----------------
def combine(old, new):
    """Combine two positive CFs supporting the same conclusion."""
    return old + new * (1 - old)


def infer(facts):
    facts = dict(facts)
    fired, trace = set(), []
    changed = True
    while changed:  # forward chaining: repeat until nothing new fires
        changed = False
        for rule in RULES:
            if rule["id"] in fired:
                continue
            if not all(facts.get(c, 0) >= THRESHOLD for c in rule["if"]):
                continue
            premise_cf = min(facts[c] for c in rule["if"])
            result_cf = premise_cf * rule["cf"]
            facts[rule["then"]] = combine(facts.get(rule["then"], 0), result_cf)
            fired.add(rule["id"])
            trace.append((rule, premise_cf, result_cf))
            changed = True
    return facts, trace


# ---------------- Explanation Facility ----------------
def explain(fault, trace):
    print("  الأسباب:")
    for rule, premise_cf, result_cf in trace:
        if rule["then"] == fault:
            conds = " + ".join(rule["if"])
            print(f"   - {rule['id']}: IF {conds} THEN {fault} "
                  f"(rule CF {rule['cf']}, premise CF {premise_cf:.2f} => {result_cf:.2f})")


def diagnose(facts):
    facts, trace = infer(facts)
    results = sorted(
        ((f, facts[f]) for f in FAULTS if f in facts),
        key=lambda x: x[1],
        reverse=True,
    )
    return results[:3], trace


def main():
    facts = ask_user()
    results, trace = diagnose(facts)
    print("\n===== التشخيص =====")
    if not results:
        print("مفيش تشخيص واضح من الأعراض دي، يفضل فحص في ورشة.")
        return
    for fault, cf in results:
        name_ar, do, avoid, urgent = FAULTS[fault]
        print(f"\nده ممكن يكون {name_ar} بنسبة {cf * 100:.0f} في المية.")
        print(f"  تجنب: {avoid}")
        print(f"  اعمل: {do}")
        if urgent:
            print("  ⚠️ عطل خطير: تجنب السواقة لحد الفحص")
        explain(fault, trace)


if __name__ == "__main__":
    main()
