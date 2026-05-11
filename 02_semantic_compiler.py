import hashlib
import random
import json

# 1. RULES ENGINE (Базові правила та словники)
# Це наша єдина "база даних", яка важить байти, але може описати тисячі варіацій.
RULES = {
    "archetypes": ["Дослідник", "Охоронець", "Торговець", "Відступник"],
    "motivations": ["знайти істину", "захистити слабких", "накопичити ресурси", "сховати таємницю"],
    "locations": ["Кристальна Вежа", "Неоновий Ринок", "Забуті Руїни", "Сектор 7"],
    "relations": ["готовий до співпраці з", "вороже налаштований до", "підозрює", "ігнорує"]
}


# 2. CONTEXT INTERPRETER (Перетворювач контексту на Seed)
def create_seed_from_context(context_dict):
    """Бере контекст і перетворює його на унікальне, детерміноване число (Хеш)"""
    # Сортуємо контекст, щоб порядок ключів не ламав хеш
    context_str = json.dumps(context_dict, sort_keys=True)
    # Створюємо SHA-256 хеш (як у блокчейні)
    hash_obj = hashlib.sha256(context_str.encode('utf-8'))
    # Перетворюємо хеш на число
    return int(hash_obj.hexdigest(), 16)


# 3. COLLAPSE FUNCTION (Колапс у логічний вузол)
def generate_node(context):
    seed = create_seed_from_context(context)
    # ВАЖЛИВО: Ми фіксуємо "рандом" цим сідом.
    # Один і той самий сід ЗАВЖДИ видасть один і той самий результат.
    random.seed(seed)

    # Генерація (схлопування) семантичної структури
    node = {
        "node_id": f"ID-{str(seed)[:8]}",  # Унікальний ID, який залежить від контексту
        "entity_type": random.choice(RULES["archetypes"]),
        "origin": random.choice(RULES["locations"]),
        "core_motivation": random.choice(RULES["motivations"]),
        # Логічна прив'язка до спостерігача
        "reaction_to_observer": f'{random.choice(RULES["relations"])} [{context["observer_role"]}]'
    }
    return node


# ==========================================
# 4. ЕМУЛЯЦІЯ: СПОСТЕРЕЖЕННЯ І КОНТЕКСТ
# ==========================================

print("--- СУПЕРПОЗИЦІЯ ЛОГІКИ: СЕМАНТИЧНИЙ КОЛАПС ---\n")

# Спостереження А: Гравець прийшов торгувати
context_A = {"coordinates": "X:15, Y:88", "observer_role": "Гравець", "intent": "Торгівля"}
print("Контекст А:", context_A)
print("Результат:", json.dumps(generate_node(context_A), ensure_ascii=False, indent=2), "\n")

# Спостереження Б: Бандит прийшов на ТІ САМІ координати з метою атаки
# Контекст змінився лише на пару слів.
context_B = {"coordinates": "X:15, Y:88", "observer_role": "Бандит", "intent": "Атака"}
print("Контекст Б:", context_B)
print("Результат:", json.dumps(generate_node(context_B), ensure_ascii=False, indent=2), "\n")

# Спостереження В: Той самий гравець повернувся на те саме місце через 100 годин гри
# Контекст ІДЕНТИЧНИЙ до Контексту А.
context_C = {"coordinates": "X:15, Y:88", "observer_role": "Гравець", "intent": "Торгівля"}
print("Контекст В (Копія А):", context_C)
print("Результат:", json.dumps(generate_node(context_C), ensure_ascii=False, indent=2))