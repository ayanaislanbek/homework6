from django.urls import path 
from .import views
from user.views import CustomTokenObtainPairView
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView,
)
from user.google_oauth import GoogleLoginAPIView

urlpatterns = [
    path('signup/', views.SignupAPIView.as_view()),
    path('confirm/', views.ConfirmAPIView.as_view()),
    path('login/', views.LoginAPIView.as_view()),

    path('api/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path("google-login/", GoogleLoginAPIView.as_view())
]