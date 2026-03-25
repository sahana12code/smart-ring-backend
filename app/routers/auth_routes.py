from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import traceback

from app.database import get_db
from app.models import User
from app.schemas import UserRegister, UserLogin
from app.utils import hash_password, verify_password

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user: UserRegister, db: Session = Depends(get_db)):
    try:
        existing_user = db.query(User).filter(User.email == user.email).first()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

        hashed_password = hash_password(user.password)

        new_user = User(
            full_name=user.full_name,
            email=user.email,
            phone=user.phone,
            age=user.age,
            condition=user.condition,
            password=hashed_password
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "success": True,
            "message": "User registered successfully",
            "user": {
                "id": new_user.id,
                "full_name": new_user.full_name,
                "email": new_user.email,
                "phone": new_user.phone,
                "age": new_user.age,
                "condition": new_user.condition
            }
        }

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        print("\n===== REGISTER ERROR =====")
        print(str(e))
        traceback.print_exc()
        print("==========================\n")
        raise HTTPException(
            status_code=500,
            detail=f"Registration failed: {str(e)}"
        )


@router.post("/login")
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    try:
        db_user = db.query(User).filter(User.email == user.email).first()

        if not db_user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        if not verify_password(user.password, db_user.password):
            raise HTTPException(
                status_code=401,
                detail="Invalid password"
            )

        return {
            "success": True,
            "message": "Login successful",
            "user": {
                "id": db_user.id,
                "full_name": db_user.full_name,
                "email": db_user.email,
                "phone": db_user.phone,
                "age": db_user.age,
                "condition": db_user.condition
            }
        }

    except HTTPException:
        raise
    except Exception as e:
        print("\n===== LOGIN ERROR =====")
        print(str(e))
        traceback.print_exc()
        print("=======================\n")
        raise HTTPException(
            status_code=500,
            detail=f"Login failed: {str(e)}"
        )