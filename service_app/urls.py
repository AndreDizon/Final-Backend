# ./service_app/urls.py

from django.urls import path
from .views import (
    SignupView, 
    LoginView, 
    GameRateListView, 
    GameRateUpdateView,
    
    # NEW POST ENDPOINTS
    BoostPostListCreateView,
    BoostPostRetrieveUpdateDestroyView,
    PlaymatePostListCreateView,
    PlaymateRetrieveUpdateDestroyView,
    SaleRentPostListCreateView,
    SaleRentPostRetrieveUpdateDestroyView,
)

urlpatterns = [
    # AUTHENTICATION
    path('auth/signup/', SignupView.as_view(), name='signup'),
    path('auth/login/', LoginView.as_view(), name='login'),

    # GAME RATE (TOP-UP)
    path('gamerates/list/', GameRateListView.as_view(), name='gamerate-list'),
    path('gamerates/update/', GameRateUpdateView.as_view(), name='gamerate-update'), # Admin PUT

    # BOOST POSTS (MAPPING TO REACT NATIVE AXIOS CALLS)
    path('boost-posts/create/', BoostPostListCreateView.as_view(), name='boost-post-create'),
    path('boost-posts/list/', BoostPostListCreateView.as_view(), name='boost-post-list'),
    path('boost-posts/<int:pk>/', BoostPostRetrieveUpdateDestroyView.as_view(), name='boost-post-rud'),
    
    # PLAYMATE POSTS
    path('playmate-posts/create/', PlaymatePostListCreateView.as_view(), name='playmate-post-create'),
    path('playmate-posts/list/', PlaymatePostListCreateView.as_view(), name='playmate-post-list'),
    path('playmate-posts/<int:pk>/', PlaymateRetrieveUpdateDestroyView.as_view(), name='playmate-post-rud'),

    # SALE/RENT POSTS
    path('salerent-posts/create/', SaleRentPostListCreateView.as_view(), name='salerent-post-create'),
    path('salerent-posts/list/', SaleRentPostListCreateView.as_view(), name='salerent-post-list'),
    path('salerent-posts/<int:pk>/', SaleRentPostRetrieveUpdateDestroyView.as_view(), name='salerent-post-rud'),
]