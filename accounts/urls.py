from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import *

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', UserProfileView.as_view(), name='user_profile'),
    path('events/',EventView.as_view(),name='Event_view'),
    path('events/<int:pk>/', EventView.as_view(), name='Event-detail-update-delete'),
    path('events/<int:pk>/rsvp/',RSVPView.as_view(),name="RSVP View"),
    path('events/<int:pk>/rsvp/<int:user_id>/',RSVPView.as_view(),name="RSVP View update"),
    path('events/<int:pk>/reviews/',ReviewView.as_view(),name="Review View")
]
