from services.user_services import create_table, fill_form, select_user, get_all_users, update_user, delete_user
from fastapi import FastAPI, Form

app = FastAPI()
create_table()

@app.post("/register", response_model=dict)
async def register_form(
        name: str = Form(...),
        lastname: str = Form(...),
        email: str = Form(...),
        description: str = Form(None),
        course: str = Form(...),
        year: int = Form(...),
        direction: str = Form(...),
        zipcode: int = Form(...),
        password: str = Form(...)
):
    result = await fill_form(name, lastname, email, description, course, year, direction, zipcode, password)
    return result

@app.get("/user/{id}", response_model=dict)
async def get_user(id: int):
    result = await select_user(id)
    return result

@app.get("/users", response_model=list)
async def get_users():
    result = await get_all_users()
    return result

@app.put("/user/update/{id}", response_model=dict)
async def put_user(id: int, new_lastname: str, new_direction: str):
    result = await update_user(id, new_lastname, new_direction)
    return result

@app.delete("/user/delete/{id}", response_model=dict)
async def del_user(id: int):
    result = await delete_user(id)
    return result