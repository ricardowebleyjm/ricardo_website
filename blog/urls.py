from django.urls import path
from blog import views

urlpatterns = [
    path('', views.PostList.as_view(), name='post-list'),
    path('/<slug:slug>/', views.BlogDetailView.as_view(), name='post-detail'),
]
