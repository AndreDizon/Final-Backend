# --- service_app/serializers.py ---
from rest_framework import serializers
from .models import (
    PlaymatePost, 
    GameRate, 
    UserProfile, 
    BoostPost, 
    SaleRentPost 
)

# ===============================================
# A. AUXILIARY SERIALIZERS
# ===============================================

class GameRateSerializer(serializers.ModelSerializer):
    """Serializer for the GameRate model, used for top-up pricing catalog."""
    class Meta:
        model = GameRate
        # Expose all fields as they are used for both Admin (RUD) and Client (Read)
        fields = '__all__' 
        read_only_fields = ['id', 'created_at'] 


# ===============================================
# B. POST SERIALIZERS (CRUD)
# ===============================================

class BoostPostSerializer(serializers.ModelSerializer):
    """Serializer for the BoostPost model."""
    class Meta:
        model = BoostPost
        fields = [
            'id', 
            'game_name', 
            'description', 
            'price', 
            'contact', 
            'status', 
            'created_at',
            'updated_at',
        ]
        # Client creates post, only fields that should be auto-set by server are read-only
        read_only_fields = ['id', 'status', 'created_at', 'updated_at'] 


class PlaymatePostSerializer(serializers.ModelSerializer):
    """Serializer for the PlaymatePost model."""
    class Meta:
        model = PlaymatePost
        fields = [
            'id', 
            'game_name', 
            'description', 
            'rate_per_hour',
            'availability',
            'contact',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at'] 


class SaleRentPostSerializer(serializers.ModelSerializer):
    """Serializer for the SaleRentPost model."""
    class Meta:
        model = SaleRentPost
        fields = [
            'id', 
            'game_name', 
            'description', 
            'price', 
            'transaction_type',
            'contact',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at']