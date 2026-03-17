from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_welcome_email(email, username):
    send_mail(
        'Добро пожаловать!',
        f'Привет, {username}! Ты успешно зарегистрировался.',
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False
    )


@shared_task
def welcome_achievement(email, username):
    send_mail(
        'Новое достижение!',
        f'{username}, вы получили достижение: Новичок',
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False
    )


@shared_task
def daily_bonus(email, username):
    send_mail(
        'Ежедневный бонус!',
        f'{username}, ваш ежедневный бонус доступен!',
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False
    )