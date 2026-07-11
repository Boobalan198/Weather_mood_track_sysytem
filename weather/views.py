from django.shortcuts import render, redirect
from .forms import WeatherEntryForm
from .models import WeatherEntry
from .services.weather_api import get_weather
from datetime import date, timedelta
from django.utils import timezone 
from django.db.models import Avg,Min,Max,Count

# from django.http import HttpResponse

def home(request):
    # return HttpResponse("Hello Django")
    recent_entries = WeatherEntry.objects.order_by("-created_at")[:7]
    weather_data = None
    city = ""
    s_error=''
    
    if request.method == "POST":

        if 'search_weather' in request.POST:
            city = request.POST.get('city_search')

            # class CityError(Exception):
            #     pass
            try:
                # if city not in get_weather(city).data:
                #     raise CityError(f'(error {city} "City not found")')
                # else:
                #     weather_data=get_weather(city)
                #     error=None
                weather_data=get_weather(city)
                s_error=None
            except Exception as e:
                weather_data=None
                s_error=f'{city.title()} - {str(e)} '

                # print(e)

            # print(weather_data)

        elif 'save_entry' in request.POST:
            city = request.POST.get('city').upper()
            mood = request.POST.get("mood",'').title()
            note = request.POST.get("note",'')
            weather_data = get_weather(city) 

            print("Save button clicked")
            WeatherEntry.objects.create(
                city=city,
                temperature=weather_data["temperature"],
                condition=weather_data["condition"],
                humidity=weather_data["humidity"],
                mood=mood,
                note=note
            )

            return redirect("/") # Because redirect starts a fresh request and clears weather_data
    form = WeatherEntryForm()
    
    # if 'error' in weather_data:
    #     return render(request, "home.html",{'error':weather_data['error'],})

    return render(request, "home.html", {'form':form,
                            "weather_data": weather_data,
                            "city":city,
                            's_error':s_error,
                            'recent_entries':recent_entries, })

def delete_entry(request):
    if request.method == "POST":
        d_success = None
        d_error= None
        try:
            entry_id = request.POST.get("entry_id")
            if entry_id not in WeatherEntry.objects.values_list('id', flat=True):
                d_error = f'''Entry ID "{entry_id}" does not exist.'''
            else:
                WeatherEntry.objects.filter(id=entry_id).delete()
                d_success = f"Entry with ID {entry_id} deleted successfully."
                return redirect("/")
            
        except Exception as e:
            d_error=f"Error during entry deletion :{e}"
        
    return render(request,'home.html',{'d_error':d_error,
                                       'd_success':d_success,})
    

    # record = WeatherEntry.objects.get_object_or_404(id=id) # If the ID doesn't exist, Django shows 404 instead of crashing.
    # record.delete()
    # return redirect("/daily-report/")


def daily_report(request):
    city =request.GET.get('city')
    records = WeatherEntry.objects.all()
    if city:
        records =records.filter(city__icontains=city)

    return render(request,"daily_report.html",{"records": records})

def weekly_report(request):

    week_start = timezone.now() - timedelta(days=7)
    records = WeatherEntry.objects.filter(created_at__gte=week_start)

    return render(request, "weekly_report.html", {"records": records})

def dashboard(request):
    total_entries = WeatherEntry.objects.count()
    avg_temp = WeatherEntry.objects.aggregate(Avg("temperature"))
    max_temp = WeatherEntry.objects.aggregate(Max("temperature"))
    min_temp = WeatherEntry.objects.aggregate(Min("temperature"))

    common_mood = (
        WeatherEntry.objects
        .values("mood")
        .annotate(total=Count("mood"))
        .order_by("-total")
        .first() 
        )
    context = {
        "total_entries": total_entries,
        "avg_temp": avg_temp["temperature__avg"],
        "max_temp": max_temp["temperature__max"],
        "min_temp": min_temp["temperature__min"],
        "common_mood": common_mood
    }

    return render(request, "dashboard.html", context)