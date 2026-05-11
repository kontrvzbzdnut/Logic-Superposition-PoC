import math

print("--- LATENT SPACE: ВПЛИВ КОНТЕКСТУ НА СЕМАНТИЧНЕ ПОЛЕ ---\n")

# 1. ВЕКТОРНІ ПРЕДСТАВЛЕННЯ (Embeddings)
# Кожен вузол має свої координати в 3D-просторі значень: [Агресія, Логіка, Емпатія]
nodes = {
    "терпіння": [0.1, 0.9, 0.5],
    "імпульсивність": [0.9, 0.1, 0.1],
    "стратегія": [0.3, 0.9, 0.2],
    "лють": [1.0, 0.0, 0.0]
}

# 2. КОНТЕКСТНІ ВЕКТОРИ (Latent Vector Z)
# Замість слів, контекст теж перетворюється на координати у цьому ж просторі.
# Контекст А: Спокійна обстановка, час на роздуми
context_z_peace = [0.0, 0.8, 0.6]

# Контекст Б: Раптова засідка, загроза життю
context_z_ambush = [0.9, 0.2, 0.0]


# 3. ПРОЕКЦІЯ (Cosine Similarity)
def cosine_similarity(v1, v2):
    """Рахує, наскільки два вектори 'дивляться' в один бік (від -1 до 1)"""
    dot_product = sum(a * b for a, b in zip(v1, v2))
    magnitude1 = math.sqrt(sum(a * a for a in v1))
    magnitude2 = math.sqrt(sum(b * b for b in v2))
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    return dot_product / (magnitude1 * magnitude2)


def calculate_field_perturbation(context_name, context_vector, nodes):
    print(f"\n[ СПОСТЕРЕЖЕННЯ ]: {context_name}")
    print(f"Вектор Z: {context_vector}")
    print("-" * 40)

    injections = {}
    for node_name, node_vector in nodes.items():
        # Ось вона - деформація поля! c_i = cos(v_i, z)
        c_i = cosine_similarity(node_vector, context_vector)
        injections[node_name] = c_i

        # Візуалізація резонансу
        bar = "█" * int(max(0, c_i) * 20)
        print(f"{node_name.ljust(15)} | Резонанс: {c_i:+.2f} | {bar}")

    return injections


# Запускаємо симуляцію для двох різних світів
c_i_peace = calculate_field_perturbation("Спокійна обстановка", context_z_peace, nodes)
c_i_ambush = calculate_field_perturbation("Засідка бандитів", context_z_ambush, nodes)

print("\n>>> Зверніть увагу: Немає жодного правила 'IF'. Система САМА вирахувала, ")
print(">>> що в 'Засідці' Лють та Імпульсивність отримують максимальний заряд енергії (Резонанс),")
print(">>> а Терпіння — мінімальний. Цей резонанс (c_i) далі йде у формулу енергетичного колапсу.")