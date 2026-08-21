import psycopg2 as pg
from dotenv import load_dotenv
my_env = dotenv_values(".env");

conn_pg = pg.connect(
    database = my_env["DB_NAME"], # Database Name
    host = my_env["DB_HOST"], # Database Host
    user = my_env["DB_USER"], # Database user
    password = my_env["DB_USER_PASSWORD"] # Database password
)
conn_pg.autocommit = True

