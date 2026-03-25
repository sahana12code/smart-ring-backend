from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, SensorReading
from app.schemas import SensorReadingCreate, SensorReadingResponse

router = APIRouter(
    prefix="/sensor",
    tags=["Sensor"]
)


@router.post("/readings", response_model=SensorReadingResponse, status_code=status.HTTP_201_CREATED)
def create_sensor_reading(reading: SensorReadingCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == reading.user_id).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    new_reading = SensorReading(
        user_id=reading.user_id,
        heart_rate=reading.heart_rate,
        hrv=reading.hrv,
        spo2=reading.spo2,
        sleep_hours=reading.sleep_hours,
        skin_temp=reading.skin_temp,
        hydration=reading.hydration
    )

    db.add(new_reading)
    db.commit()
    db.refresh(new_reading)

    return new_reading


@router.get("/latest/{user_id}", response_model=SensorReadingResponse)
def get_latest_reading(user_id: int, db: Session = Depends(get_db)):
    reading = (
        db.query(SensorReading)
        .filter(SensorReading.user_id == user_id)
        .order_by(SensorReading.created_at.desc())
        .first()
    )

    if not reading:
        raise HTTPException(
            status_code=404,
            detail="No sensor readings found for this user"
        )

    return reading


@router.get("/history/{user_id}")
def get_sensor_history(user_id: int, db: Session = Depends(get_db)):
    readings = (
        db.query(SensorReading)
        .filter(SensorReading.user_id == user_id)
        .order_by(SensorReading.created_at.desc())
        .all()
    )

    return {
        "success": True,
        "count": len(readings),
        "data": readings
    }