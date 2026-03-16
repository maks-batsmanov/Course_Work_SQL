from src.api_manager import get_hh_data
from src.db_manager import DBManager
from src.db_saver import save_company_with_vacancy
from src.db_setup import create_db, create_table_companies, create_table_vacancies
from src.config import config
import os
import json

from src.user_interface import main_menu, choosing_a_company, number_of_page, name_for_database, \
    output_processing_companies_and_vacancies_count, output_processing_get_all_vacancies, \
    output_processing_get_avg_salary, output_processing_get_vacancies_with_higher_salary, \
    output_processing_get_vacancies_with_keyword, get_user_keyword


def main():
    employers = {
        1: 1740,  # Яндекс
        2: 2180,  # Ozon
        3: 2523,  # М.Видео-Эльдорадо
        4: 3529,  # Сбер
        5: 15478,  # VK
        6: 49357,  # Магнит
        7: 41862,  # Контур
        8: 84585,  # Авито
        9: 1122462,  # Skyeng
        10: 2987  # КРОК
    }
    params = config()
    result = main_menu()  # Вызов главного меню

    db_name = name_for_database()  # Выбор имени для базы данных
    create_db(db_name, params)  # Создание базы данных

    create_table_companies(db_name, params)  # Создание таблицы компаний
    create_table_vacancies(db_name, params)  # Создание таблицы вакансий

    page = number_of_page()  # Получаем количество страниц для запроса

    db_manager = DBManager(db_name, params)

    try:
        while True
            if result == 1:  # Делаем запрос по всем компаниям

                for value in employers.values():  # Проходим циклом по словарю работодателей
                    data_all_company = get_hh_data(value, page)
                    save_company_with_vacancy(db_name, data_all_company, params)  # Сохраняем данные в базу данных


            elif result == 2:  # Делаем запрос по одной компании

                id_company = choosing_a_company()  # Получаем id компании
                page = number_of_page()
                data_one_company = get_hh_data(id_company, page)

                save_company_with_vacancy(db_name, data_one_company, params)  # Сохраняем данные в базу данных

            elif result == 3:  # Получить список всех компаний и количество вакансий у каждой компании

                result = db_manager.get_companies_and_vacancies_count()
                print(output_processing_companies_and_vacancies_count(result))

            elif result == 4:  # Получить список всех вакансий с указанием названия компании, вакансии, зарплаты и ссылки на вакансию

                result = db_manager.get_all_vacancies()
                print(output_processing_get_all_vacancies(result))

            elif result == 5:  # Получить среднюю зарплату по вакансиям

                result = db_manager.get_avg_salary()
                print(output_processing_get_avg_salary(result))

            elif result == 6:  # Получить список всех вакансий, у которых зарплата выше средней по всем вакансиям

                result = db_manager.get_vacancies_with_higher_salary()
                print(output_processing_get_vacancies_with_higher_salary(result))

            elif result == 7:  # Получает список всех вакансий, в названии которых содержатся переданные в метод слова, например python
                keyword = get_user_keyword()
                if keyword is not None:
                    result = db_manager.get_vacancies_with_keyword(keyword)
                    print(output_processing_get_vacancies_with_keyword(result))
                else:
                    print('Некорректный ввод')

            elif result == 0






    except Exception as ex:
        print(f'Произошла ошибка {ex}')


if __name__ == '__main__':
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir, 'request.json')

    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(data)
    config = config()
    create_db('coursework', config)
    create_table_companies('coursework', config)
    create_table_vacancies('coursework', config)
    save_company_with_vacancy('coursework', data['items'], config)
