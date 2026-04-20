from services.user_services import create_table, fill_form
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