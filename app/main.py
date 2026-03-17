from fastapi import FastAPI

from app.api.routers import buildings, activities, organizations

app = FastAPI(
    title="MKK Luna Test",
    description="Тестовое задание для MKK Luna",
    version="1.0",
    docs_url='/docs',
)

app.include_router(buildings.router)
app.include_router(activities.router)
app.include_router(organizations.router)
