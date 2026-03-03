class Menu:
    def __init__(self):
        self.name = ""
        self.price = 0.0
        self.prep_time = ""
        self.hours = 0
        self.minutes = 0


if __name__ == "__main__":
    input_str = input("Введите строку (формат: Меню:\"Название\" цена чч:мм): ")

    parts = input_str.split()
    if len(parts) < 4:
        print("Ошибка: недостаточно данных")
    else:
        obj_type = parts[0]

        if obj_type.lower() == "меню":
            menu = Menu()

            start = input_str.find('"') + 1
            end = input_str.find('"', start)

            if start == 0 or end == -1:
                print("Ошибка: название должно быть в кавычках")
            else:
                menu.name = input_str[start:end]

                after_quote = input_str[end + 1:].split()

                if len(after_quote) >= 2:
                    menu.price = float(after_quote[0])

                    time_str = after_quote[1]

                    if ':' in time_str:
                        menu.prep_time = time_str
                        h, m = map(int, time_str.split(':'))
                        menu.hours = h
                        menu.minutes = m

                        print("\n--- Объект создан ---")
                        print(f"Тип: Меню")
                        print(f"Название: {menu.name}")
                        print(f"Цена: {menu.price}")
                        print(f"Время приготовления: {menu.prep_time} ")
                    else:
                        print(f"Ошибка: время должно быть в формате чч:мм (получено: {time_str})")
                else:
                    print("Ошибка: не хватает цены или времени")