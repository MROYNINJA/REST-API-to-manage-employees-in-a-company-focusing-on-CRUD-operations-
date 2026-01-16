
from fastapi import FastAPI
from app.routers import employees, auth
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management API")

app.include_router(auth.router, prefix="/api")
app.include_router(employees.router, prefix="/api/employees", tags=["Employees"])
