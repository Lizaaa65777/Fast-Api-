from pydantic import BaseModel

class RatingRequest(BaseModel):
    user_id: int
    movie_id: int

class RatingResponse(BaseModel):
    user_id: int
    movie_id: int
    predicted_rating: float
    request_id: int
