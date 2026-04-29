
from django.shortcuts import render
from django.contrib import messages
import requests
import datetime
from decouple import config





def home(request):

    if request.method == "POST":
        city = request.POST.get("city")
    else:
        city = "Bengaluru"

    #WEATHER API
    weather_api_key = config('OPENWEATHER_KEY')

    weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_api_key}&units=metric"

    #pexel API
    pexels_api_key = config('PEXELS_KEY')

    headers = {
        "Authorization": pexels_api_key
    }

    image_query = city + " city"

    pexels_url = f"https://api.pexels.com/v1/search?query={image_query}&per_page=1"

    
    image_url = "https://images.pexels.com/photos/466685/pexels-photo-466685.jpeg"

    try:
        image_response = requests.get(pexels_url, headers=headers).json()

        photos = image_response.get("photos")

        if photos:
            image_url = photos[0]["src"]["landscape"]

    except:
        pass

    
    try:
        data = requests.get(weather_url).json()

        description = data["weather"][0]["description"]
        icon = data["weather"][0]["icon"]
        temp = data["main"]["temp"]
        day = datetime.date.today()

        context = {
            "description": description,
            "icon": icon,
            "temp": temp,
            "day": day,
            "city": city,
            "image_url": image_url,
            "exception_occurred": False
        }

        return render(request, "index.html", context)

    except:
        messages.error(request, "City not found")

        context = {
            "description": "clear sky",
            "icon": "01d",
            "temp": 25,
            "day": datetime.date.today(),
            "city": "Bengaluru",
            "image_url": image_url,
            "exception_occurred": True
        }

        
        return render(request, 'index.html', context)