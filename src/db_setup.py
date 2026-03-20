import psycopg2
from psycopg2 import sql


def create_db(db_name: str, params: dict) -> None:
    """Функция создает базу данных"""
    conn = None  # Инициализируем переменные, чтобы избежать ошибки
    cur = None

    try:
        conn = psycopg2.connect(dbname='postgres', **params)
        conn.autocommit = True
        cur = conn.cursor()

        # Проверяем, существует ли база
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        exists = cur.fetchone()
        if exists:
            cur.execute(  # Закрываем все подключения кроме текущего
                """
                SELECT pg_terminate_backend(pid)
                FROM pg_stat_activity
                WHERE datname = %s AND pid <> pg_backend_pid()
                """, (db_name,))
            # Безопасно удаляем таблицу
            cur.execute(sql.SQL('DROP DATABASE {}').format(sql.Identifier(db_name)))

        # Создаем таблицу через identifier
        cur.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(db_name)))
        print(f'База данных "{db_name}" успешно создана')
    except Exception as ex:
        print(f'Ошибка при создании базы данных: {ex}')
        raise
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def create_table_companies(db_name: str, params: dict) -> None:
    """Функция создает таблицу companies в базе данных"""

    with psycopg2.connect(dbname=db_name, **params) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS companies(
                    company_id SERIAL PRIMARY KEY,
                    hh_id INT UNIQUE NOT NULL,
                    company_name VARCHAR(255) NOT NULL
                )
            """)


def create_table_vacancies(db_name: str, params: dict) -> None:
    """Функция создает таблицу vacancies в базе данных"""

    with psycopg2.connect(dbname=db_name, **params) as conn:
        with conn.cursor() as cur:
            cur.execute("""
            CREATE TABLE IF NOT EXISTS vacancies(
                id SERIAL PRIMARY KEY,
                vacancy_hh_id INT UNIQUE NOT NULL,
                vacancy_url TEXT,
                name VARCHAR(255) NOT NULL,
                published_date DATE,
                company_id INT REFERENCES companies(company_id),
                salary_from INT,
                salary_to INT,
                salary_currency VARCHAR(55),
                responsibility VARCHAR(255),
                city VARCHAR(50)
            )
            """)


def database_exists(db_name: str, params: dict) -> bool | None:
    """Проверяет, существует ли база данных"""
    try:
        with psycopg2.connect(dbname='postgres', **params) as conn:
            with conn.cursor() as cur:  # Проверяем, существует ли база данных
                cur.execute("""
                            SELECT 1
                            FROM pg_database
                            WHERE datname = %s
                        """, (db_name,))
                exists = cur.fetchone()
                if exists:
                    return True
                else:
                    return False
    except Exception as ex:
        print(f'Ошибка SQL запроса {ex}')
