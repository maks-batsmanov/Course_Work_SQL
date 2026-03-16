from typing import Any

import psycopg2


class DBManager:
    """ Класс подключается к PostgreSQL и работает с базами данных"""
    db_name: str
    params: dict

    def __init__(self, db_name, params):
        self.db_name = db_name
        self.params = params

    def get_companies_and_vacancies_count(self) -> list[tuple]:
        """Получает список всех компаний и количество вакансий у каждой компании."""
        with psycopg2.connect(database=self.db_name, client_encoding='UTF8', **self.params) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT c.company_name, COUNT(v.id) AS vacancies_count
                    FROM companies c LEFT JOIN vacancies v
                    ON c.company_id = v.company_id
                    GROUP BY c.company_id, c.company_name
                    ORDER BY vacancies_count DESC
                    """
                )
                return cur.fetchall()

    def get_all_vacancies(self) -> list[tuple]:
        """
        Получает список всех вакансий с указанием названия компании, вакансии, зарплаты и ссылки на вакансию
        """
        with psycopg2.connect(database=self.db_name, client_encoding='UTF8', **self.params) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        v.name AS vacancy_name,
                        c.company_name,
                        v.salary_from,
                        v.salary_to,
                        v.vacancy_url
                    FROM vacancies v JOIN companies c
                    ON v.company_id = c.company_id
                    """
                )
                return cur.fetchall()

    def get_avg_salary(self) -> list[tuple[Any, ...]]:
        """Получает среднюю зарплату по вакансиям"""
        with psycopg2.connect(database=self.db_name, client_encoding='UTF8', **self.params) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        ROUND(AVG(
                            CASE
                                WHEN salary_from IS NOT NULL AND salary_to IS NOT NULL
                                    THEN (salary_from + salary_to) / 2
                                WHEN salary_from IS NOT NULL THEN salary_from
                                WHEN salary_to IS NOT NULL THEN salary_to
                                ELSE NULL
                            END
                        )) AS avg_salary, salary_currency
                    FROM vacancies
                    GROUP BY salary_currency
                    """
                )
                return cur.fetchall()

    def get_vacancies_with_higher_salary(self) -> list[tuple[str, int]]:
        """Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям"""
        list_salary = self.get_avg_salary()
        result = []
        for salary, currency in list_salary:
            if salary is None or not currency:
                continue

            with psycopg2.connect(database=self.db_name, client_encoding='UTF8', **self.params) as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT *
                        FROM (SELECT
                            v.name,
                            c.company_name,
                            v.salary_from,
                            v.salary_to,
                            v.salary_currency,
                            v.vacancy_url,
                            CASE
                                WHEN v.salary_from IS NOT NULL AND v.salary_to IS NOT NULL
                                    THEN (v.salary_from + v.salary_to) / 2
                                WHEN v.salary_from IS NOT NULL THEN v.salary_from
                                WHEN v.salary_to IS NOT NULL THEN v.salary_to
                                ELSE NULL
                            END as calculated_salary
                            FROM vacancies v
                            JOIN companies c ON v.company_id = c.company_id) AS sub
                        WHERE sub.salary_currency = %s
                            AND sub.calculated_salary > %s
                        ORDER BY sub.calculated_salary DESC
                        """, (currency, salary),
                    )
                    result.extend(cur.fetchall())
        return result

    def get_vacancies_with_keyword(self, keyword: str) -> list[tuple]:
        """Получает список всех вакансий, в названии которых содержатся переданные в метод слова, например python"""
        with psycopg2.connect(database=self.db_name, client_encoding='UTF8', **self.params) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT v.name,
                    c.company_name,
                    v.responsibility,
                    v.salary_from,
                    v.salary_to,
                    v.salary_currency,
                    v.vacancy_url,
                    FROM vacancies v
                    JOIN companies c ON v.company_id = c.company_id
                    WHERE v.name ILIKE %s
                    ORDER BY published_date
                    """, (f'%{keyword}%',)
                )
                return cur.fetchall()
