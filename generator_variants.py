"""Генератор вариантов практических работ по Python."""

import random
from pathlib import Path

FILE = Path(__file__).with_name("variants.txt")

TOPICS = {
    "1": "Условные операторы",
    "2": "Циклы",
    "3": "Списки",
    "4": "Смешанная работа",
}


def make_tasks(topic, a, b):
    """Составляет три задания по выбранной теме."""
    conditions = [
        f"Ввести два числа и вывести большее. Проверить на {a} и {b}.",
        f"Ввести число и определить, делится ли оно на {b} без остатка.",
        f"Ввести число. Вывести 'больше', если оно больше {a}, иначе 'не больше'.",
    ]
    loops = [
        f"С помощью for вывести числа от 1 до {a}.",
        f"Найти сумму чисел от 1 до {b} с помощью while.",
        f"С помощью цикла вывести таблицу умножения на {b}.",
    ]
    lists = [
        f"Создать список [{a}, {b}, {a + b}, {a - b}] и вывести максимум.",
        f"Создать список чисел от 1 до {b} и вывести только чётные.",
        f"Найти сумму элементов списка [{a}, {b}, {a + b}].",
    ]
    if topic == "1":
        return conditions
    if topic == "2":
        return loops
    if topic == "3":
        return lists
    return [conditions[0], loops[1], lists[2]]


def generate_variants(topic, count):
    """Формирует варианты с различными исходными числами."""
    numbers = random.sample(range(10, 100), count)
    lines = ["ПРАКТИЧЕСКАЯ РАБОТА ПО PYTHON", f"Тема: {TOPICS[topic]}"]
    for number, a in enumerate(numbers, start=1):
        b = a % 8 + 2
        lines.append(f"\nВариант {number}")
        for index, task in enumerate(make_tasks(topic, a, b), start=1):
            lines.append(f"{index}. {task}")
    return "\n".join(lines)


def save_variants(text):
    try:
        FILE.write_text(text, encoding="utf-8")
        print("Варианты сохранены в variants.txt.")
    except OSError:
        print("Не удалось сохранить файл.")


def show_variants():
    try:
        print("\n" + FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("Вариантов пока нет. Сначала сформируйте их.")
    except (OSError, UnicodeError):
        print("Не удалось прочитать файл.")


def main():
    while True:
        print("\n===== ГЕНЕРАТОР ВАРИАНТОВ =====")
        print("1. Сформировать варианты")
        print("2. Показать сохранённые варианты")
        print("0. Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            print("\nВыберите тему:")
            for key, name in TOPICS.items():
                print(f"{key}. {name}")
            topic = input("Номер темы: ").strip()
            if topic not in TOPICS:
                print("Такой темы нет.")
                continue
            try:
                count = int(input("Количество вариантов (1-20): "))
                if not 1 <= count <= 20:
                    print("Допустимо от 1 до 20 вариантов.")
                    continue
            except ValueError:
                print("Введите целое число.")
                continue
            text = generate_variants(topic, count)
            print("\n" + text)
            save_variants(text)
        elif choice == "2":
            show_variants()
        elif choice == "0":
            print("Работа программы завершена.")
            break
        else:
            print("Такого действия нет.")


if __name__ == "__main__":
    main()
