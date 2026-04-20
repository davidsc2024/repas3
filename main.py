from services.user_services import create_table, fill_form, select_user, get_all_users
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