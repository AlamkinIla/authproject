from django.urls import path
from .views import PostCreateView, PostUpdateView

urlpatterns = [
    path('add/', PostCreateView.as_view(), name='post_add'),
    path('edit/<int:pk>/', PostUpdateView.as_view(), name='post_edit'),
]
