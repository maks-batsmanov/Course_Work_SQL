from typing import Any

import psycopg2


def save_company_to_db(db_name: str, data: dict, params: dict) -> int | Any:
    """
    Сохраняет данные о компаниях в базу данных.
    Возвращает id компании
    """
    with psycopg2.connect(dbname=db_name, **params) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            INSERT INTO companies (hh_id, company_name)
            VALUES (%s, %s)
            ON CONFLICT (hh_id) DO UPDATE
                SET company_name = EXCLUDED.company_name
            RETURNING company_id
            """, (
                data.get('employer', {}).get('id'),
                data.get('employer', {}).get('name')
            ))

            company_id = cur.fetchone()[0]
    return company_id


def save_vacancy_to_db(db_name: str, data: dict, params: dict, company_id: int) -> None:
    """Сохраняет данные о вакансиях в базу данных"""
    with psycopg2.connect(dbname=db_name, **params) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            INSERT INTO vacancies (
            vacancy_hh_id,
            vacancy_url,
            name,
            published_date,
            company_id,
            salary_from,
            salary_to,
            salary_currency,
            responsibility,
            city)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (vacancy_hh_id) DO NOTHING
            """, (
                data['id'],
                data.get('alternate_url'),
                data['name'],
                data.get('published_at'),
                company_id,
                data.get('salary', {}).get('from', None) if data['salary'] else None,
                data.get('salary', {}).get('to', None) if data['salary'] else None,
                data.get('salary', {}).get('currency', None) if data['salary'] else None,
                data.get('snippet', {}).get('responsibility'),
                data.get('address', {}).get('city') if data.get('address') else None
            ))


def save_company_with_vacancy(db_name: str, vacancies_data: list[dict], params: dict) -> None:
    """
    Передает массив данных в функцию сохранения вакансий по одной
    """
    if not vacancies_data:
        return

    # Срез [0]: Так как в списке все вакансии относятся к одной компании id, name берем из первой вакансии
    company_id = save_company_to_db(db_name, vacancies_data[0], params)
    for vacancy in vacancies_data:
        save_vacancy_to_db(db_name, vacancy, params, company_id)
