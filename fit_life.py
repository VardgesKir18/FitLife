# Проект FitLife - MVP версия 1.0
daily_water_intake = 30
from_ml_to_l = 1000
print('Мы рады приветствовать Вас в нашей сети фитнесс-залов FitLife!')
print('Для работы, просим Вас заполнить анкету')
print('Для получения данных по весу и росту, можете обратиться на ресепшн')

# 1. Знакомство
# TODO: Спроси у пользователя имя и сохрани в переменную user_name
user_name = input('Ваше имя?').strip().capitalize()
# TODO: Спроси возраст и сохрани в user_age (не забудь преобразовать в число)
while True:
    try:
        user_age = int(input('Сколько Вам полных лет?'))
        break
    except ValueError:
        print('Ошибка:требуется ввести целое число!')

# 2. Сбор данных
# TODO: Запроси вес (в кг) и сохрани в user_weight (тип float)
while True:
    try:
        user_weight = float(input('Ваш вес (в кг)?').replace(',', '.'))
        break
    except ValueError:
        print('Ошибка:требуется ввести число, а не текст!')
# TODO: Запроси рост (в метрах, например 1.75) и сохрани в user_height (float)
while True:
    try:
        user_height = float(input('Ваш рост (в метрах)?').replace(',', '.'))
        break
    except ValueError:
        print('Ошибка:требуется ввести число, а не текст!')

# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
# TODO: Расчет ИМТ с округлением:
bmi = round(user_weight / (user_height ** 2), 1)
# Рассчет нормы потребления воды в литрах:
water_needed = user_weight * daily_water_intake / from_ml_to_l

# 4. Вывод красивого результата
# TODO:Используй f-строку, чтобы вывести приветствие, например: "Привет, Иван!"
# TODO:Выведи возраст, ИМТ (округленный до 1 знака) и норму воды.
print('-' * 50)
print(f'Добрый день, {user_name}!')
print(f'Ваш возраст {user_age} лет')
print(f'Ваш ИМТ {bmi}')
print(f'Ваша норма потребления воды {water_needed:.1f} л. в день')
print('Расчет окончен. Будьте здоровы!')
