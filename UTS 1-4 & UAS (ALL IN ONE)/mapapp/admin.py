from django.contrib import admin
from .models import Facility, MapDrawing

@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "latitude", "longitude")
    list_filter = ("category",)

@admin.register(MapDrawing)
class MapDrawingAdmin(admin.ModelAdmin):
    list_display = ("name", "drawing_type", "created_at")
    list_filter = ("drawing_type",)
