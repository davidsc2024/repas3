from config import database
from schema.user_schema import user_sch, users_sch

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
    sql_get = """SELECT name, lastname, email, description, course, year, direction, zipcode, password FROM users WHERE id = %s"""
    cursor.execute(sql_get, (id, ))
    user = cursor.fetchone()
    cursor.close()

    if user:
        return user_sch(user)
    return {
        "mensaje":"Usuario no encontrado"
    }


async def get_all_users():
    conn = database.connection_db()
    cursor = conn.cursor()
    cursor.execute("SELECT name, lastname, email, description, course, year, direction, zipcode, password FROM users")
    users = cursor.fetchall()
    cursor.close()

    return users_sch(users)

async def update_user(id: int, new_lastname: str, new_direction: str):
    conn = database.connection_db()
    cursor = conn.cursor()
    sql_update = """UPDATE users
                    SET lastname = %s, direction = %s
                    WHERE id = %s
                    """
    cursor.execute(sql_update, (new_lastname, new_direction, id))
    conn.commit()

    updated_row = cursor.rowcount
    cursor.close()
    # Filas afectadas ? Si hay alguna
    if updated_row > 0:
        return {"message":"Usuario actualizado"}
    return None

async def delete_user(id: int):
    conn = database.connection_db()
    cursor = conn.cursor()
    sql_delete = """DELETE FROM users WHERE id = %s"""
    cursor.execute(sql_delete, (id,))
    conn.commit()
    cursor.close()

    return {"message":"Usuario eliminado"}