from knowledge_base import RULES, QUESTIONS, CATEGORIES


class InferenceEngine:
    def __init__(self):
        self.car_profile = None
        self.facts = set()
        self.asked = set()
        self.triggered_rules = []          # dict с rule_id, diagnosis, weight, ...
        self.candidate_symptoms = []
        self.mode = "category"             # "category" | "all"

    # ---------- СЕССИЯ ----------
    def start_session(self, car_profile, category_id):
        self.car_profile = car_profile
        self.facts.clear()
        self.asked.clear()
        self.triggered_rules.clear()
        self.candidate_symptoms = self._build_symptom_queue([category_id])
        self.mode = "category"

    def confidence_level(self, weight):
        """Возвращает (level, label) для отображения в UI."""
        if weight >= 7.0:
            return "high", "Высокая вероятность"
        elif weight >= 4.0:
            return "medium", "Средняя вероятность"
        else:
            return "low", "Низкая вероятность (требует проверки)"

    def switch_to_all(self):
        """Расширяет очередь вопросами из всех категорий."""
        remaining = self._build_symptom_queue(list(CATEGORIES.keys()))
        for sym in remaining:
            if sym not in self.candidate_symptoms:
                self.candidate_symptoms.append(sym)
        self.mode = "all"

    def has_more_questions(self):
        return any(s not in self.asked for s in self.candidate_symptoms)

    # ---------- ВОПРОСЫ ----------
    def _build_symptom_queue(self, category_ids):
        queue, seen = [], set()
        for cat in category_ids:
            for sym in CATEGORIES[cat]["symptoms"]:
                if sym in seen:
                    continue
                if self._symptom_applicable(sym):
                    queue.append(sym)
                    seen.add(sym)
        return queue

    def _symptom_applicable(self, symptom):
        return self._check_conditions(QUESTIONS[symptom].get("applicable", {}))

    def get_next_question(self):
        for sym in self.candidate_symptoms:
            if sym not in self.asked:
                return sym, QUESTIONS[sym]["text"]
        return None

    def add_fact(self, symptom, value):
        self.asked.add(symptom)
        if value:
            self.facts.add(symptom)

    # ---------- ПРАВИЛА ----------
    def evaluate_rules(self):
        active_ids = {r["rule_id"] for r in self.triggered_rules}
        for rule in RULES:
            if rule["id"] in active_ids:
                continue
            if not self._check_conditions(rule.get("applicable", {})):
                continue
            if not all(s in self.facts for s in rule["symptoms"]):
                continue

            weight = rule["weight"]
            notes = []
            if rule.get("wear_related") and self.car_profile.mileage > 150000:
                weight *= 1.15
                notes.append("увеличенный пробег усиливает вероятность")
            related = rule.get("related_parts", [])
            if related:
                mult = self.car_profile.parts_replaced_within(related)
                if mult < 1.0:
                    weight *= mult
                    notes.append(f"узел недавно заменён — вероятность снижена (×{mult})")

            self.triggered_rules.append({
                "rule_id": rule["id"],
                "diagnosis": rule["diagnosis"],
                "recommendation": rule["recommendation"],
                "weight": round(weight, 2),
                "matched_symptoms": rule["symptoms"],
                "notes": notes,
            })

    def get_results(self):
        return sorted(self.triggered_rules, key=lambda x: x["weight"], reverse=True)

    # ---------- УТИЛИТЫ ----------
    def _check_conditions(self, cond):
        if not cond:
            return True
        for attr, allowed in cond.items():
            if attr == "year_min":
                if self.car_profile.year < allowed:
                    return False
            elif attr == "year_max":
                if self.car_profile.year > allowed:
                    return False
            else:
                if getattr(self.car_profile, attr, None) not in allowed:
                    return False
        return True

    def answered_summary(self):
        """Возвращает список (вопрос, ответ) для отчёта."""
        out = []
        for sym in self.candidate_symptoms:
            if sym in self.asked:
                out.append((QUESTIONS[sym]["text"], sym in self.facts))
        return out