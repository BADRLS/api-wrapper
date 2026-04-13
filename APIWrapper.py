import requests

API_KEY = "36b5242fd0e86ca1fd3b499d269bd728"
CITY = "Ifrane"
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(URL)

if response.status_code == 200:
    data = response.json()
    print(data["main"]["temp"])
else:
    print("Error", response.status_code)