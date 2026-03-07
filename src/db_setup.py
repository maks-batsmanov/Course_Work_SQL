import psycopg2
from src.config import config
from psycopg2 import sql


def create_db(db_name: str, params: dict) -> None:
    """Функция создает базу данных"""
    conn = None  # Инициализируем переменные, чтобы избежать ошибки


    try:
        conn = psycopg2.connect(dbname='postgres', **params)
        conn.autocommit = True
        cur = conn.cursor()

        # Проверяем, существует ли база данных
        cur.execute("""  
            SELECT 1
            FROM pg_database 
            WHERE datname = %s
        """, (db_name,))
        exists = cur.fetchone()

        if exists:  # Если да:
            cur.execute(  # Закрываем все подключения кроме текущего
                """
                SELECT pg_terminate_backend(pid)
                FROM pg_stat_activity
                WHERE datname = %s AND pid <> pg_backend_pid()
                """,  (db_name,))
            # Безопасно удаляем таблицу
            cur.execute(sql.SQL('DROP DATABASE {}').format(sql.Identifier(db_name)))
        # Создаем таблицу через identifier
        cur.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(db_name)))
        print(f'База данных "{db_name}" успешно создана')

    except Exception as ex:
        print(f'Ошибка при создании базы данных: {ex}')
        raise

    finally:

        if conn:
            conn.close()


def create_table_companies(params):
    """Функция создает таблицу companies в базе данных"""
    conn = psycopg2.connect(dbname='postgres', **params)
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE companies(
                company_id SERIAL PRIMARY KEY,
                company_name VARCHAR(255) NOT NULL                
            )
        """)
    conn.close()


def create_table_vacancies(params):
    """Функция создает таблицу vacancies в базе данных"""
    conn = psycopg2.connect(dbname='postgres', **params)
    with conn.cursor() as cur:
        cur.execute("""
        CREATE TABLE vacancies(
            vacancy_id SERIAL PRIMARY KEY,
            vacancy_url TEXT,  
            name VARCHAR(255) NOT NULL, 
            company_id INT REFERENCES companies(company_id),
            salary INT,
            responsibility VARCHAR(255),
            city VARCHAR(50)
        )
        """)
    conn.close()









if __name__ == '__main__':
    conf = config()
    create_db('CourseWork', conf)
