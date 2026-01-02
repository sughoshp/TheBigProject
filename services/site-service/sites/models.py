from django.db import models

# Create your models here.
from django.shortcuts import render
from django.db import models

# Create your views here.
from django.db import models

class Site(models.Model):
    # Core Details
    name = models.CharField(max_length=255)
    site_code = models.CharField(max_length=20, unique=True)
    
    # Simple coordinates for now (can upgrade to PointField later)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Org Data
    highway_name = models.CharField(max_length=50) # e.g. NH-44
    is_active = models.BooleanField(default=True)
    
    # Manager accountability (UUID to link with future Workforce service)
    manager_id = models.UUIDField(null=True, blank=True)

    def __str__(self):
        return f"{self.site_code} - {self.name}"

class BusinessUnit(models.Model):
    class UnitType(models.TextChoices):
        FUEL = 'FUEL', 'Fuel/Energy Station'
        RETAIL = 'RETAIL', 'Convenience Store'
        DINING = 'DINING', 'Restaurant/Cafe'
        LODGING = 'LODGING', 'Rest House/Hotel'

    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='units')
    unit_type = models.CharField(max_length=20, choices=UnitType.choices)
    brand_name = models.CharField(max_length=100, help_text="e.g., Shell Select, KFC, or Wild Bean Cafe")
    is_active = models.BooleanField(default=True)

class Amenity(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='amenities')
    name = models.CharField(max_length=100) 
    is_premium = models.BooleanField(default=False)

    def __str__(self):
        return self.name
