import requests
from django.shortcuts import render
from datetime import datetime

def index(request):
    weather_data = None
    error = None

    if 'city' in request.POST:
        city = request.POST['city']
        api_key = 'b69c5b6a2e47cb17de336ae078388aae'
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

        response = requests.get(url)
        data = response.json()

        if data['cod'] == 200:
            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
                'icon': data['weather'][0]['icon'],
                'date': datetime.now().strftime('%B %d, %Y'),
            }
        else:
            error = 'City not found. Please try again.'

    return render(request, 'weatherr/index.html', {'weather': weather_data, 'error': error})