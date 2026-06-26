from django.contrib import admin
from .models import WeatherEntry  # weather/models.py

# admin.site.register(MoodEntry) # Show MoodEntry table in Admin Panel

@admin.register(WeatherEntry)
class MoodEntryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "city",
        "temperature",
        "condition",
        "humidity",
        "mood",
        "note",
        "created_at"
    )