import requests   #library to handle requests
API_KEY="9bb50a3642b9d64ece03103a414052b6"    #API key to access OpenWeatherMap API
city=input("Enter the city name: ")   
url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"   

reponse=requests.get(url)     #send a GET request to the API and store the response in a variable 
data = reponse.json()         #parse the JSON response and store it in a variable called data

if data["cod"] == 200:
    Temperature=data["main"]["temp"]    
    Description=data["weather"][0]["description"]
    Humidity=data["main"]["humidity"]
    print(f"THE WEATHER IN {city}:-")
    print(f"Temperature: {Temperature} °C")
    print(f"Humidity: {Humidity}%")
    print(f"Description: {Description}")
else:
    print("City not found. Please check the city name and try again.")


print("Thank you for trying the weather app!")

