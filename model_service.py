import joblib
import numpy as np
from sentence_transformers import SentenceTransformer
import logging
from typing import Tuple, Dict, Any
import os

logger = logging.getLogger(__name__)

class TextClassificationService:
    """Сервис для классификации текста с использованием модели логистической регрессии"""
    
    def __init__(self, model_path: str):
        """
        Инициализация сервиса классификации
        
        Args:
            model_path: Путь к файлу модели
        """
        self.model_path = model_path
        self.model = None
        self.embedding_model = None
        self.model_info = {}
        
        self._load_model()
        self._load_embedding_model()
    

    
    def _load_model(self):
        """Загрузка модели логистической регрессии"""
        try:
            if not os.path.exists(self.model_path):
                raise FileNotFoundError(f"Файл модели не найден: {self.model_path}")
            
            self.model = joblib.load(self.model_path)
            logger.info(f"Модель логистической регрессии загружена из {self.model_path}")
            
            # Получаем информацию о модели
            self.model_info = {
                "model_type": "LogisticRegression",
                "model_path": self.model_path,
                "classes": self.model.classes_.tolist() if hasattr(self.model, 'classes_') else None,
                "n_features": self.model.n_features_in_ if hasattr(self.model, 'n_features_in_') else None
            }
            
        except Exception as e:
            logger.error(f"Ошибка загрузки модели: {e}")
            raise
    
    def _load_embedding_model(self):
        """Загрузка модели для создания эмбеддингов"""
        try:
            # Используем ту же модель, что и при обучении
            self.embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
            logger.info("Модель для создания эмбеддингов загружена")
            
            # Добавляем информацию о модели эмбеддингов
            self.model_info.update({
                "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
                "embedding_dimension": self.embedding_model.get_sentence_embedding_dimension()
            })
            
        except Exception as e:
            logger.error(f"Ошибка загрузки модели эмбеддингов: {e}")
            raise
    
    def preprocess_text(self, text: str) -> np.ndarray:
        """
        Предобработка текста и создание эмбеддингов
        
        Args:
            text: Входной текст
            
        Returns:
            Эмбеддинг текста в виде numpy массива
        """
        try:
            # Очистка текста
            cleaned_text = self._clean_text(text)
            
            # Создание эмбеддинга
            embedding = self.embedding_model.encode([cleaned_text])
            
            return embedding[0]  # Возвращаем первый (и единственный) эмбеддинг
            
        except Exception as e:
            logger.error(f"Ошибка предобработки текста: {e}")
            raise
    
    def _clean_text(self, text: str) -> str:
        """
        Базовая очистка текста
        
        Args:
            text: Исходный текст
            
        Returns:
            Очищенный текст
        """
        if not isinstance(text, str):
            text = str(text)
        
        # Удаляем лишние пробелы и переносы строк
        text = text.strip()
        
        # Заменяем множественные пробелы на одинарные
        import re
        text = re.sub(r'\s+', ' ', text)
        
        return text
    
    def predict(self, text: str) -> Tuple[int, float]:
        """
        Предсказание класса для текста
        
        Args:
            text: Входной текст
            
        Returns:
            Tuple[prediction, probability]: Предсказанный класс и вероятность
        """
        try:
            # Предобработка текста
            embedding = self.preprocess_text(text)
            
            # Предсказание класса
            prediction = self.model.predict([embedding])[0]
            
            # Получение вероятностей
            probabilities = self.model.predict_proba([embedding])[0]
            max_probability = float(np.max(probabilities))
            
            return int(prediction), max_probability
            
        except Exception as e:
            logger.error(f"Ошибка при предсказании: {e}")
            raise
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        Получение информации о модели
        
        Returns:
            Словарь с информацией о модели
        """
        return self.model_info.copy()
    
    def get_class_labels(self) -> Dict[int, str]:
        """
        Получение меток классов
        
        Returns:
            Словарь с метками классов
        """
        return {
            0: "negative",
            1: "positive"
        }
