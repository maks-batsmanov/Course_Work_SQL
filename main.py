from typing import cast

from src.api_manager import get_hh_data
from src.config import config
from src.db_manager import DBManager
from src.db_saver import save_company_with_vacancy
from src.db_setup import create_db, create_table_companies, create_table_vacancies, database_exists
from src.user_interface import (choosing_a_company, database_question, db_manager_menu, get_user_keyword, greeting,
                                main_menu, name_for_database, number_of_page,
                                output_processing_companies_and_vacancies_count, output_processing_get_all_vacancies,
                                output_processing_get_avg_salary, output_processing_get_vacancies_with_higher_salary,
                                output_processing_get_vacancies_with_keyword)


def main() -> None:
    """Главная функция связывающая всю логику проекта"""
    employers = {
        1: {'name': 'Яндекс', 'id': 1740},
        2: {'name': 'Ozon', 'id': 2180},
        3: {'name': 'М.Видео-Эльдорадо', 'id': 2523},
        4: {'name': 'Сбер', 'id': 3529},
        5: {'name': 'VK', 'id': 15478},
        6: {'name': 'Магнит', 'id': 49357},
        7: {'name': 'Контур', 'id': 41862},
        8: {'name': 'Авито', 'id': 84585},
        9: {'name': 'Skyeng', 'id': 1122462},
        10: {'name': 'КРОК', 'id': 2987}
    }
    greeting()
    params = config()
    db_name = None

    while True:
        """Блок выбора компаний для получения вакансий и имени базы данных"""
        try:
            menu = main_menu()  # Вызов главного меню
            if menu == 0:
                print('Завершение работы')
                return None

            else:
                print('Все доступные компании для получения вакансий:')
                print()
                for value in employers.values():
                    print(value['name'])

                while True:
                    db_name = name_for_database()  # Выбор имени для базы данных
                    if db_name is None:
                        print('Возврат в главное меню')
                        break

                    if not db_name:
                        print('Имя базы данных не выбрано, или выбрано не верно')
                        continue

                    result_exists = database_exists(db_name, params)
                    if result_exists:  # Имя существует
                        user_choice = database_question()  # Оставить или удалить?
                        if user_choice:  # Если да, прерываем этот цикл
                            break
                        elif user_choice is False:  # Если нет, возвращаемся к выбору имени
                            continue
                        else:
                            print('Что-то пошло не так. Попробуйте еще раз или перезапустите программу')
                    else:
                        break

                create_db(db_name, params)  # Создание базы данных
                create_table_companies(db_name, params)  # Создание таблицы компаний
                create_table_vacancies(db_name, params)  # Создание таблицы вакансий

                while True:
                    page = number_of_page()
                    if page is None:
                        print("Количество страниц не указано")
                        continue
                    else:
                        break
                if menu == 1:  # Делаем запрос по всем компаниям
                    for value in employers.values():  # Проходим циклом по словарю работодателей
                        id_company = int(value['id'])

                        data_all_company = get_hh_data(id_company, page)
                        save_company_with_vacancy(db_name, data_all_company, params)  # Сохраняем данные в базу данных

                elif menu == 2:  # Делаем запрос по одной компании
                    user_choice = choosing_a_company()  # Ключ для словаря employers
                    id_company = cast(int, employers[user_choice]['id'])  # Получаем id компании
                    data_one_company = get_hh_data(id_company, page)
                    if data_one_company is not None:
                        save_company_with_vacancy(db_name, data_one_company, params)  # Сохраняем данные в базу данных

                else:
                    print('Произошла ошибка')

        except Exception as ex:
            print(f'Произошла ошибка {ex}')

        while True:
            """Блок работы с DBManger"""
            try:
                db_manager = DBManager(db_name, params)  # Создание экземпляра класса DBManager
                if db_manager is None:
                    print('Произошла ошибка. Перезапустите программу')

                else:
                    menu = db_manager_menu()

                    if menu == 1:  # Получить список всех компаний и количество вакансий у каждой компании

                        result = db_manager.get_companies_and_vacancies_count()
                        for line in output_processing_companies_and_vacancies_count(result):
                            print(line)

                        # print(next(output_processing_companies_and_vacancies_count(result)))

                    # Получить список вакансий с указанием названия компании, вакансии, зарплаты и ссылки на вакансию
                    elif menu == 2:

                        result = db_manager.get_all_vacancies()
                        for line in output_processing_get_all_vacancies(result):
                            print(line)

                    elif menu == 3:  # Получить среднюю зарплату по вакансиям

                        result = db_manager.get_avg_salary()
                        for line in output_processing_get_avg_salary(result):
                            print(line)
                    elif menu == 4:  # Получить список всех вакансий, у которых зарплата выше средней по всем вакансиям

                        result = db_manager.get_vacancies_with_higher_salary()
                        for line in output_processing_get_vacancies_with_higher_salary(result):
                            print(line)

                    # Получает список всех вакансий, в названии которых содержатся переданные в метод слова
                    elif menu == 5:
                        keyword = get_user_keyword()
                        if keyword is not None:
                            result = db_manager.get_vacancies_with_keyword(keyword)
                            for line in output_processing_get_vacancies_with_keyword(result):
                                print(line)
                        else:
                            print('Некорректный ввод')

                    elif menu == 0:  # Выбрать другую компанию или базу данных
                        break

                    else:
                        print('Некорректный ввод')

            except Exception as ex:
                print(f'Произошла ошибка {ex}')


if __name__ == '__main__':
    main()
