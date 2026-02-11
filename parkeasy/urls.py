from django.urls import path, re_path, include
from . import views
from allauth.socialaccount.urls import urlpatterns as social_urls

urlpatterns = [
    path('api/register/',views.RegisterView.as_view(),name='register'),
    path('api/login/',views.LoginView.as_view(),name='login'),
    path('',views.HomeView.as_view(),name='home'),
    path('vehicles/',views.VehicleView.as_view(),name='vehilces'),
    path('protected/',views.ProtectedView.as_view(),name='protected home'),
    path('api/token/refresh',views.CustomTokenRefreshView.as_view(),name='token_refresh'),
    path('slots/',views.SlotView.as_view(),name='slots-list-create'),
    path('slots/<int:pk>/',views.SlotView.as_view(),name='slots-operation-id'),
    # multifactor - auth
    path('api/mfa/create/',views.TOTPCreateView.as_view(),name='mfa-create'),
    path('api/mfa/verify',views.TOTPVerifyView.as_view(),name='mfa-verify'),
    # path('api/login/', LoginWith2FAView.as_view(), name='login-with-2fa')
    path('password/forgot/',views.ForgotPassword.as_view(),name='forgot-password'), #smtp error
    path('password/reset/<uidb64>/<token>/',views.ResetPassword.as_view(),name='reset-password'), #smtp error
    path('iplogin/',views.LoginAPIView.as_view(),name='iplogin'),
]
