from rest_framework import serializers
from .models import Site, BusinessUnit, Amenity
from rest_framework import serializers
from .models import Site, BusinessUnit, Amenity
from django.db.models import Count

# Importing from the other 'service' app
from feedback.models import Feedback  
from feedback.serializers import FeedbackSerializer 

class BusinessUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessUnit
        fields = ['unit_type', 'brand_name', 'is_active']

class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['name', 'is_premium']

class SiteSerializer(serializers.ModelSerializer):
    units = BusinessUnitSerializer(many=True, read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)
    
    # New: This method looks up data from the Feedback app
    recent_feedback = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()
    red_flags_count = serializers.SerializerMethodField()
    is_critical = serializers.SerializerMethodField()
    primary_issue_category = serializers.SerializerMethodField()

    class Meta:
        model = Site
        fields = [
            'id', 'site_code', 'name', 'highway_name', 
            'units', 'amenities', 'recent_feedback', 'average_rating','red_flags_count','is_critical','primary_issue_category'
        ]
    
    def get_average_rating(self, obj):
        from django.db.models import Avg
        avg = Feedback.objects.filter(site_id=obj.id).aggregate(Avg('rating'))['rating__avg']
        return round(avg, 1) if avg else 0

    def get_recent_feedback(self, obj):
        # We query the Feedback model using the Site's ID
        feedbacks = Feedback.objects.filter(site_id=obj.id).order_by('-created_at')[:3]
        return FeedbackSerializer(feedbacks, many=True).data
    def get_red_flags_count(self, obj):
        # Count feedback with rating 1 or 2
        return Feedback.objects.filter(site_id=obj.id, rating__lte=2).count()

    def get_is_critical(self, obj):
        # Mark as critical if there are more than 3 red flags
        return self.get_red_flags_count(obj) > 3
    
    def get_primary_issue_category(self, obj):
        # 1. Get all low ratings for this site
        low_ratings = Feedback.objects.filter(site_id=obj.id, rating__lte=2)
        
        if not low_ratings.exists():
            return None

        # 2. Group by category and find the one with the most flags
        # This returns something like: {'category': 'HYGIENE', 'count': 5}
        worst_cat = low_ratings.values('category')\
            .annotate(count=Count('category'))\
            .order_by('-count').first()
            
        return worst_cat['category'] if worst_cat else None