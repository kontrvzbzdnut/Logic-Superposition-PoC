import math

print("--- СЕМАНТИЧНА ЕВОЛЮЦІЯ ТА ЯКОРІ (Hebbian Dynamics) ---\n")

# 1. СТАТУС ВУЗЛІВ: Якорі (is_anchor = True) не змінюють свої координати.
# Це наша "Конституція Логіки".
nodes = {
    "виживання": {"vector": [1.0, 0.0], "is_anchor": True},  # Абсолютний якір
    "агресія": {"vector": [0.8, 0.2], "is_anchor": False},
    "захист": {"vector": [0.2, 0.8], "is_anchor": False},
    "мир": {"vector": [0.0, 1.0], "is_anchor": True}  # Абсолютний якір
}


def distance(v1, v2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(v1, v2)))


print("ПОЧАТКОВА ТОПОЛОГІЯ (Відстань до Якоря 'Виживання'):")
print(f"Агресія: {distance(nodes['агресія']['vector'], nodes['виживання']['vector']):.3f}")
print(f"Захист:  {distance(nodes['захист']['vector'], nodes['виживання']['vector']):.3f}\n")

# 2. ДИНАМІКА НАВЧАННЯ (Еволюція після колапсу)
# Припустимо, в багатьох симуляціях (боях) "Захист" і "Виживання" постійно активувалися разом.
# За правилом Хебба (Hebbian learning): "Neurons that fire together, wire together".

learning_rate = 0.1
co_activations = 50  # Кількість успішних колапсів, де вони спрацювали разом

print(f"Симуляція: {co_activations} циклів ко-активації 'Захист' та 'Виживання'...\n")

for _ in range(co_activations):
    anchor_vec = nodes["виживання"]["vector"]
    target_vec = nodes["захист"]["vector"]

    # Вектор тяжіння (Захист тягнеться до Виживання)
    pull = [(a - t) * learning_rate for a, t in zip(anchor_vec, target_vec)]

    # ОНОВЛЕННЯ ТОПОЛОГІЇ (Якір стоїть на місці, Змінний вузол рухається)
    nodes["захист"]["vector"] = [t + p for t, p in zip(target_vec, pull)]

# 3. РЕЗУЛЬТАТ
print("НОВА ТОПОЛОГІЯ (Після еволюції):")
print(f"Агресія: {distance(nodes['агресія']['vector'], nodes['виживання']['vector']):.3f} (Залишилась на місці)")
print(f"Захист:  {distance(nodes['захист']['vector'], nodes['виживання']['vector']):.3f} (Наблизився до якоря!)")

print("\n>>> ВИСНОВОК: Топологія графа змінилася на основі досвіду (Dynamics).")
print(">>> 'Захист' тепер семантично ближчий до 'Виживання'. Але 'Виживання' (Якір) ")
print(">>> не зрушило ні на міліметр, запобігаючи хаосу (Semantic Drift).")