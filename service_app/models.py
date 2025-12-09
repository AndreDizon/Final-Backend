# --- service_app/models.py ---
from django.db import models
from django.contrib.auth.models import User 

# Define global choices for post statuses
POST_STATUS_CHOICES = [
    ('PENDING', 'Pending Review'),
    ('ACTIVE', 'Active'),
    ('REJECTED', 'Rejected'),
]

# ===============================================
# 1. USER PROFILE MODEL (Role Storage)
# (Kept unchanged from your original code)
# ===============================================

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) 
    
    USER_ROLES = (
        ('Service User', 'Service User'),
        ('Service Provider', 'Service Provider'),
        ('Admin', 'Admin'), 
    )
    
    role = models.CharField(max_length=20, choices=USER_ROLES, default='Service User')

    def __str__(self):
        return f"{self.user.username} - {self.role}"

# ===============================================
# 2. GAME RATE MODEL (For Top-up pricing catalog)
# (Kept unchanged from your original code)
# ===============================================

class GameRate(models.Model):
    """Stores the pricing for different top-up options per game."""
    GAME_CHOICES = (
        ('MOBILE LEGENDS', 'Mobile Legends'),
        ('VALORANT', 'Valorant'),
        ('GENSHIN IMPACT', 'Genshin Impact'),
        ('PUBG MOBILE', 'PUBG Mobile'),
        ('FREE FIRE', 'Free Fire'),
        ('CALL OF DUTY MOBILE', 'Call of Duty Mobile'),
    )
    
    game = models.CharField(max_length=100, choices=GAME_CHOICES)
    item_name = models.CharField(max_length=100, help_text="e.g., 100 Diamonds, 500 VP")
    price_usd = models.DecimalField(max_digits=6, decimal_places=2)
    item_value = models.IntegerField(help_text="The amount of currency received, e.g., 100")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('game', 'item_name') 

    def __str__(self):
        return f"{self.game} - {self.item_name} (${self.price_usd})"


# ===============================================
# 3. BOOST POST MODEL 
# (Matches CreatePostScreen logic)
# ===============================================

class BoostPost(models.Model):
    """Model for Boost service listings (Rank, Unranked, Quests, etc.)."""
    game_name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2) 
    contact = models.CharField(max_length=255) 
    
    status = models.CharField(
        max_length=10,
        choices=POST_STATUS_CHOICES,
        default='PENDING',
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Boost: {self.game_name} - ${self.price} ({self.status})"


# ===============================================
# 4. PLAYMATE POST MODEL (NEW CLEANED STRUCTURE)
# (Matches CreatePostScreen logic for Playmate)
# ===============================================
        
class PlaymatePost(models.Model):
    """Model for Playmate service listings (Duo, Companion, etc.)."""
    game_name = models.CharField(max_length=100) # Corresponds to gameName
    description = models.TextField() # Corresponds to serviceDescription
    
    # Matches data sent from the CreatePostScreen (Playmate-specific fields)
    rate_per_hour = models.DecimalField(max_digits=10, decimal_places=2) # Corresponds to priceOrRate
    availability = models.CharField(max_length=255) # Corresponds to extraField
    contact = models.CharField(max_length=255) # Corresponds to contactInfo
    
    status = models.CharField(
        max_length=10,
        choices=POST_STATUS_CHOICES,
        default='PENDING',
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Playmate: {self.game_name} - ${self.rate_per_hour}/hr ({self.status})"


# ===============================================
# 5. SALE/RENT POST MODEL
# (Matches CreatePostScreen logic)
# ===============================================

class SaleRentPost(models.Model):
    """Model for Account Sale or Rent listings."""
    TRANSACTION_CHOICES = [
        ('Sale', 'Account Sale'),
        ('Rent', 'Account Rent'),
    ]
    
    game_name = models.CharField(max_length=100)
    description = models.TextField()
    
    # Matches data sent from the CreatePostScreen (SaleRent-specific fields)
    price = models.DecimalField(max_digits=10, decimal_places=2) 
    transaction_type = models.CharField(max_length=4, choices=TRANSACTION_CHOICES) # Corresponds to extraField
    contact = models.CharField(max_length=255)
    
    status = models.CharField(
        max_length=10,
        choices=POST_STATUS_CHOICES,
        default='PENDING',
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.transaction_type}: {self.game_name} - ${self.price} ({self.status})"