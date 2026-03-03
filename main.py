class Menu:
    def __init__(self):
        self.name = ""
        self.price = 0.0
        self.prep_time = ""
        self.hours = 0
        self.minutes = 0


def add_menu_item(menu_list):
    """Функция для добавления нового элемента в меню"""
    print("\n--- Добавление нового блюда ---")
    input_str = input("Введите строку (формат: Меню:\"Название\" цена чч:мм): ")

    parts = input_str.split()
    if len(parts) < 4:
        print("❌ Ошибка: недостаточно данных")
        return

    obj_type = parts[0]
    if obj_type.lower() != "меню":
        print("❌ Ошибка: должен быть тип 'Меню'")
        return

    menu_item = Menu()

    # Поиск названия в кавычках
    start = input_str.find('"') + 1
    end = input_str.find('"', start)

    if start == 0 or end == -1:
        print("❌ Ошибка: название должно быть в кавычках")
        return

    menu_item.name = input_str[start:end]

    # Всё, что после кавычек
    after_quote = input_str[end + 1:].split()

    if len(after_quote) < 2:
        print("❌ Ошибка: не хватает цены или времени")
        return

    # Обработка цены
    try:
        menu_item.price = float(after_quote[0])
    except ValueError:
        print("❌ Ошибка: цена должна быть числом")
        return

    # Обработка времени
    time_str = after_quote[1]
    if ':' not in time_str:
        print(f"❌ Ошибка: время должно быть в формате чч:мм (получено: {time_str})")
        return

    menu_item.prep_time = time_str
    h, m = map(int, time_str.split(':'))
    menu_item.hours = h
    menu_item.minutes = m

    # Добавляем в список
    menu_list.append(menu_item)
    print(f"\n✅ Блюдо \"{menu_item.name}\" успешно добавлено!")


def show_all_menu(menu_list):
    """Функция для вывода всех элементов меню"""
    if not menu_list:
        print("\n📭 Меню пусто. Добавьте элементы.")
        return

    print("\n" + "=" * 60)
    print("🍽️  ТЕКУЩЕЕ МЕНЮ")
    print("=" * 60)

    total_price = 0
    for i, item in enumerate(menu_list, 1):
        print(f"\n--- Блюдо {i} ---")
        print(f"   Название: {item.name}")
        print(f"   Цена: {item.price} ₽")
        print(f"   Время приготовления: {item.prep_time}")
        total_price += item.price

    print("-" * 60)
    print(f"💰 Всего блюд: {len(menu_list)}")
    print(f"💰 Общая стоимость: {total_price} ₽")
    print("=" * 60)


def main():
    """Главная функция программы"""
    menu_items = []  # Список для хранения всех объектов Menu

    while True:
        print("\n" + "=" * 60)
        print("🍴 ГЛАВНОЕ МЕНЮ ПРОГРАММЫ")
        print("=" * 60)
        print("1. ➕ Добавить элемент меню")
        print("2. 📋 Показать всё меню")
        print("3. 🚪 Выход")
        print("-" * 60)

        choice = input("Выберите действие (1-3): ").strip()

        if choice == "1":
            add_menu_item(menu_items)

        elif choice == "2":
            show_all_menu(menu_items)

        elif choice == "3":
            print("\n👋 Программа завершена. До свидания!")
            break

        else:
            print("❌ Ошибка: выберите 1, 2 или 3")


if __name__ == "__main__":
    main()