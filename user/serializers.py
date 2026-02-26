from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import CustomUser


class UserBaseSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=50)
    password = serializers.CharField()
    phone_number = serializers.CharField(max_length=15)
    

class UserAuthSerializer(UserBaseSerializer):
    pass


class UserCreateSerializer(UserBaseSerializer):


    def validate_name(self, name):
        try:
            CustomUser.objects.get(name=name)
        except CustomUser.DoesNotExist:
            return name
        raise ValidationError('user already exists')