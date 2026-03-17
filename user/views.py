from rest_framework import status
from rest_framework.response import Response
from .serializers import UserCreateSerializer,UserAuthSerializer
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from .models import ConfirmCode, CustomUser
import random
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from user.serializers import CustomTokenObtainPairSerializer
from django.core.cache import cache
from user.tasks import send_welcome_email, welcome_achievement


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class SignupAPIView(APIView):
    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        name = serializer.validated_data['name']
        password = serializer.validated_data['password']
        phone_number= serializer.validated_data['phone_number']
        user = CustomUser.objects.create_user(username=name, password=password,phone_number=phone_number,
                                               is_active=False)
        code = random.randint(100000, 999999)
        ConfirmCode.objects.create(user=user, code=code)
        cache_key = f'confirmation:{name}'
        cache.set(cache_key, code, timeout=300) 
        
        return Response({'user_id': user.id, 'code': code}, status=status)
 


class ConfirmAPIView(APIView):
    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        name = serializer.validated_data['name']
        code = serializer.validated_data['code']
        cache_key = f'confirmation:{name}'
        saved_code = cache.get(cache_key)
        send_welcome_email.delay(user.email, user.username)
        welcome_achievement.delay(user.username)


        if saved_code:
            if saved_code != code:
             return Response({'error': 'invalid code'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            confirmation = ConfirmCode.objects.get(user__username=name, code=code)
            user = confirmation.user
            user.is_active = True
            user.save()
            confirmation.delete()
            cache.delete(cache_key)
            return Response(status=status.HTTP_200_OK)

        except ConfirmCode.DoesNotExist:
            return Response({'error': 'invalid code'}, status=status.HTTP_400_BAD_REQUEST)
  


 
class LoginAPIView(APIView):
    def post(self, request):
        serializer = UserAuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        name = serializer.validated_data['name']
        password = serializer.validated_data['password']

        user = authenticate(username=name, password=password)
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({'key': token.key})
        return Response({'error': 'invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED) 
  