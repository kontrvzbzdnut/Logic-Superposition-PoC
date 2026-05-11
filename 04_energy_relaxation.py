import math
import time

print("--- СЕМАНТИЧНА ФІЗИКА: МІНІМІЗАЦІЯ НАПРУГИ ---\n")

# 1. Вузли та їхні початкові стани (Суперпозиція: всі активні наполовину)
# a = активація (0.0 - 1.0), b = внутрішня схильність (bias)
nodes = {
    "терпіння": {"a": 0.5, "b": 0.0},
    "імпульсивність": {"a": 0.5, "b": 0.0},
    "логіка": {"a": 0.5, "b": 0.0},
    "страх": {"a": 0.5, "b": 0.0}
}

# 2. Сила зв'язків (W)
# Позитивні = підсилюють один одного, Негативні = конфліктують (супресія)
weights = {
    ("терпіння", "логіка"): 0.8,
    ("терпіння", "імпульсивність"): -0.9,
    ("страх", "імпульсивність"): 0.6,
    ("страх", "логіка"): -0.5,
    ("імпульсивність", "логіка"): -0.8
}


def get_weight(n1, n2):
    return weights.get((n1, n2), weights.get((n2, n1), 0.0))


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


# 3. КОНТЕКСТ (Впорскування енергії ззовні: c_i)
# Зміни контекст, і система схлопнеться в інший стан!
context_injection = {
    "терпіння": 0.0,
    "імпульсивність": 0.0,
    "логіка": 1.5,
    "страх": 0.0  # Контекст: Спостерігач наляканий
}


# 4. ДИНАМІКА КОЛАПСУ (Ітеративна релаксація)
def collapse_network(nodes, context, threshold=0.01, max_steps=20):
    print("Початок стабілізації...\n")

    for step in range(max_steps):
        max_change = 0.0
        new_activations = {}

        # Рахуємо новий стан для кожного вузла
        for i in nodes:
            # Сума впливів від сусідів
            sum_influences = sum(get_weight(i, j) * nodes[j]["a"] for j in nodes if i != j)

            # Рівняння динаміки: a_i(t+1) = sigmoid( sum(w*a) + bias + context )
            energy_input = sum_influences + nodes[i]["b"] + context.get(i, 0.0)
            new_a = sigmoid(energy_input)

            # Наскільки змінився стан?
            change = abs(new_a - nodes[i]["a"])
            if change > max_change:
                max_change = change

            new_activations[i] = new_a

        # Оновлюємо стани
        for i in nodes:
            nodes[i]["a"] = new_activations[i]

        # Виводимо поточний стан системи (Напруга)
        state_str = ", ".join([f"{k}: {v:.2f}" for k, v in nodes.items()])
        print(f"Ітерація {step + 1}: [{state_str}] (Зміна: {max_change:.3f})")

        # Умова зупинки (dE/dt -> 0)
        if max_change < threshold:
            print("\n>>> СИСТЕМА ДОСЯГЛА ЛОКАЛЬНОГО МІНІМУМУ ЕНЕРГІЇ. КОЛАПС ЗАВЕРШЕНО. <<<")
            break

    return nodes


# Запускаємо симуляцію
final_state = collapse_network(nodes, context_injection)

print("\nАКТИВОВАНІ СМИСЛИ (Атракторний стан):")
for k, v in final_state.items():
    if v > 0.6:  # Поріг активації
        print(f"- {k.upper()} ({v:.2f})")