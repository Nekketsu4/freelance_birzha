from celery import Celery

from source.core.config import settings

celery_app = Celery(
    main=settings.API_APP_NAME, broker=settings.CELERY_BROKER_URL, backend=settings.CELERY_RESULT_BACKEND
)

try:
    celery_app.control.inspect().active()
    print("Подключение к брокеру успешно!")
except Exception as e:
    print(f"Ошибка подключения к брокеру: {e}")
