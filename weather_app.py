import requests
city_name='New Delhi'
api_key='97a353fa1939a1ccf859acd14b61269c'
url=f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"

response=requests.get(url)
if response.status_code==200:
    data=response.json()
    print(data)
    print(data['weather'][0]['description'])
    print('current temperature is',data['main']['temp'])
    print('current humidity feels like is',data['main']['humidity'])