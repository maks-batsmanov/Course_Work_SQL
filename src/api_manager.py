from typing import Any

import requests


def get_hh_data(emp_id: int, number_of_page: int) -> list[dict] | None:
    """
    Функция получает id компании,
    подключается к апи и возвращает список вакансий
    """
    url = 'https://api.hh.ru/vacancies'
    header = {'User-Agent': 'HH-User-Agent'}
    all_vacancies = []

    for page in range(number_of_page):
        params: dict[str, Any] = {
            'text': '',
            'page': page,
            'per_page': 20,
            'employer_id': emp_id
        }
        try:
            response = requests.get(url, headers=header, params=params)

            if response.status_code != 200:  # если статус не 200 выбрасываем исключение
                raise requests.exceptions.HTTPError(
                    f"API вернул статус {response.status_code}: {response.reason}"
                )
            data = response.json()
            vacancies = data.get('items', [])
            if not vacancies:
                break
            all_vacancies.extend(vacancies)

        except requests.exceptions.RequestException as e:  # Ошибка запроса
            print(f"Ошибка при запросе к API: {e}")
            return None

        except ValueError as e:  # Ловим ошибки JSON
            print(f"Ошибка парсинга JSON: {e}")
            return None

        except KeyError as e:  # Ошибка по ключу
            print(f"В ответе нет ключа 'items': {e}")
            return None

    return all_vacancies





if __name__ == '__main__':
    res = get_hh_data(84585, 1)
    print(res)