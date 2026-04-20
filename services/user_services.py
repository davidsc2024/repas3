from config import database

def create_table():
    conn = database.connection_db()
    cursor = conn.cursor()
    sql_create = """CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    lastname VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL,
                    description VARCHAR(100),
                    course VARCHAR(100) NOT NULL,
                    year INT NOT NULL,
                    direction VARCHAR(100) NOT NULL,
                    zipcode INT NOT NULL,
                    password VARCHAR(100) NOT NULL
                    )"""
    cursor.execute(sql_create)
    conn.commit()
    cursor.close()

async def fill_form(name: str, lastname: str, email: str, description: str, course: str, year: int, direction: str, zipcode: int, password: str):
    conn = database.connection_db()
    cursor = conn.cursor()
    sql_insert = """INSERT INTO users (name, lastname, email, description, course, year, direction, zipcode, password) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
    values = (name, lastname, email, description, course, year, direction, zipcode, password)
    cursor.execute(sql_insert, values)
    conn.commit()
    cursor.close()

    return {
        "message": "Usuario creado con éxito",
        "email": email
    }

async def select_user(id: int):
    conn = database.connection_db()
    cursor = conn.cursor()
    sql_get = """SELECT name, lastname, email, course, year, direction FROM users WHERE id = %s"""
    cursor.execute(sql_get, (id, ))

    user = cursor.fetchone()

    if user:
        return {
            "name": user[0],
            "lastname": user[1],
            "email": user[2],
            "course": user[3],
            "year": user[4],
            "direction": user[5]
        }
    return {
        "mensaje":"Usuario no encontrado"
    }