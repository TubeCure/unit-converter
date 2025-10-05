def convert_length(value, from_unit, to_unit):
    conversions = {
        'meters': {'meters': 1, 'feet': 3.28084},
        'feet': {'meters': 0.3048, 'feet': 1}
    }
    return value * conversions[from_unit][to_unit]

def convert_mass(value, from_unit, to_unit):
    conversions = {
        'kilograms': {'kilograms': 1, 'pounds': 2.20462},
        'pounds': {'kilograms': 0.453592, 'pounds': 1}
    }
    return value * conversions[from_unit][to_unit]

def convert_volume(value, from_unit, to_unit):
    conversions = {
        'liters': {'liters': 1, 'gallons': 0.264172},
        'gallons': {'liters': 3.78541, 'gallons': 1}
    }
    return value * conversions[from_unit][to_unit]

def main():
    print("Конвертер единиц измерения")
    print("Типы: 1 - Длина (meters/feet), 2 - Масса (kilograms/pounds), 3 - Объем (liters/gallons)")
    
    try:
        type_choice = int(input("Выберите тип конверсии (1-3): "))
        if type_choice not in [1, 2, 3]:
            print("Ошибка: Неверный тип.")
            return

        value = float(input("Введите значение: "))
        if value < 0:
            print("Ошибка: Значение не может быть отрицательным.")
            return

        if type_choice == 1:
            units = ['meters', 'feet']
            conversion_func = convert_length
        elif type_choice == 2:
            units = ['kilograms', 'pounds']
            conversion_func = convert_mass
        else:
            units = ['liters', 'gallons']
            conversion_func = convert_volume

        print(f"Доступные единицы: {', '.join(units)}")
        from_unit = input("Исходная единица: ").lower()
        to_unit = input("Целевая единица: ").lower()

        if from_unit not in units or to_unit not in units:
            print("Ошибка: Неверная единица измерения.")
            return

        result = conversion_func(value, from_unit, to_unit)
        print(f"{value:.2f} {from_unit} = {result:.2f} {to_unit}")

    except ValueError:
        print("Ошибка: Введите корректные числовые значения.")

if __name__ == "__main__":
    main()
