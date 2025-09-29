#!/usr/bin/env python3
"""
Простой тест для проверки работы FastAPI сервиса классификации текста
"""

import requests
import json
import time

def test_service():
    """Тестирование основных функций сервиса"""
    base_url = "http://localhost:6666"
    
    print("🧪 Тестирование FastAPI сервиса классификации текста")
    print("=" * 60)
    
    # Тест 1: Проверка состояния сервиса
    print("\n1. Проверка состояния сервиса...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            health_data = response.json()
            print(f"✅ Сервис работает: {health_data['status']}")
            print(f"✅ Модель загружена: {health_data['model_loaded']}")
            if health_data['model_info']:
                print(f"✅ Информация о модели: {health_data['model_info']['model_type']}")
        else:
            print(f"❌ Ошибка health check: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Не удается подключиться к сервису. Убедитесь, что сервис запущен на localhost:6666")
        return False
    
    # Тест 2: Классификация положительного текста
    print("\n2. Тест классификации положительного текста...")
    positive_text = "This movie is absolutely fantastic! I loved every minute of it."
    try:
        response = requests.post(
            f"{base_url}/predict",
            json={"text": positive_text}
        )
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Текст: {positive_text[:50]}...")
            print(f"✅ Предсказание: {result['prediction']} ({result['sentiment']})")
            print(f"✅ Вероятность: {result['probability']:.3f}")
        else:
            print(f"❌ Ошибка классификации: {response.status_code}")
            print(f"❌ Ответ: {response.text}")
    except Exception as e:
        print(f"❌ Ошибка при тестировании: {e}")
    
    # Тест 3: Классификация отрицательного текста
    print("\n3. Тест классификации отрицательного текста...")
    negative_text = "This film was terrible. I hated every single moment of it."
    try:
        response = requests.post(
            f"{base_url}/predict",
            json={"text": negative_text}
        )
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Текст: {negative_text[:50]}...")
            print(f"✅ Предсказание: {result['prediction']} ({result['sentiment']})")
            print(f"✅ Вероятность: {result['probability']:.3f}")
        else:
            print(f"❌ Ошибка классификации: {response.status_code}")
            print(f"❌ Ответ: {response.text}")
    except Exception as e:
        print(f"❌ Ошибка при тестировании: {e}")
    
    # Тест 4: Классификация нейтрального текста
    print("\n4. Тест классификации нейтрального текста...")
    neutral_text = "The movie was okay. Nothing special, but not bad either."
    try:
        response = requests.post(
            f"{base_url}/predict",
            json={"text": neutral_text}
        )
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Текст: {neutral_text[:50]}...")
            print(f"✅ Предсказание: {result['prediction']} ({result['sentiment']})")
            print(f"✅ Вероятность: {result['probability']:.3f}")
        else:
            print(f"❌ Ошибка классификации: {response.status_code}")
            print(f"❌ Ответ: {response.text}")
    except Exception as e:
        print(f"❌ Ошибка при тестировании: {e}")
    
    # Тест 5: Проверка корневого эндпоинта
    print("\n5. Проверка корневого эндпоинта...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            root_data = response.json()
            print(f"✅ Сервис: {root_data['message']}")
            print(f"✅ Версия: {root_data['version']}")
            print(f"✅ Доступные эндпоинты: {list(root_data['endpoints'].keys())}")
        else:
            print(f"❌ Ошибка корневого эндпоинта: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка при тестировании: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 Тестирование завершено!")
    print("\nДля запуска сервиса используйте:")
    print("python main.py")
    print("\nДля просмотра документации API:")
    print("http://localhost:6666/docs")

if __name__ == "__main__":
    test_service()
