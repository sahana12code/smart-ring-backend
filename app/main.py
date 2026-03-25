from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import auth_routes, sensor_routes, user_routes, analytics_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Ring Backend",
    description="Backend APIs for Smart Ring Health Monitoring",
    version="1.0.0"
)

origins = [
    "http://localhost:8081",
    "http://127.0.0.1:8081",
    "http://192.168.1.4:8081",
    "exp://192.168.1.4:8081",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(sensor_routes.router)
app.include_router(user_routes.router)
app.include_router(analytics_routes.router)


@app.get("/")
def home():
    return {
        "message": "Smart Ring Backend Running",
        "status": "success"
    }