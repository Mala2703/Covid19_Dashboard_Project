import requests

url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
response = requests.get(url)

with open("owid-covid-data.csv", "wb") as f:
    
    f.write(response.content)

print("Download complete! File saved as 'owid-covid-data.csv'")
