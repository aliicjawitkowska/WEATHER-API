import requests
# Dodawanie naszego klucza API

api_key='20320be1026d46f59e485157250612'
city='Warszawa'

#Utworzenie zapytania do API OpenWeatherMap
url = f'http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=yes'

# Wykonuje zapytanie
response=requests.get(url)
response=response.json()

print(response)

