from fastapi import FastAPI

from database import Base, engine
from router.routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")

app.include_router(router)