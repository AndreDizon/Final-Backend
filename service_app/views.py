# --- service_app/views.py (CLEANED AND UPDATED) ---
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db import transaction

from .models import (
    PlaymatePost, 
    UserProfile, 
    GameRate, 
    BoostPost, 
    SaleRentPost 
)
from .serializers import (
    PlaymatePostSerializer, 
    GameRateSerializer,
    BoostPostSerializer,
    SaleRentPostSerializer
) 

# ===============================================
# 1. AUTHENTICATION ENDPOINTS
# ===============================================

class SignupView(APIView):
    def post(self, request, format=None):
        username = request.data.get('username')
        password = request.data.get('password')
        role = request.data.get('role', 'Service User') 

        if not username or not password or not role:
            return Response({'error': 'All fields are required.'}, 
                            status=status.HTTP_400_BAD_REQUEST)
        
        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already taken.'}, 
                            status=status.HTTP_409_CONFLICT)
        
        try:
            with transaction.atomic():
                user = User.objects.create_user(username=username, password=password)
                UserProfile.objects.create(user=user, role=role)

            return Response({
                'message': f'User {username} successfully registered as {role}.',
                'username': username,
                'role': role
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            # Catching potential database errors during user/profile creation
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LoginView(APIView):
    def post(self, request, format=None):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'error': 'Missing credentials.'}, 
                            status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password) 

        if user is not None:
            try:
                profile = UserProfile.objects.get(user=user)
                role = profile.role
            except UserProfile.DoesNotExist:
                # Fallback role if profile is missing (should ideally not happen)
                role = 'Admin' 
            
            # NOTE: Token generation should use real JWT/session framework later
            return Response({
                'token': 'fake-jwt-token-for-' + role,
                'username': username,
                'role': role
            }, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Invalid username or password.'}, 
                            status=status.HTTP_401_UNAUTHORIZED)

# ===============================================
# 2. TOP-UP RATE ENDPOINTS
# ===============================================

class GameRateListView(APIView):
    """Returns active top-up rates for a specific game (user view) or returns all rates (Admin view)."""
    def get(self, request, format=None):
        game_name = request.query_params.get('game')
        
        rates = GameRate.objects.all().order_by('game', 'item_value')
        
        if game_name:
            # Filters by game name (case-insensitive) and only active rates
            rates = rates.filter(game__iexact=game_name, is_active=True)
            
        serializer = GameRateSerializer(rates, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class GameRateUpdateView(APIView):
    """Handles bulk update (PUT) of Game Rates from the Admin Catalog."""
    def put(self, request, format=None):
        updated_rates_list = request.data.get('rates', [])
        
        if not updated_rates_list:
            return Response({'error': 'No rate data provided.'}, status=status.HTTP_400_BAD_REQUEST)

        successful_updates = 0
        
        try:
            with transaction.atomic():
                for rate_data in updated_rates_list:
                    rate_id = rate_data.get('id')
                    new_price_str = rate_data.get('price_usd')
                    new_is_active = rate_data.get('is_active')

                    try:
                        new_price = float(new_price_str)
                    except (ValueError, TypeError):
                        # Use HTTP 400 for client-side validation failures
                        return Response({'error': f"Invalid price format for ID {rate_id}."}, 
                                        status=status.HTTP_400_BAD_REQUEST)


                    try:
                        rate_instance = GameRate.objects.get(id=rate_id)
                    except GameRate.DoesNotExist:
                        continue 

                    rate_instance.price_usd = new_price 
                    rate_instance.is_active = new_is_active
                    
                    rate_instance.save()
                    successful_updates += 1
            
            return Response({
                'message': f'Successfully updated {successful_updates} rates.',
                'updated_count': successful_updates
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': f'Database transaction failed: {str(e)}'}, 
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ===============================================
# 3. BOOST POST CRUD ENDPOINTS
# ===============================================

# CREATE (used by React Native CreatePostScreen) and LIST (used by BoostPostListScreen)
class BoostPostListCreateView(generics.ListCreateAPIView):
    # Only list posts that have been set to 'ACTIVE' by an admin
    queryset = BoostPost.objects.filter(status='ACTIVE').order_by('-created_at')
    serializer_class = BoostPostSerializer

# RETRIEVE, UPDATE, DESTROY (used by EditBoostPostScreen)
class BoostPostRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BoostPost.objects.all()
    serializer_class = BoostPostSerializer


# ===============================================
# 4. PLAYMATE POST CRUD ENDPOINTS
# ===============================================

# CREATE and LIST (used by PlaymatePostListScreen)
class PlaymatePostListCreateView(generics.ListCreateAPIView):
    # Filtering by the 'status' field
    queryset = PlaymatePost.objects.filter(status='ACTIVE').order_by('-created_at')
    serializer_class = PlaymatePostSerializer

# RETRIEVE, UPDATE, DESTROY (used by EditPlaymatePostScreen)
class PlaymateRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PlaymatePost.objects.all()
    serializer_class = PlaymatePostSerializer


# ===============================================
# 5. SALE/RENT POST CRUD ENDPOINTS
# ===============================================

# CREATE and LIST (used by SaleRentPostListScreen)
class SaleRentPostListCreateView(generics.ListCreateAPIView):
    # Only list posts that have been set to 'ACTIVE' by an admin
    queryset = SaleRentPost.objects.filter(status='ACTIVE').order_by('-created_at')
    serializer_class = SaleRentPostSerializer

# RETRIEVE, UPDATE, DESTROY (used by EditSaleRentPostScreen)
class SaleRentPostRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SaleRentPost.objects.all()
    serializer_class = SaleRentPostSerializer