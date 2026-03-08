import psycopg2


def save_data_companies_to_database(db_name: str, data: dict, params: dict) -> int:
    """Сохраняет данные о компаниях в базу данных"""
    with psycopg2.connect(dbname=db_name, **params) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            INSERT INTO companies (hh_id, company_name)
            VALUES (%s, %s)
            RETURNING company_id
            """, (data['id'], data['name']))

            company_id = cur.fetchone()[0]
    return company_id


def save_data_vacancies_to_database(db_name: str, data: dict, params: dict) -> None:
    """Сохраняет данные о вакансиях в базу данных"""
    pass
