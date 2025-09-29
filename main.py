from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
import logging
from model_service import TextClassificationService

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание экземпляра FastAPI
app = FastAPI(
    title="Text Classification Service",
    description="Микросервис для классификации текста с использованием модели логистической регрессии",
    version="1.0.0"
)

# Инициализация сервиса классификации
try:
    classification_service = TextClassificationService("logistic_regression_model.joblib")
    logger.info("Сервис классификации текста успешно инициализирован")
except Exception as e:
    logger.error(f"Ошибка инициализации сервиса: {e}")
    classification_service = None

# Модели данных
class TextInput(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    text: str
    prediction: int
    probability: float
    sentiment: str

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    model_info: Optional[dict] = None

# Эндпоинты
@app.get("/", response_model=dict)
async def root():
    """Корневой эндпоинт с информацией о сервисе"""
    return {
        "message": "Text Classification Service",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "docs": "/docs"
        }
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Проверка состояния сервиса"""
    if classification_service is None:
        return HealthResponse(
            status="unhealthy",
            model_loaded=False,
            model_info=None
        )
    
    model_info = classification_service.get_model_info()
    return HealthResponse(
        status="healthy",
        model_loaded=True,
        model_info=model_info
    )

@app.post("/predict", response_model=PredictionResponse)
async def predict_single_text(input_data: TextInput):
    """Классификация одного текста"""
    if classification_service is None:
        raise HTTPException(
            status_code=503,
            detail="Сервис классификации недоступен"
        )
    
    try:
        prediction, probability = classification_service.predict(input_data.text)
        sentiment = "positive" if prediction == 1 else "negative"
        
        return PredictionResponse(
            text=input_data.text,
            prediction=prediction,
            probability=probability,
            sentiment=sentiment
        )
    except Exception as e:
        logger.error(f"Ошибка при классификации текста: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при классификации: {str(e)}"
        )

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=6666,
        reload=True,
        log_level="info"
    )
