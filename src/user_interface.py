

def main_menu() -> int:
    """Главное меню взаимодействия с пользователем"""
    print('Добро пожаловать')
    while True:
        print()
        print('Выберите желаемое действие:')
        print('1 - Отправить запрос по всем интересующим компаниям')
        print('2 - Отправить запрос по некоторым интересующим компаниям')
        print('3 - Получить список всех компаний и количество вакансий у каждой компании')
        print('4 - Получить список всех вакансий с указанием названия компании, вакансии, зарплаты и ссылки на вакансию')
        print('5 - Получить среднюю зарплату по вакансиям')
        print('6 - Получить список всех вакансий, у которых зарплата выше средней по всем вакансиям')
        print('7 - Получить список всех вакансий, в названии которых содержатся слова для поиска, например python')
        print('0 - Выход')
        try:
            user_input = int(input('Ввод: '))
            if user_input is int and 0 < user_input <= 2:
                return user_input
        except ValueError:
            print('Вы должны выбрать число из предложенных в меню!')


def db_menu():
    """Меню создания базы данных"""
    print()
    print('1 - Создать новую базу данных')
    print()


def number_of_page():
    """Количество страниц для получения с сайта"""
    print()
    print('Какое количество страниц получить с сайта?')
    try:
        user_input = int(input('Ввод: '))
        if user_input is int and 0 < user_input <= 50:
            return user_input
    except ValueError:
        print('Выберите количество страниц от 1 до 50')


def choosing_a_company():
    """Предоставляет выбор, если пользователь хочет получить вакансии только по одной компании"""
    companies = {
            1: 'Яндекс',
            2: 'Ozon',
            3: 'М.Видео-Эльдорадо',
            4: 'Сбер',
            5: 'VK',
            6: 'Магнит',
            7: 'Контур',
            8: 'Авито',
            9: 'Skyeng',
            10: 'КРОК'
    }
    while True:
        print()
        print('Выберите компанию:')
        for key, value in companies.items():
            print(f'{key} - {value}')
        try:
            user_input = int(input('Ввод: '))
            if user_input is int and 1 <= user_input <= 10:
                print(f'Вы выбрали компанию {companies[user_input]}')
                return user_input
        except ValueError:
            print('Вы должны выбрать число из предложенных в меню!')


def name_for_database():
    """Пользователь выбирает имя для базы данных"""
    print()
    print('Выберите имя для базы данных')
    print('Если база данных с таким именем уже существует, она будет удалена')
    while True:
        try:
            user_input = input('Ввод: ').lower().strip()
            if not user_input:
                print('Введите корректное название для базы данных')
            return user_input

        except KeyboardInterrupt:
            print('\nОперация отменена пользователем')
        except EOFError:
            print('\nОшибка ввода')


def get_user_keyword():
    """Получает от пользователя ключевое слово для поиска по вакансиям"""
    print()
    print('Введите слово для поиска вакансий')
    user_input = input('Ввод: ').lower().strip()
    if not user_input:
        return None
    else:
        return user_input


def output_processing_companies_and_vacancies_count(data):
    """Обработка массива для красивого вывода"""
    for key, value in data:
        print(f'\nКомпания {key} - {value} вакансий')
        print('=' * 30)


def output_processing_get_all_vacancies(data):
    """Обработка для вывода всех вакансий"""
    for v_name, c_name, salary_from, salary_to, url in data:
        print(f'\nВакансия: {v_name}')
        print(f'\nКомпания: {c_name}')
        print(f'\nЗарплата от {salary_from} до {salary_to}')
        print(f'\nСсылка на компанию :{url}')
        print('=' * 30)


def output_processing_get_avg_salary(data):
    """Обработка для вывода средней зарплаты по вакансиям"""
    for value, currency in data:
        print(f'\nВ валюте {currency} средняя зарплата {value}')
        print('=' * 30)


def output_processing_get_vacancies_with_higher_salary(data):
    """Обработка вывода для вакансий с зарплатой выше средней"""
    for v_name, c_name, salary_from, salary_to, salary_cur, url in data:
        print(f'\nВакансия: {v_name}')
        print(f'\nКомпания: {c_name}')
        print(f'\nЗарплата от {salary_from} до {salary_to} в {salary_cur}')
        print(f'\nСсылка на компанию :{url}')
        print('=' * 30)


def output_processing_get_vacancies_with_keyword(data):
    """Обработка вывода для поиска вакансий по ключевому слову"""
    for v_name, c_name, v_responsibility, salary_from, salary_to, salary_cur, url in data:
        print(f'\nВакансия: {v_name}')
        print(f'\nКомпания: {c_name}')
        print(f'\nТребования: {v_responsibility}')
        print(f'\nЗарплата от {salary_from} до {salary_to} в {salary_cur}')
        print(f'\nСсылка на компанию :{url}')
        print('=' * 30)


if __name__ == '__main__':
    print(choosing_a_company())
