from datetime import date
from rest_framework.exceptions import ValidationError


def validate_age(self,user):
    age = date.today().year - user.birth_year
    if age < 18:
        raise ValidationError('Вам должно быть 18 лет чтобы создать продукт')


    if not user.birth_year:
        raise ValidationError('Укажите дату рождение чтобы создать продукт')

