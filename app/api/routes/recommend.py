from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import SessionLocal
from app.models.model import model

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/predict_rating", response_model=schemas.RatingResponse)
async def predict_rating(request: schemas.RatingRequest, db: Session = Depends(get_db)):
    # 1. Получаем предсказание от модели
    prediction = model.predict(request.user_id, request.movie_id).est

    # 2. Сохраняем запрос и результат в БД
    db_action = models.UserAction(
        user_id=request.user_id,
        movie_id=request.movie_id,
        predicted_rating=prediction
    )
    db.add(db_action)
    db.commit()
    db.refresh(db_action)

    return schemas.RatingResponse(
        user_id=request.user_id,
        movie_id=request.movie_id,
        predicted_rating=prediction,
        request_id=db_action.id
    )

from app.models.user_action import UserAction

@router.get("/history")
async def get_history(limit: int = 10, db: Session = Depends(get_db)):
    """Возвращает последние N запросов из базы данных"""
    records = db.query(UserAction).order_by(UserAction.created_at.desc()).limit(limit).all()
    return [
        {
            "id": r.id,
            "user_id": r.user_id,
            "movie_id": r.movie_id,
            "predicted_rating": r.predicted_rating,
            "created_at": r.created_at.isoformat()
        }
        for r in records
    ]
