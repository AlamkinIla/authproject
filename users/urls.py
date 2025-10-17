from django.urls import path
from .views import become_author, ProfileUpdateView

urlpatterns = [
    path('become-author/', become_author, name='become_author'),
    path('profile/', ProfileUpdateView.as_view(), name='profile'),
]
