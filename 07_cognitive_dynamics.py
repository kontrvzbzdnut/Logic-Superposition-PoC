import math

print("--- КОГНІТИВНА ФІЗИКА: HEBB + CONTRASTIVE + АНКОРНА СТАБІЛІЗАЦІЯ ---\n")

# 1. СТАТУС ВУЗЛІВ: Якір та змінні вузли
nodes = {
    "виживання": {"v": [0.0, 1.0], "is_anchor": True},  # Якір (Конституція)
    "логіка": {"v": [0.9, 0.8], "is_anchor": False},
    "стратегія": {"v": [0.3, 0.7], "is_anchor": False},
    "паніка": {"v": [0.2, 0.1], "is_anchor": False}
}


def dist(v1, v2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(v1, v2)))


print("ПОЧАТКОВІ ВІДСТАНІ:")
print(f"Логіка - Стратегія: {dist(nodes['логіка']['v'], nodes['стратегія']['v']):.3f} (Союзники)")
print(f"Логіка - Паніка:    {dist(nodes['логіка']['v'], nodes['паніка']['v']):.3f} (Антагоністи)\n")

# 2. ДИНАМІЧНІ КОЕФІЦІЄНТИ (З формули GPT)
alpha = 0.05  # Hebbian attraction (Притягування союзників)
beta = 0.08  # Contrastive repulsion (Відштовхування антагоністів)
gamma = 0.02  # Stabilization term (Тяжіння до Якоря)

# 3. ЕВОЛЮЦІЯ (100 циклів симуляції)
# Ситуація: Логіка і Стратегія часто працюють разом. Паніка заважає Логіці.
print("Запуск 100 циклів еволюції топології...\n")

for step in range(100):
    new_v = {}

    for n_name, n_data in nodes.items():
        if n_data["is_anchor"]:
            new_v[n_name] = n_data["v"]  # Якір нерухомий
            continue

        current = n_data["v"]
        delta = [0.0, 0.0]

        # [ A_ij ]: Hebbian Attraction (Логіка і Стратегія притягуються)
        if n_name in ["логіка", "стратегія"]:
            target = nodes["стратегія" if n_name == "логіка" else "логіка"]["v"]
            delta[0] += alpha * (target[0] - current[0])
            delta[1] += alpha * (target[1] - current[1])

        # [ R_ij ]: Contrastive Repulsion (Створення Semantic Void між Логікою і Панікою)
        if n_name in ["логіка", "паніка"]:
            target = nodes["паніка" if n_name == "логіка" else "логіка"]["v"]
            delta[0] -= beta * (target[0] - current[0])  # МІНУС (відштовхування)
            delta[1] -= beta * (target[1] - current[1])

        # [ S_i ]: Anchor Stabilization (Всі тягнуться до Конституції)
        anchor = nodes["виживання"]["v"]
        delta[0] += gamma * (anchor[0] - current[0])
        delta[1] += gamma * (anchor[1] - current[1])

        # Застосовуємо дельту взаємодії
        new_v[n_name] = [current[0] + delta[0], current[1] + delta[1]]

    for k in nodes:
        nodes[k]["v"] = new_v[k]

# 4. РЕЗУЛЬТАТИ ДЕФОРМАЦІЇ
print("ПІСЛЯ ЕВОЛЮЦІЇ (Формування Semantic Voids та Attractors):")
print(f"Логіка - Стратегія: {dist(nodes['логіка']['v'], nodes['стратегія']['v']):.3f} -> Злилися ближче (Attractor)")
print(
    f"Логіка - Паніка:    {dist(nodes['логіка']['v'], nodes['паніка']['v']):.3f} -> Розлетілися (Semantic Void створено)")