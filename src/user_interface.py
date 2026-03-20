

def greeting() -> None:
    """Приветствие"""
    print()
    print("Добро пожаловать")


def main_menu() -> int:
    """Главное меню взаимодействия с пользователем"""
    while True:
        print()
        print("Выберите желаемое действие:")
        print("1 - Отправить запрос по всем интересующим компаниям")
        print("2 - Отправить запрос по некоторым интересующим компаниям")
        print("0 - Завершение работы")
        try:
            user_input = int(input("Ввод: "))
            if 0 <= user_input <= 8:
                return user_input
        except ValueError:
            print("Вы должны выбрать число из предложенных в меню!")


def database_question() -> bool | None:
    """Удалить существующую базу, или выбрать другое имя"""
    print()
    print("База данных с таким именем существует. Если вы продолжите она будет удалена")
    print("Продолжить? y/n")
    while True:
        user_input = str(input("Ввод: ")).strip().lower()
        if user_input in ("y", "n"):
            if user_input == "y":
                return True
            else:
                return False
        else:
            print("Ошибка ввода")
            continue


def db_manager_menu() -> int:
    """Меню работы с классом DBManager"""
    while True:
        print()
        print("1 - Получить список всех компаний и количество вакансий у каждой компании")
        print("""2 - Получить список всех вакансий в формате: 
        название компании, вакансии, зарплата и ссылка на вакансию""")
        print("3 - Получить среднюю зарплату по вакансиям")
        print("4 - Получить список всех вакансий, у которых зарплата выше средней по всем вакансиям")
        print("5 - Получить список всех вакансий, в названии которых содержатся слова для поиска, например python")
        print("0 - Выбрать другую компанию или базу данных")
        print()
        try:
            user_input = int(input("Ввод: "))
            if 0 <= user_input <= 5:
                return user_input
        except ValueError:
            print("Вы должны выбрать число из предложенных в меню!")


def db_menu() -> int:
    """Предупреждение об имени БД. Меню"""
    while True:
        print("1 - Задать имя базы данных")
        print("2 - Завершить работу")
        print()
        try:
            user_input = int(input("Ввод: "))
            if 1 <= user_input <= 2:
                return user_input
            else:
                print("Вы должны выбрать число из предложенных в меню!")

        except ValueError:
            print("Вы должны выбрать число из предложенных в меню!")


def name_for_database() -> str | None:
    """Пользователь выбирает имя для базы данных"""
    print()
    print("Выберите имя для базы данных")
    print("Если база данных с таким именем уже существует, она будет удалена")
    print("0 - отмена")
    while True:
        try:
            user_input = input("Ввод: ").lower().strip()

            if user_input == '0':
                print("Операция отменена")
                return None

            if not user_input:
                print("Введите корректное название для базы данных")
                continue
            return user_input

        except KeyboardInterrupt:
            print("\nОперация отменена пользователем")
        except EOFError:
            print("\nОшибка ввода")


def number_of_page() -> int | None:
    """Количество страниц для получения с сайта"""
    print()
    print("Какое количество страниц получить с сайта?")
    while True:
        try:
            user_input = int(input("Ввод: "))
            if 0 < user_input <= 50:
                return user_input
        except ValueError:
            print("Выберите количество страниц от 1 до 50")


def choosing_a_company() -> int:
    """Предоставляет выбор, если пользователь хочет получить вакансии только по одной компании"""
    companies = {
        1: "Яндекс",
        2: "Ozon",
        3: "М.Видео-Эльдорадо",
        4: "Сбер",
        5: "VK",
        6: "Магнит",
        7: "Контур",
        8: "Авито",
        9: "Skyeng",
        10: "КРОК",
    }
    while True:
        print()
        print("Выберите компанию:")
        for key, value in companies.items():
            print(f"{key} - {value}")
        try:
            user_input = int(input("Ввод: "))
            if 1 <= user_input <= 10:
                print()
                print(f"Вы выбрали компанию {companies[user_input]}")
                return user_input
        except ValueError:
            print("Вы должны выбрать число из предложенных в меню!")


def get_user_keyword() -> str | None:
    """Получает от пользователя ключевое слово для поиска по вакансиям"""
    print()
    print("Введите слово для поиска вакансий")
    user_input = input("Ввод: ").lower().strip()
    if not user_input:
        return None
    else:
        return user_input


def output_processing_companies_and_vacancies_count(data):
    """Генератор для форматирования списка компаний и количества вакансий"""
    for key, value in data:
        yield f"\nКомпания {key} - {value} вакансий"
        yield "=" * 30


def output_processing_get_all_vacancies(data):
    """Генератор для форматирования всех вакансий"""
    for v_name, c_name, salary_from, salary_to, url in data:
        yield f"\nВакансия: {v_name}"
        yield f"Компания: {c_name}"

        if salary_from or salary_to:
            salary = (
                f"от {salary_from} до {salary_to}"
                if salary_from and salary_to
                else f"от {salary_from}" if salary_from else f"до {salary_to}"
            )
        else:
            salary = "не указана"
        yield f"Зарплата: {salary}"

        yield f"Ссылка на компанию: {url}"
        yield "=" * 30


def output_processing_get_avg_salary(data):
    """Генератор для форматирования средней зарплаты по вакансиям"""
    for value, currency in data:
        curr = currency if currency else "не указана"
        yield f"\nВ валюте {curr} средняя зарплата {value}"
        yield "=" * 30


def output_processing_get_vacancies_with_higher_salary(data):
    """Генератор для форматирования вакансий с зарплатой выше средней"""
    for v_name, c_name, salary_from, salary_to, salary_cur, url in data:
        yield f"\nВакансия: {v_name}"
        yield f"Компания: {c_name}"

        if salary_from or salary_to:
            salary = (
                f"от {salary_from} до {salary_to}"
                if salary_from and salary_to
                else f"от {salary_from}" if salary_from else f"до {salary_to}"
            )
        else:
            salary = "не указана"
        yield f"Зарплата: {salary} в {salary_cur}"

        yield f"Ссылка на компанию: {url}"
        yield "=" * 30


def output_processing_get_vacancies_with_keyword(data):
    """Генератор для форматирования вакансий по ключевому слову"""
    for v_name, c_name, v_responsibility, salary_from, salary_to, salary_cur, url in data:
        yield f"\nВакансия: {v_name}"
        yield f"Компания: {c_name}"
        yield f'Требования: {v_responsibility or "не указаны"}'

        if salary_from or salary_to:
            salary = (
                f"от {salary_from} до {salary_to}"
                if salary_from and salary_to
                else f"от {salary_from}" if salary_from else f"до {salary_to}"
            )
        else:
            salary = "не указана"
        yield f"Зарплата: {salary} в {salary_cur}"

        yield f"Ссылка на компанию: {url}"
        yield "=" * 30
