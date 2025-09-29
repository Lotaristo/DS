#!/bin/bash

# Скрипт для быстрого запуска FastAPI сервиса в Docker

echo "🚀 Запуск FastAPI сервиса классификации текста в Docker"
echo "=================================================="

# Проверяем наличие Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker не установлен. Пожалуйста, установите Docker."
    exit 1
fi

# Проверяем наличие docker-compose
if ! command -v docker-compose &> /dev/null; then
    echo "⚠️  docker-compose не найден. Используем обычный docker run..."
    
    # Сборка образа
    echo "🔨 Сборка Docker образа..."
    docker build -t text-classification-service .
    
    if [ $? -ne 0 ]; then
        echo "❌ Ошибка при сборке образа"
        exit 1
    fi
    
    # Запуск контейнера
    echo "🏃 Запуск контейнера..."
    docker run -d \
        --name text-classification-api \
        -p 6666:6666 \
        --restart unless-stopped \
        text-classification-service
    
    if [ $? -eq 0 ]; then
        echo "✅ Сервис запущен успешно!"
        echo "📡 API доступен по адресу: http://localhost:6666"
        echo "📚 Документация: http://localhost:6666/docs"
        echo ""
        echo "Для остановки сервиса:"
        echo "docker stop text-classification-api"
        echo "docker rm text-classification-api"
    else
        echo "❌ Ошибка при запуске контейнера"
        exit 1
    fi
    
else
    echo "🐳 Используем docker-compose..."
    
    # Запуск с docker-compose
    docker-compose up --build -d
    
    if [ $? -eq 0 ]; then
        echo "✅ Сервис запущен успешно!"
        echo "📡 API доступен по адресу: http://localhost:6666"
        echo "📚 Документация: http://localhost:6666/docs"
        echo ""
        echo "Для остановки сервиса:"
        echo "docker-compose down"
        echo ""
        echo "Для просмотра логов:"
        echo "docker-compose logs -f"
    else
        echo "❌ Ошибка при запуске сервиса"
        exit 1
    fi
fi

echo ""
echo "🧪 Для тестирования сервиса запустите:"
echo "python test_service.py"

