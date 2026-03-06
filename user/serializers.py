from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import CustomUser
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class OAuthCodeSerializer(serializers.Serializer):
    code = serializers.CharField()


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["email"] = user.email
        token["is_staff"] = user.is_staff
        token["birth_date"] = str(user.birth_date) if user.birth_date else None
        return token
    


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