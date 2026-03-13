from fastapi import FastAPI

from app.api.routers import buildings

app = FastAPI(
    title="MKK Luna",
    description="Тестовое задание для MKK Luna",
    version="1.0",
)

app.include_router(buildings.router)
