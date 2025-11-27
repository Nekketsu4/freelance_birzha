from source.core.config import settings
from source.a3_logic.notifications_service import send_confirmation_email

from source.tasks.celery_config import celery_app


@celery_app.task()
async def send_confirm_email_task(email: str, token: str):
    subject = "Подтверждение регистрации"
    confirmation_url = f"{settings.DOMAIN}/auth/confirm-email?token={token}"
    text = (
        f"Вы успешно прошли регистрацию."
        f" Пожалуйста пройдите по ссылке для подтверждения регистрации: {confirmation_url}"
    )
    return await send_confirmation_email(email, subject, text)
