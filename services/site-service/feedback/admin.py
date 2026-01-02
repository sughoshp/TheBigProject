from django.contrib import admin
from .models import Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    # What columns to show in the list view
    list_display = ('site_id', 'rating', 'category', 'customer_name', 'created_at')
    
    # Add filters on the right sidebar
    list_filter = ('rating', 'category', 'created_at')
    
    # Add a search bar
    search_fields = ('customer_name', 'comment', 'site_id')
    
    # Make the list view read-only for certain fields if you want to prevent tampering
    # readonly_fields = ('created_at',)