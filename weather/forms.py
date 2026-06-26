from django import forms
from .models import WeatherEntry


class WeatherEntryForm(forms.ModelForm):
    class Meta:
        model = WeatherEntry
        fields = [
            "city",
            "mood",
            "note" ]
# temperature, condition, humidity are NOT included.
# Why?  Because we'll get them automatically from the weather API.

        widgets = {
            "city": forms.TextInput(
                attrs={"placeholder": "Enter City"}
            ),

            "mood": forms.TextInput(
                attrs={"placeholder": "Happy / Sad"}
            ),

            "note": forms.Textarea(
                attrs={"rows": 4}
            )
        }