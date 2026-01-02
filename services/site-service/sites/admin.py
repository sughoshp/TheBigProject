# Register your models here.
from django.contrib import admin
from .models import Site, BusinessUnit, Amenity

class BusinessUnitInline(admin.TabularInline):
    model = BusinessUnit
    extra = 1 # Shows one empty row by default

class AmenityInline(admin.TabularInline):
    model = Amenity
    extra = 1

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ('site_code', 'name', 'highway_name', 'is_active')
    search_fields = ('name', 'site_code', 'highway_name')
    list_filter = ('is_active', 'highway_name')
    inlines = [BusinessUnitInline, AmenityInline]