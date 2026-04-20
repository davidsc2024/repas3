import psycopg2

def connection_db():
    conn = psycopg2.connect(
        host = "localhost",
        database = "postgres",
        user = "user_postgres",
        password = "pass_postgres",
        port = "5432"
    )

    return conn

connection_db()