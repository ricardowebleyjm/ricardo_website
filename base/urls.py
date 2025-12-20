from django.urls import path
from base import views


urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('privacy-policy/', views.PrivacyPolicy.as_view(), name='privacy-policy'),
    path('terms-of-service/', views.TermsOfService.as_view(), name='terms-of-service'),
    path('cookies-policy/', views.CookiesPolicy.as_view(), name='cookies-policy'),
    path('resume/', views.ResumeView.as_view(), name='resume'),
]
