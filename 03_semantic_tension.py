import json

print("--- RUNTIME SEMANTIC COMPILER: СУПЕРПОЗИЦІЯ СМИСЛІВ ---\n")

# ЕТАП 1: Статичний Граф (Наші Семантичні Атоми)
# Вони перебувають у суперпозиції (сплять), поки немає контексту
SEMANTIC_NODES = {
    "терпіння": {
        "trigger_rules": {"max_emotion": 0.4, "min_time_delta": 100},
        "suppresses": ["імпульсивність", "паніка"],
        "base_weight": 0.8
    },
    "імпульсивність": {
        "trigger_rules": {"min_emotion": 0.7, "max_time_delta": 50},
        "suppresses": ["логіка", "терпіння"],
        "base_weight": 0.9
    },
    "логіка": {
        "trigger_rules": {"max_emotion": 0.3},
        "amplifies": ["терпіння"],
        "base_weight": 0.7
    }
}

# ЕТАП 2: Спостереження (Контекст)
# Зміни ці цифри, і результат колапсу буде зовсім іншим!
context = {
    "observer": "stoic",
    "emotion": 0,  # Низька емоція
    "time_delta": 150  # Багато часу на роздуми
}

print(f"Контекст Спостереження: {context}\n")


# ЕТАП 3 та 4: Context Interpreter & Semantic Tension (Напруга і Колапс)
def collapse_semantic_graph(ctx, nodes):
    active_nodes = {}

    # 1. Первинна активація (хто взагалі прокинувся?)
    for node_name, data in nodes.items():
        rules = data["trigger_rules"]
        # Перевіряємо правила активації
        emotion_ok = ("max_emotion" in rules and ctx["emotion"] <= rules["max_emotion"]) or \
                     ("min_emotion" in rules and ctx["emotion"] >= rules["min_emotion"]) or \
                     ("max_emotion" not in rules and "min_emotion" not in rules)

        time_ok = ("min_time_delta" in rules and ctx["time_delta"] >= rules["min_time_delta"]) or \
                  ("max_time_delta" in rules and ctx["time_delta"] <= rules["max_time_delta"]) or \
                  ("min_time_delta" not in rules and "max_time_delta" not in rules)

        if emotion_ok and time_ok:
            active_nodes[node_name] = data["base_weight"]

    # 2. Семантична Напруга (Вузли конфліктують)
    final_nodes = active_nodes.copy()
    for node, weight in active_nodes.items():
        # Пригнічення
        if "suppresses" in nodes[node]:
            for target in nodes[node]["suppresses"]:
                if target in final_nodes:
                    final_nodes[target] -= 0.5  # Знижуємо вагу конкурента
        # Підсилення
        if "amplifies" in nodes[node]:
            for target in nodes[node]["amplifies"]:
                if target in final_nodes:
                    final_nodes[target] += 0.3  # Підсилюємо союзника

    # Відкидаємо мертві вузли (вага <= 0)
    return {k: round(v, 2) for k, v in final_nodes.items() if v > 0}


# Виконуємо колапс
collapsed_state = collapse_semantic_graph(context, SEMANTIC_NODES)

# ЕТАП 5: Renderer (Трансляція у зрозумілий вигляд)
print("Результат Колапсу (Активований Семантичний Стан):")
print(json.dumps(collapsed_state, ensure_ascii=False, indent=2))

if "терпіння" in collapsed_state and "логіка" in collapsed_state:
    print(
        "\n[RENDERER TEXT]: Суб'єкт аналізує ситуацію. Рішення буде прийнято після збору всіх даних. Жодних різких рухів.")
elif "імпульсивність" in collapsed_state:
    print("\n[RENDERER TEXT]: Суб'єкт діє миттєво, керуючись емоціями! Атака!")