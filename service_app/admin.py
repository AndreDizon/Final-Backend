# --- service_app/admin.py ---
from django.contrib import admin
from .models import UserProfile, PlaymatePost, GameRate 

# Optional: Improve display and searching for UserProfile in the Admin
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    search_fields = ('user__username', 'role')

# Register the new GameRate model with list filters for better management
class GameRateAdmin(admin.ModelAdmin):
    # Columns to display in the list view
    list_display = ('game', 'item_name', 'price_usd', 'item_value', 'is_active')
    # Sidebar filters
    list_filter = ('game', 'is_active')
    # Fields that can be searched
    search_fields = ('game', 'item_name')
    # Makes the is_active field editable directly from the list view
    list_editable = ('is_active',) 

# Register all models with the Django Admin site
admin.site.register(UserProfile, UserProfileAdmin)
admin.site.register(PlaymatePost)
admin.site.register(GameRate, GameRateAdmin)