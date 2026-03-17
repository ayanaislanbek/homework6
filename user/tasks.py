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
def welcome_achievement(username):
    print(f'{username} получил достижение: Новичок')



@shared_task
def daily_bonus():
    print('пользователь получил ежедневный бонус')

