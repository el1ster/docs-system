import sys, requests
GEO = "https://geocoding-api.open-meteo.com/v1/search"
def main():
    city = sys.argv[1]
    g = requests.get(GEO, params={"name": city}).json()["results"][0]
    print(city, g["latitude"], g["longitude"])
