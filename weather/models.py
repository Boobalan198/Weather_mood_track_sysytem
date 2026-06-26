from django.db import models
from django.utils import timezone

class WeatherEntry(models.Model):
    city = models.CharField(max_length=100, default="Unknown")
    temperature = models.FloatField()
    condition = models.CharField(max_length=100, default="Unknown")
    humidity = models.IntegerField()
    mood = models.CharField(max_length=40, default="Neutral")
    note = models.TextField(default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.city}  | {self.mood}'