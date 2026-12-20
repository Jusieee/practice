import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from pathlib import Path

from alembic import command
from alembic.config import Config


load_dotenv()

test_db_name = os.environ["DB_TEST_NAME"]

if test_db_name != "online_shop_test":
    raise ValueError("Неверное имя тестовой базы")

database_url = URL.create(
    "postgresql+psycopg",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    database=test_db_name
)

test_engine = create_engine(database_url)

alembic_ini = Path(__file__).resolve().with_name("alembic.ini")

alembic_config = Config(str(alembic_ini))

try:
    with test_engine.begin() as connection:
        db_name = connection.exec_driver_sql(
            "SELECT current_database()"
        ).scalar_one()

        if db_name != "online_shop_test":
            raise RuntimeError("Подключение не к тестовой базе!")

        print("Подключение к базе: ", db_name)

        alembic_config.attributes["connection"] = connection

        command.upgrade(alembic_config, "head")

    print("Тестовая база успешно обновлена")

finally:
    test_engine.dispose()