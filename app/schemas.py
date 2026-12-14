from pydantic import BaseModel, Field


class HouseFeatures(BaseModel):
    med_inc: float = Field(..., gt=0, description="Median income (tens of $1000s)")
    house_age: float = Field(..., ge=0, le=100, description="Median house age (years)")
    ave_rooms: float = Field(..., gt=0)
    ave_bedrms: float = Field(..., gt=0)
    population: float = Field(..., ge=0)
    ave_occup: float = Field(..., gt=0)
    latitude: float = Field(..., ge=32, le=42)
    longitude: float = Field(..., ge=-125, le=-114)

    # Berkeley, CA defaults so Swagger's "Try it out" is pre-filled
    model_config = {
        "json_schema_extra": {
            "example": {
                "med_inc": 8.3252,
                "house_age": 41,
                "ave_rooms": 6.98,
                "ave_bedrms": 1.02,
                "population": 322,
                "ave_occup": 2.56,
                "latitude": 37.88,
                "longitude": -122.23,
            }
        }
    }


class PredictionResponse(BaseModel):
    predicted_price: float
