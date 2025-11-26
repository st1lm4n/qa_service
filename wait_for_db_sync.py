import os
import time
import psycopg2
from psycopg2 import OperationalError


def wait_for_db():
    """Ждем, пока база данных станет доступной"""
    db_url = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/qa_service")

    # Парсим URL для psycopg2
    from urllib.parse import urlparse

    parsed = urlparse(db_url)

    dbname = parsed.path[1:]  # убираем первый слеш
    user = parsed.username
    password = parsed.password
    host = parsed.hostname
    port = parsed.port or 5432

    print("🕒 Waiting for database to become available...")

    for i in range(30):
        try:
            conn = psycopg2.connect(
                dbname=dbname, user=user, password=password, host=host, port=port
            )
            conn.close()
            print("✅ Database is available!")
            return True
        except OperationalError as e:
            if i < 29:
                print(f"⏳ Attempt {i+1}/30: Database not ready yet. Waiting...")
            time.sleep(2)

    print("❌ Database did not become available in time")
    return False


if __name__ == "__main__":
    wait_for_db()
