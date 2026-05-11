import turtle
import time

# 1. КОНТЕКСТ СПОСТЕРЕЖЕННЯ
# Беремо точний системний час до мікросекунд. Це наш унікальний тригер.
moment_of_observation = int(time.time() * 1000000)

# 2. СУПЕРПОЗИЦІЯ ЛОГІКИ
# Формула бере контекст і визначає правила, за якими розгорнеться простір.
# Ми не хардкодимо жодного пікселя!
base_sides = (moment_of_observation % 5) + 3      # Кількість граней (від 3 до 7)
angle_shift = (moment_of_observation % 45)        # Зміщення кута (створює закручування)
iterations = (moment_of_observation % 100) + 100  # Складність (скільки "бітів" згенерувати)

# 3. ЕМУЛЯЦІЯ (Колапс у фізичний вимір екрану)
# Налаштовуємо "емулятор"
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Суперпозиція Логіки: Колапс Геометрії")

pen = turtle.Turtle()
pen.speed(0)  # Максимальна швидкість малювання
pen.color("cyan")
pen.pensize(1)

# Логіка починає генерувати "біти" прямо в момент виконання
for i in range(iterations):
    pen.forward(i * 2)  # Довжина лінії зростає з кожним кроком
    # Кут повороту залежить виключно від того, коли ти запустив код
    pen.right((360 / base_sides) + angle_shift)

print(f"Сформовано за правилами мікросекунди: {moment_of_observation}")
print(f"Граней: {base_sides}, Зміщення кута: {angle_shift}, Ітерацій: {iterations}")

# Клік по екрану, щоб закрити
screen.exitonclick()