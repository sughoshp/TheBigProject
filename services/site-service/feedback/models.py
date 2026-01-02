from django.db import models

class Feedback(models.Model):
    # Store the ID from the Site Service manually
    site_id = models.IntegerField() 
    
    # Customer Data
    customer_name = models.CharField(max_length=100, default="Anonymous")
    rating = models.PositiveSmallIntegerField(help_text="Rating from 1 to 5")
    comment = models.TextField()
    
    # Metadata
    category = models.CharField(max_length=50, help_text="e.g., Washrooms, Food, Fuel")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Site {self.site_id} - {self.rating} Stars"
    
    @property
    def is_urgent(self):
        return self.rating <= 2 or "safety" in self.comment.lower()
    
    def get_is_critical(self, obj):
        # A site is critical if:
        # 1. More than 3 low ratings in total
        # 2. OR even ONE low rating in the 'Safety' category
        # 3. OR the average rating drops below 2.5
        
        red_flags = Feedback.objects.filter(site_id=obj.id, rating__lte=2)
    
        has_volume_issue = red_flags.count() > 3
        has_safety_issue = red_flags.filter(category='SAFETY').exists()
    
        return has_volume_issue or has_safety_issue