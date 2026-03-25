from fastapi import APIRouter

router = APIRouter(
    prefix="/user",
    tags=["User"]
)


@router.get("/")
def user_home():
    return {
        "success": True,
        "message": "User routes working"
    }