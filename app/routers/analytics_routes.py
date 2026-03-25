from fastapi import APIRouter

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/")
def analytics_home():
    return {
        "success": True,
        "message": "Analytics routes working"
    }